-- Unity Ads SDK wrapper for Defold (AGulev/defold-extension-unity-ads).
-- Handles initialization, preloading, callbacks, ad events, and safe fallbacks.
local analytics = require "main.modules.analytics"

local M = {}

local sdk_initialized = false
local ad_active = false
local loaded = {}
local loading = {}
local pending_callbacks = {}

local config = {
	game_id = "5429369",
	interstitial_id = "Interstitial_Android",
	rewarded_id = "Rewarded_Android",
	test_mode = false,
}

local function sdk()
	return rawget(_G, "unityads")
end

function M.available()
	return sdk() ~= nil
end

function M.is_ad_active()
	return ad_active
end

function M.is_loaded(placement_id)
	return loaded[placement_id] == true
end

function M.get_interstitial_id()
	return config.interstitial_id
end

function M.get_rewarded_id()
	return config.rewarded_id
end

local function get_ad_type(placement_id)
	if placement_id == config.rewarded_id or (placement_id and placement_id:find("Rewarded")) then
		return "RewardedVideo"
	end
	return "Interstitial"
end

local function finish_show(placement_id, success)
	local cb = pending_callbacks[placement_id]
	pending_callbacks[placement_id] = nil
	if cb then
		cb(success == true)
	end
end

local function on_unityads_event(self, message_id, message)
	local u = sdk()
	if not u then return end

	-- 1. Initialization
	if message_id == u.MSG_INIT then
		if message.event == u.EVENT_COMPLETED or message.event == u.EVENT_INITIALIZED then
			sdk_initialized = true
			-- Preload default placements immediately
			M.load(config.interstitial_id)
			M.load(config.rewarded_id)
		elseif message.event == u.EVENT_SDK_ERROR then
			sdk_initialized = false
		end

	-- 2. Loading
	elseif message_id == u.MSG_LOAD then
		local pid = message.placement_id
		if message.event == u.EVENT_LOADED then
			if pid then
				loaded[pid] = true
				loading[pid] = false
			end
		elseif message.event == u.EVENT_SDK_ERROR then
			if pid then
				loaded[pid] = false
				loading[pid] = false
			end
		end

	-- 3. Show
	elseif message_id == u.MSG_SHOW then
		local pid = message.placement_id or config.interstitial_id
		local ad_type = get_ad_type(pid)

		if message.event == u.EVENT_DID_SHOW or message.event == u.EVENT_START then
			ad_active = true
			analytics.ad_event("Show", ad_type, "unityads", pid)
		elseif message.event == u.EVENT_CLICKED then
			analytics.ad_event("Clicked", ad_type, "unityads", pid)
		elseif message.event == u.EVENT_COMPLETED then
			ad_active = false
			loaded[pid] = false
			M.load(pid)
			analytics.ad_event("RewardReceived", ad_type, "unityads", pid)
			finish_show(pid, true)
		elseif message.event == u.EVENT_SKIPPED then
			ad_active = false
			loaded[pid] = false
			M.load(pid)
			-- For rewarded: skipped means no reward
			-- For interstitial: considered finished
			finish_show(pid, ad_type == "Interstitial")
		elseif message.event == u.EVENT_SDK_ERROR or message.event == u.EVENT_JSON_ERROR then
			ad_active = false
			loaded[pid] = false
			M.load(pid)
			local reason = message.error and tostring(message.error) or "Error"
			analytics.ad_event("FailedShow", ad_type, "unityads", pid, nil, reason)
			finish_show(pid, false)
		end
	end
end

function M.init(on_ready)
	local u = sdk()
	if not u then
		if on_ready then on_ready(false) end
		return false
	end

	-- Detect platform and load settings
	local sys_info = sys.get_sys_info and sys.get_sys_info() or {}
	local is_ios = sys_info.system_name == "iPhone OS" or sys_info.system_name == "iOS"

	if is_ios then
		config.game_id = sys.get_config_string("unityads.game_id_ios", "5429368")
		config.interstitial_id = sys.get_config_string("unityads.ad_unit_interstitial_ios", "Interstitial_iOS")
		config.rewarded_id = sys.get_config_string("unityads.ad_unit_rewarded_ios", "Rewarded_iOS")
	else
		config.game_id = sys.get_config_string("unityads.game_id_android", "5429369")
		config.interstitial_id = sys.get_config_string("unityads.ad_unit_interstitial_android", "Interstitial_Android")
		config.rewarded_id = sys.get_config_string("unityads.ad_unit_rewarded_android", "Rewarded_Android")
	end
	config.test_mode = sys.get_config_int("unityads.test_mode", 0) == 1

	if u.is_initialized and u.is_initialized() then
		sdk_initialized = true
		M.load(config.interstitial_id)
		M.load(config.rewarded_id)
		if on_ready then on_ready(true) end
		return true
	end

	u.set_callback(on_unityads_event)
	u.initialize(config.game_id, on_unityads_event, config.test_mode)
	return true
end

function M.load(placement_id)
	local u = sdk()
	if not u or not placement_id then return false end
	if loading[placement_id] or loaded[placement_id] then return true end

	loading[placement_id] = true
	local ok, err = pcall(u.load, placement_id)
	if not ok then
		loading[placement_id] = false
		return false
	end
	return true
end

function M.show(placement_id, on_done)
	local u = sdk()
	if not (u and placement_id) then
		if on_done then on_done(false) end
		return false
	end

	-- If not yet loaded, queue load and don't stall the user
	if not loaded[placement_id] then
		M.load(placement_id)
		if on_done then on_done(false) end
		return false
	end

	pending_callbacks[placement_id] = on_done
	ad_active = true

	local ok, err = pcall(u.show, placement_id)
	if not ok then
		ad_active = false
		pending_callbacks[placement_id] = nil
		loaded[placement_id] = false
		M.load(placement_id)
		if on_done then on_done(false) end
		return false
	end
	return true
end

function M.show_interstitial(on_done)
	return M.show(config.interstitial_id, on_done)
end

function M.show_rewarded(on_done)
	return M.show(config.rewarded_id, on_done)
end

return M
