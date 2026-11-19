-- Multi-provider ad mediator: routes ads between Poki SDK (Web) and Unity Ads (Android/iOS).
-- Gracefully falls back to mock ad completion for desktop runs and local simulator tests.
local unity_ads = require "main.modules.unity_ads"
local analytics = require "main.modules.analytics"

local M = {}

M.FIRST_BREAK_LEVEL = 5

local ad_active = false

local function poki_sdk()
	return rawget(_G, "poki_sdk")
end

function M.init()
	if unity_ads.available() then
		unity_ads.init()
	end
end

function M.is_ad_active()
	return ad_active or unity_ads.is_ad_active()
end

-- Commercial break / Interstitial
-- Shown before level starts / retries (level >= FIRST_BREAK_LEVEL)
function M.commercial_break(level, on_done)
	local s = poki_sdk()
	local u = unity_ads.available() and unity_ads or nil

	if level and level < M.FIRST_BREAK_LEVEL then
		if on_done then on_done() end
		return
	end

	-- 1. Poki SDK (HTML5 Web)
	if s and s.commercial_break then
		ad_active = true
		local done = false
		s.commercial_break(function(_, status)
			if status == s.COMMERCIAL_BREAK_START then
				ad_active = true
				analytics.ad_event("Show", "Interstitial", "poki", "commercial_break")
			elseif not done then
				done = true
				ad_active = false
				if on_done then on_done() end
			end
		end)
		return
	end

	-- 2. Unity Ads (Android / iOS)
	if u then
		ad_active = true
		u.show_interstitial(function(ok)
			ad_active = false
			if on_done then on_done() end
		end)
		return
	end

	-- 3. Local desktop / mock fallback
	ad_active = false
	if on_done then on_done() end
end

-- Rewarded video ad
-- on_done(success)
function M.rewarded(size, placement, on_done)
	-- Support (size, on_done) signature from older Poki wrapper
	if type(placement) == "function" then
		on_done = placement
		placement = "rewarded"
	end

	local s = poki_sdk()
	local u = unity_ads.available() and unity_ads or nil

	-- 1. Poki SDK (HTML5 Web)
	if s and s.rewarded_break then
		ad_active = true
		local done = false
		s.rewarded_break(size or "small", function(_, status)
			if status == s.REWARDED_BREAK_START then
				ad_active = true
				analytics.ad_event("Show", "RewardedVideo", "poki", placement or "rewarded")
			elseif not done then
				done = true
				ad_active = false
				local ok = (status == s.REWARDED_BREAK_SUCCESS)
				if ok then
					analytics.ad_event("RewardReceived", "RewardedVideo", "poki", placement or "rewarded")
				end
				if on_done then on_done(ok) end
			end
		end)
		return
	end

	-- 2. Unity Ads (Android / iOS)
	if u then
		ad_active = true
		u.show_rewarded(function(ok)
			ad_active = false
			if on_done then on_done(ok) end
		end)
		return
	end

	-- 3. Desktop / simulator testing (grant reward immediately)
	ad_active = false
	if on_done then on_done(true) end
end

return M
