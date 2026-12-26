-- Persistent player data through Playgama Bridge storage (Yandex cloud saves /
-- platform storage, with bridge fallback on desktop and mobile).
-- The save is encoded as a compact Lua-literal string under one key so numeric-keyed
-- tables (level stars) survive JSON storage serialization.
local config = require "main.modules.config"
local decor = require "main.modules.decor"
local album = require "main.modules.album"

local ok_bridge, bridge = pcall(require, "bridge.bridge")
if not ok_bridge then bridge = nil end

local M = {}

local VERSION = 1
local SAVE_KEY = "save"

local function defaults()
	return {
		version = VERSION,
		level = 1,
		coins = 0,
		decor = {},
		boosters = {
			undo = config.START_BOOSTERS.undo,
			shuffle = config.START_BOOSTERS.shuffle,
			rush = config.START_BOOSTERS.rush,
		},
		sound = true,
		music = true,
		lang = "",
		stars = {},
		tips = {},
		missions = { list = {}, done = 0, serial = 0 },
		star_chest = 0,
		streak = 0,
		cafe_level = 1,     -- highest cafe level whose reward was paid
		album = { guests = {}, food = {} }, -- cafe album: visits per guest, triples per dish
	}
end

M.data = defaults()

local function encode_value(v)
	local t = type(v)
	if t == "table" then
		local parts = {}
		for k, val in pairs(v) do
			local kt = type(k)
			local vt = type(val)
			if (kt == "string" or kt == "number")
				and (vt == "string" or vt == "number" or vt == "boolean" or vt == "table") then
				local key = kt == "string" and ("[" .. string.format("%q", k) .. "]") or ("[" .. tostring(k) .. "]")
				parts[#parts + 1] = key .. "=" .. encode_value(val)
			end
		end
		return "{" .. table.concat(parts, ",") .. "}"
	elseif t == "string" then
		return string.format("%q", v)
	elseif t == "number" then
		if v ~= v or v == math.huge or v == -math.huge then return "0" end
		return tostring(v)
	elseif t == "boolean" then
		return tostring(v)
	end
	return "nil"
end

local function decode_value(s)
	if type(s) ~= "string" or s == "" then return nil end
	local loader = loadstring or load
	local fn = loader and loader("return " .. s)
	if not fn then return nil end
	local ok, value = pcall(fn)
	if ok and type(value) == "table" then return value end
	return nil
end

local function merge(dst, src)
	for k, v in pairs(src) do
		if type(v) == "table" and type(dst[k]) == "table" then
			merge(dst[k], v)
		elseif dst[k] == nil or type(dst[k]) == type(v) then
			dst[k] = v
		end
	end
end

local function finalize(d)
	-- saves from before cafe levels: no rewards for levels reached back then
	d.cafe_level = math.max(d.cafe_level, decor.cafe_level(d.decor))
	d.album = album.ensure(d.album)
	M.data = d
end

function M.load(fresh, on_done)
	local d = defaults()
	if fresh or not bridge or not bridge.storage or not bridge.storage.get then
		finalize(d)
		if on_done then on_done() end
		return
	end
	local done = false
	local function complete(saved)
		if done then return end
		done = true
		if type(saved) == "string" then saved = decode_value(saved) end
		if type(saved) == "table" then merge(d, saved) end
		finalize(d)
		if on_done then on_done() end
	end
	local ok = pcall(bridge.storage.get, { SAVE_KEY }, function(_, data)
		complete(data and data[SAVE_KEY])
	end, function()
		complete(nil)
	end)
	if not ok then complete(nil) end
end

function M.save()
	if not bridge or not bridge.storage or not bridge.storage.set then return end
	pcall(bridge.storage.set, { [SAVE_KEY] = encode_value(M.data) }, function() end, function() end)
end

-- Number of finished levels: the "cafe" Yandex leaderboard score.
function M.completed_levels()
	return math.max(0, (M.data.level or 1) - 1)
end

function M.coin_mult()
	return decor.coin_mult(M.data.decor) * (1 + album.bonus(M.data.album))
end

function M.add_coins(n)
	M.data.coins = M.data.coins + n
end

-- Returns true and, when the purchase reached a new cafe level, its reward
-- ({ coins, booster, cafe_level }). The reward is credited here, in the same save.
function M.buy_decor(id)
	local price = decor.next_price(M.data.decor, id)
	if not price or M.data.coins < price then return false end
	M.data.coins = M.data.coins - price
	M.data.decor[id] = decor.tier(M.data.decor, id) + 1
	local reward
	local lvl = decor.cafe_level(M.data.decor)
	if lvl > M.data.cafe_level then
		M.data.cafe_level = lvl
		reward = decor.level_reward(lvl)
		reward.cafe_level = lvl
		M.add_coins(reward.coins)
		M.data.boosters[reward.booster] = (M.data.boosters[reward.booster] or 0) + 1
	end
	M.save()
	return true, reward
end

function M.can_decorate()
	local p = decor.cheapest(M.data.decor)
	return p ~= nil and M.data.coins >= p
end

-- ---------------------------------------------------------------- cafe album
-- Heart/star rewards are credited automatically; the menu button only needs a hint
-- that something new happened (not saved: it is just a session nudge).
M.album_unseen = 0

function M.apply_album(r)
	local rep = album.apply(M.data.album, r.guest_done, r.food_triples)
	if rep.coins > 0 then M.add_coins(rep.coins) end
	if rep.changed then M.album_unseen = M.album_unseen + rep.heart_gain + rep.star_gain end
	M.save()
	return rep
end

function M.album_totals()
	return album.totals(M.data.album)
end

function M.clear_album_unseen()
	M.album_unseen = 0
end

function M.streak_mult()
	local s = M.data.streak or 0
	if s >= 3 then
		return 1 + (config.STREAK_BONUS[3] or 0.30)
	elseif s == 2 then
		return 1 + (config.STREAK_BONUS[2] or 0.15)
	end
	return 1
end

function M.reset_streak()
	if (M.data.streak or 0) > 0 then
		M.data.streak = 0
		M.save()
	end
end

function M.star_chest_progress()
	return M.data.star_chest or 0, config.STAR_CHEST_GOAL
end

function M.can_open_star_chest()
	return (M.data.star_chest or 0) >= config.STAR_CHEST_GOAL
end

function M.open_star_chest()
	if not M.can_open_star_chest() then return nil end
	M.data.star_chest = math.max(0, (M.data.star_chest or 0) - config.STAR_CHEST_GOAL)
	M.add_coins(config.STAR_CHEST_COINS)
	local booster_pool = { "undo", "shuffle", "rush" }
	local b = booster_pool[math.random(#booster_pool)]
	M.data.boosters[b] = (M.data.boosters[b] or 0) + 1
	M.save()
	return {
		coins = config.STAR_CHEST_COINS,
		booster = b,
		star_chest = M.data.star_chest,
	}
end

function M.finish_level(level, stars, coins)
	local best = M.data.stars[level] or 0
	if stars > best then M.data.stars[level] = stars end
	M.add_coins(coins)
	if level >= M.data.level then M.data.level = level + 1 end
	M.data.star_chest = (M.data.star_chest or 0) + stars
	M.data.streak = (M.data.streak or 0) + 1
	M.save()
end

-- ---------------------------------------------------------------- session gifts
-- Gifts for minutes of level play in this page session (not saved: the track restarts
-- with every visit). Time is added by the controller only while a level is running.
M.play_time = 0
M.gifts_taken = 0

function M.gift_time(i)
	local times = config.GIFT_TIMES
	if i <= #times then return times[i] end
	return times[#times] + (i - #times) * config.GIFT_REPEAT
end

-- seconds of play left to the next gift (0 = ready), and the progress 0..1
function M.gift_state()
	local i = M.gifts_taken + 1
	local at, from = M.gift_time(i), i > 1 and M.gift_time(i - 1) or 0
	local left = math.max(0, at - M.play_time)
	return left, math.min(1, (M.play_time - from) / (at - from))
end

function M.gift_ready()
	return (M.gift_state()) <= 0
end

function M.claim_gift()
	if not M.gift_ready() then return nil end
	M.gifts_taken = M.gifts_taken + 1
	local g = config.GIFTS[M.gifts_taken] or config.GIFT_LATER
	M.add_coins(g.coins or 0)
	if g.booster then M.data.boosters[g.booster] = (M.data.boosters[g.booster] or 0) + 1 end
	M.save()
	return { coins = g.coins or 0, booster = g.booster, gift = true }
end

-- one-time tips
function M.tip_seen(key)
	return M.data.tips[key] == true
end

function M.mark_tip(key)
	M.data.tips[key] = true
	M.save()
end

return M
