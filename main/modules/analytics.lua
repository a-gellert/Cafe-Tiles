-- GameAnalytics & Playgama analytics bridge.
-- Safely dispatches events to GameAnalytics (iOS, Android, Web, Desktop)
-- and Playgama analytics (HTML5 via Playgama Bridge).
local bridge = require "bridge.bridge"
local M = {}

M.initialized = false

local function ga()
	return rawget(_G, "gameanalytics")
end

function M.available()
	return ga() ~= nil
end

local function sanitize(str)
	if not str then return "unknown" end
	-- GameAnalytics design events allow A-Za-z0-9, colon, underscore, hyphen
	local s = tostring(str):gsub("[^%w_%-:]", "_")
	return s:match("^:+") and s:sub(2) or s
end

local function snake(str)
	local s = tostring(str or ""):lower():gsub("[^%w]+", "_"):gsub("^_+", ""):gsub("_+$", "")
	if s == "" then return "unknown" end
	return s
end

-- Initialize GameAnalytics if needed (Defold extension initializes from game.project automatically,
-- but manual initialization is supported).
function M.init()
	local g = ga()
	if not g then return false end
	if not M.initialized then
		M.initialized = true
		if g.initialize then
			pcall(g.initialize)
		end
	end
	return true
end

-- ---------------------------------------------------------------- Progression Events

function M.level_start(level)
	local num = tonumber(level) or 1
	local g = ga()
	if g and g.addProgressionEvent then
		pcall(g.addProgressionEvent, {
			progressionStatus = "Start",
			progression01 = string.format("level_%03d", num),
		})
	end
end

function M.level_complete(level, score)
	local num = tonumber(level) or 1
	local g = ga()
	if g and g.addProgressionEvent then
		local data = {
			progressionStatus = "Complete",
			progression01 = string.format("level_%03d", num),
		}
		if score then data.score = tonumber(score) end
		pcall(g.addProgressionEvent, data)
	end
end

function M.level_fail(level)
	local num = tonumber(level) or 1
	local g = ga()
	if g and g.addProgressionEvent then
		pcall(g.addProgressionEvent, {
			progressionStatus = "Fail",
			progression01 = string.format("level_%03d", num),
		})
	end
end

-- ---------------------------------------------------------------- Design Events

function M.design(event_id, value)
	local g = ga()
	if g and g.addDesignEvent then
		local data = { eventId = sanitize(event_id) }
		if type(value) == "number" then
			data.value = value
		end
		pcall(g.addDesignEvent, data)
	end
end

-- ---------------------------------------------------------------- Ad Events

-- action: "Show" | "RewardReceived" | "FailedShow" | "Clicked"
-- ad_type: "Interstitial" | "RewardedVideo" | "Banner"
-- sdk_name: "unityads" | "playgama"
-- placement: ad unit or placement name string
-- duration: optional watch duration in seconds
-- reason: optional reason string for FailedShow ("NoFill", "Offline", "InternalError", etc.)
function M.ad_event(action, ad_type, sdk_name, placement, duration, reason)
	local g = ga()
	if g and g.addAdEvent then
		local data = {
			adAction = action or "Show",
			adType = ad_type or "Interstitial",
			adSdkName = sdk_name or "playgama",
			adPlacement = placement and sanitize(placement) or "default",
		}
		if duration then data.duration = duration end
		if reason then data.noAdReason = reason end
		pcall(g.addAdEvent, data)
	end
end

-- ---------------------------------------------------------------- Playgama Analytics
-- Lifecycle events (level_started/completed/failed, ads, session) are recorded by
-- Playgama Bridge itself from platform messages and advertisement states. Here we only
-- send the game-specific events with stable snake_case names and data in fields.
local function playgama_measure(category, what, action)
	local cat = tostring(category or "")
	local event, data
	if cat == "level" then
		if action == "rescue" then
			event, data = "level_rescue", { level = tonumber(what) or 0 }
		end
	elseif cat == "gift" then
		event, data = "gift_claim", { count = tonumber(what) or 0 }
	elseif cat == "album" then
		event, data = "album_" .. snake(what), { total = tonumber(action) or 0 }
	elseif cat == "button" then
		event, data = "button_interact", { button = snake(what) }
	elseif cat == "rewarded" then
		event, data = "rewarded_" .. snake(action), { placement = snake(what) }
	elseif cat == "cosmetic" then
		event, data = "cosmetic_unlock", {
			item = snake(what),
			tier = tonumber(tostring(action or ""):match("(%d+)$") or "0") or 0,
		}
	elseif cat == "playtime" then
		event, data = "playtime", { minutes = tonumber(what) or 0 }
	else
		event, data = snake(cat) .. "_" .. snake(action or what), {
			what = tostring(what or ""),
			action = tostring(action or ""),
		}
	end
	if event and bridge.analytics and bridge.analytics.send then
		pcall(bridge.analytics.send, event, data)
	end
end

-- ---------------------------------------------------------------- Unified Measure
-- Dual dispatch: GameAnalytics + Playgama analytics.
function M.measure(category, what, action)
	-- 1. Map to GameAnalytics progression & design events
	local cat = tostring(category or "")
	if cat == "level" then
		local lvl = tonumber(what) or 1
		if action == "start" then
			M.level_start(lvl)
		elseif action == "complete" then
			M.level_complete(lvl)
		elseif action == "fail" then
			M.level_fail(lvl)
		elseif action == "rescue" then
			M.design("level:rescue", lvl)
		end
	else
		-- Build design event id & value
		local val = nil
		local event_id = cat
		local num_what = tonumber(what)
		local num_action = tonumber(action)

		if num_action then
			event_id = cat .. ":" .. tostring(what)
			val = num_action
		elseif num_what then
			event_id = cat .. ":" .. tostring(action)
			val = num_what
		elseif action and action ~= "" then
			event_id = cat .. ":" .. tostring(what) .. ":" .. tostring(action)
		elseif what and what ~= "" then
			event_id = cat .. ":" .. tostring(what)
		end

		M.design(event_id, val)
	end

	-- 2. Send the game-specific event to Playgama analytics
	playgama_measure(category, what, action)
end

return M
