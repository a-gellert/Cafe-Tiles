-- Poki SDK wrapper & ad/analytics bridge.
-- Routes ads through main.modules.ads (supporting Poki SDK on Web and Unity Ads on Mobile)
-- and analytics through main.modules.analytics (supporting Poki SDK and GameAnalytics).
local ads = require "main.modules.ads"
local analytics = require "main.modules.analytics"

local M = {}

local gameplay = false

M.FIRST_BREAK_LEVEL = ads.FIRST_BREAK_LEVEL

local function sdk()
	return rawget(_G, "poki_sdk")
end

function M.init()
	analytics.init()
	ads.init()
end

function M.available()
	return sdk() ~= nil
end

function M.is_ad_active()
	return ads.is_ad_active()
end

function M.gameplay_start()
	if gameplay or M.is_ad_active() then return end
	gameplay = true
	local s = sdk()
	if s and s.gameplay_start then s.gameplay_start() end
end

function M.gameplay_stop()
	if not gameplay then return end
	gameplay = false
	local s = sdk()
	if s and s.gameplay_stop then s.gameplay_stop() end
end

function M.measure(category, what, action)
	analytics.measure(category, what, action)
end

-- Natural break before the next gameplay (level start / retry).
-- Handled by Poki SDK on Web, Unity Ads on Mobile, and skipped on early levels / desktop testing.
function M.commercial_break(level, on_done)
	M.gameplay_stop()
	ads.commercial_break(level, on_done)
end

-- Rewarded video ad. on_done(success).
-- Handled by Poki SDK on Web, Unity Ads on Mobile, and granted immediately on desktop.
function M.rewarded(size, placement, on_done)
	if type(placement) == "function" then
		on_done = placement
		placement = "rewarded"
	end
	M.gameplay_stop()
	ads.rewarded(size, placement, on_done)
end

function M.open_link(url)
	local s = sdk()
	if s and s.open_external_link then
		s.open_external_link(url)
	elseif sys and sys.open_url then
		sys.open_url(url)
	end
end

return M
