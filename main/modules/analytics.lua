-- GameAnalytics & Poki analytics bridge.
-- Safely dispatches events to GameAnalytics (iOS, Android, Web, Desktop)
-- and Poki SDK (when running on Poki HTML5).
local M = {}

M.initialized = false

local function ga()
	return rawget(_G, "gameanalytics")
end

local function poki_sdk()
	return rawget(_G, "poki_sdk")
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
-- sdk_name: "unityads" | "poki"
-- placement: ad unit or placement name string
-- duration: optional watch duration in seconds
-- reason: optional reason string for FailedShow ("NoFill", "Offline", "InternalError", etc.)
function M.ad_event(action, ad_type, sdk_name, placement, duration, reason)
	local g = ga()
	if g and g.addAdEvent then
		local data = {
			adAction = action or "Show",
			adType = ad_type or "Interstitial",
			adSdkName = sdk_name or "unityads",
			adPlacement = placement and sanitize(placement) or "default",
		}
		if duration then data.duration = duration end
		if reason then data.noAdReason = reason end
		pcall(g.addAdEvent, data)
	end
end

-- ---------------------------------------------------------------- Unified Measure
-- Dual dispatch: Sends to Poki SDK (if running on Poki) AND maps to GameAnalytics.
function M.measure(category, what, action)
	-- 1. Forward to Poki SDK if present
	local ps = poki_sdk()
	if ps and ps.measure then
		pcall(ps.measure, category, tostring(what), action)
	end

	-- 2. Map to GameAnalytics progression & design events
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
		return
	end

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

return M
