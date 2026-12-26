-- Multi-provider ad mediator: routes ads between Playgama Bridge (Web, Yandex Games)
-- and Unity Ads (Android/iOS). Uses bridge.advertisement states; rewards are granted
-- only in the "rewarded" state, never on "closed".
local bridge = require "bridge.bridge"
local unity_ads = require "main.modules.unity_ads"
local analytics = require "main.modules.analytics"

local M = {}

M.FIRST_BREAK_LEVEL = 5

local ad_active = false
local initialized = false
local interstitial_pending = nil
local interstitial_placement = nil
local rewarded_pending = nil
local rewarded_placement = nil
local rewarded_granted = false

local function finish_interstitial()
	local cb = interstitial_pending
	interstitial_pending = nil
	interstitial_placement = nil
	if cb then cb() end
end

local function finish_rewarded(ok)
	local cb = rewarded_pending
	rewarded_pending = nil
	rewarded_placement = nil
	if cb then cb(ok == true) end
end

local function on_interstitial_state(_, state)
	if state == "opened" then
		ad_active = true
		analytics.ad_event("Show", "Interstitial", "playgama", interstitial_placement or "level_transition")
	elseif state == "closed" then
		ad_active = false
		finish_interstitial()
	elseif state == "failed" then
		ad_active = false
		if interstitial_pending then
			analytics.ad_event("FailedShow", "Interstitial", "playgama", interstitial_placement or "level_transition", nil, "Failed")
			finish_interstitial()
		end
	end
end

local function on_rewarded_state(_, state)
	if state == "opened" then
		ad_active = true
		analytics.ad_event("Show", "RewardedVideo", "playgama", rewarded_placement or "rewarded")
	elseif state == "rewarded" then
		if rewarded_pending and not rewarded_granted then
			rewarded_granted = true
			analytics.ad_event("RewardReceived", "RewardedVideo", "playgama", rewarded_placement or "rewarded")
			finish_rewarded(true)
		end
	elseif state == "closed" then
		ad_active = false
		if rewarded_pending then
			finish_rewarded(false)
		end
	elseif state == "failed" then
		ad_active = false
		if rewarded_pending then
			analytics.ad_event("FailedShow", "RewardedVideo", "playgama", rewarded_placement or "rewarded", nil, "Failed")
			finish_rewarded(false)
		end
	end
end

function M.init()
	if initialized then return end
	initialized = true
	if unity_ads.available() then
		unity_ads.init()
	end
	pcall(bridge.advertisement.on, "interstitial_state_changed", on_interstitial_state)
	pcall(bridge.advertisement.on, "rewarded_state_changed", on_rewarded_state)
	-- an ad may already be open when the game starts
	local ok_i, istate = pcall(bridge.advertisement.interstitial_state)
	local ok_r, rstate = pcall(bridge.advertisement.rewarded_state)
	if (ok_i and istate == "opened") or (ok_r and rstate == "opened") then
		ad_active = true
	end
end

function M.is_ad_active()
	return ad_active or unity_ads.is_ad_active()
end

function M.rewarded_available()
	if unity_ads.available() then return true end
	local ok, supported = pcall(bridge.advertisement.is_rewarded_supported)
	return ok and supported == true
end

-- Commercial break / Interstitial
-- Shown before level starts / retries (level >= FIRST_BREAK_LEVEL)
function M.commercial_break(level, on_done)
	if level and level < M.FIRST_BREAK_LEVEL then
		if on_done then on_done() end
		return
	end

	-- 1. Unity Ads (Android / iOS)
	if unity_ads.available() then
		ad_active = true
		unity_ads.show_interstitial(function(ok)
			ad_active = false
			if on_done then on_done() end
		end)
		return
	end

	-- 2. Playgama Bridge (HTML5: Yandex Games and other supported platforms)
	local ok, supported = pcall(bridge.advertisement.is_interstitial_supported)
	if not ok or not supported then
		if on_done then on_done() end
		return
	end
	if interstitial_pending then finish_interstitial() end
	interstitial_pending = on_done
	interstitial_placement = "level_transition"
	ad_active = true
	local okc = pcall(bridge.advertisement.show_interstitial, "level_transition")
	if not okc then
		ad_active = false
		finish_interstitial()
	end
end

-- Rewarded video ad. on_done(success)
function M.rewarded(size, placement, on_done)
	-- Support (size, on_done) signature
	if type(placement) == "function" then
		on_done = placement
		placement = "rewarded"
	end
	placement = placement or "rewarded"

	-- 1. Unity Ads (Android / iOS)
	if unity_ads.available() then
		ad_active = true
		unity_ads.show_rewarded(function(ok)
			ad_active = false
			if on_done then on_done(ok == true) end
		end)
		return
	end

	-- 2. Playgama Bridge (HTML5: Yandex Games and other supported platforms)
	local ok, supported = pcall(bridge.advertisement.is_rewarded_supported)
	if not ok or not supported then
		if on_done then on_done(false) end
		return
	end
	if rewarded_pending then finish_rewarded(false) end
	rewarded_pending = on_done
	rewarded_placement = placement
	rewarded_granted = false
	ad_active = true
	local okc = pcall(bridge.advertisement.show_rewarded, placement)
	if not okc then
		ad_active = false
		finish_rewarded(false)
	end
end

return M
