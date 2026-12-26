-- Playgama Bridge facade (Yandex Games on web).
-- Routes ads through main.modules.ads (Playgama Bridge on Web, Unity Ads on Mobile),
-- analytics through main.modules.analytics (GameAnalytics + Playgama analytics) and
-- platform lifecycle / audio / pause events through the bridge platform module.
local bridge = require "bridge.bridge"
local ads = require "main.modules.ads"
local analytics = require "main.modules.analytics"

local M = {}

local gameplay = false
local initialized = false
local game_ready_sent = false
local pending_level_start = nil

M.FIRST_BREAK_LEVEL = ads.FIRST_BREAK_LEVEL
-- hooks set by the app controller
M.on_audio_changed = nil
M.on_pause_changed = nil

local function platform_send(message, options)
	local ok, err
	if options then
		ok, err = pcall(bridge.platform.send_message, message, options)
	else
		ok, err = pcall(bridge.platform.send_message, message)
	end
	if not ok then
		print("[playgama] send_message failed", message, err)
	end
end

function M.init()
	if initialized then return end
	initialized = true
	analytics.init()
	ads.init()
	pcall(bridge.platform.on, "audio_state_changed", function(_, enabled)
		if M.on_audio_changed then M.on_audio_changed(enabled == true) end
	end)
	pcall(bridge.platform.on, "pause_state_changed", function(_, paused)
		if M.on_pause_changed then M.on_pause_changed(paused == true) end
	end)
end

function M.available()
	return bridge ~= nil
end

function M.platform_id()
	local ok, id = pcall(bridge.platform.id)
	if ok then return id end
	return nil
end

function M.is_audio_enabled()
	local ok, enabled = pcall(bridge.platform.is_audio_enabled)
	return ok and enabled == true
end

-- Required by the platforms once the first playable frame is on screen.
function M.game_ready()
	if game_ready_sent then return end
	game_ready_sent = true
	platform_send("game_ready")
	-- a level started straight away in init: report level_started after game_ready
	if pending_level_start ~= nil then
		local lvl = pending_level_start
		pending_level_start = nil
		platform_send("level_started", { level = tostring(lvl) })
	end
end

function M.is_ad_active()
	return ads.is_ad_active()
end

function M.gameplay_start()
	if gameplay or M.is_ad_active() then return end
	gameplay = true
	platform_send("gameplay_started")
end

function M.gameplay_stop()
	if not gameplay then return end
	gameplay = false
	platform_send("gameplay_stopped")
end

function M.measure(category, what, action)
	analytics.measure(category, what, action)
	if category == "level" then
		if action == "start" then
			if game_ready_sent then
				platform_send("level_started", { level = tostring(what) })
			else
				pending_level_start = what
			end
		elseif action == "complete" then
			platform_send("level_completed", { level = tostring(what) })
		elseif action == "fail" then
			platform_send("level_failed", { level = tostring(what) })
		elseif action == "pause" then
			platform_send("level_paused", { level = tostring(what) })
		elseif action == "resume" then
			platform_send("level_resumed", { level = tostring(what) })
		end
	end
end

function M.rewarded_available()
	return ads.rewarded_available()
end

-- Natural break before the next gameplay (level start / retry).
-- Handled by Playgama Bridge on Web, Unity Ads on Mobile, and skipped on early levels / desktop testing.
function M.commercial_break(level, on_done)
	M.gameplay_stop()
	ads.commercial_break(level, on_done)
end

-- Rewarded video ad. on_done(success).
-- Handled by Playgama Bridge on Web, Unity Ads on Mobile, and simulated on desktop.
function M.rewarded(size, placement, on_done)
	if type(placement) == "function" then
		on_done = placement
		placement = "rewarded"
	end
	M.gameplay_stop()
	ads.rewarded(size, placement, on_done)
end

-- "More games": Yandex Games exposes its catalog through Playgama cross-promo.
-- External links are not allowed on Yandex, so the button is only shown where the
-- platform catalog is available.
function M.has_more_games()
	return M.platform_id() == "yandex"
end

function M.more_games()
	pcall(bridge.cross_promo.show)
end

-- Leaderboard "cafe" (completed levels). Yandex uses the in_game type:
-- the game submits scores and renders the entries itself.
M.LEADERBOARD_ID = "cafe"

function M.leaderboard_available()
	local ok, kind = pcall(bridge.leaderboards.type)
	return ok and kind == "in_game"
end

function M.is_authorized()
	local ok, value = pcall(bridge.player.is_authorized)
	return ok and value == true
end

function M.authorization_supported()
	local ok, value = pcall(bridge.player.is_authorization_supported)
	return ok and value == true
end

function M.authorize(on_done)
	local finished = false
	local function finish(ok)
		if finished then return end
		finished = true
		if on_done then on_done(ok == true) end
	end
	local ok = pcall(bridge.player.authorize, {}, function()
		finish(true)
	end, function()
		finish(false)
	end)
	if not ok then finish(false) end
end

function M.player_id()
	local ok, id = pcall(bridge.player.id)
	if ok and type(id) == "string" then return id end
	return nil
end

function M.submit_score(score)
	if not M.leaderboard_available() then return end
	if not M.is_authorized() then return end
	score = math.max(0, math.floor(tonumber(score) or 0))
	pcall(bridge.leaderboards.set_score, M.LEADERBOARD_ID, score, function() end, function() end)
end

function M.fetch_leaderboard(on_done)
	if not M.leaderboard_available() then
		if on_done then on_done(nil) end
		return
	end
	local finished = false
	local function finish(entries)
		if finished then return end
		finished = true
		if on_done then on_done(entries) end
	end
	local ok = pcall(bridge.leaderboards.get_entries, M.LEADERBOARD_ID, function(_, data)
		finish(data)
	end, function()
		finish(nil)
	end)
	if not ok then finish(nil) end
end

return M
