-- Cafe album: two collections that give the meta a longer arc and frequent rewards.
--   * guests: every served guest visits the cafe again (1..15 visits = 5 hearts);
--   * dishes: every triple of a food (served or to the display case) fills the recipe book
--     (2/5/9 triples = 3 stars).
-- Rewards are credited automatically; hearts and stars also raise the coin multiplier a little.
-- Pure Lua: no Defold API, runs in tools/sim.lua too. Visits and triples are saved, the
-- hearts/stars are derived, so old saves simply start the album from zero.
local config = require "main.modules.config"

local M = {}

M.GUEST_COUNT = #config.CUSTOMERS
M.DISH_COUNT = math.min(config.MAX_FOOD_TYPES or #config.FOOD, #config.FOOD)

M.MAX_HEARTS = 5
M.HEART_VISITS = { 3, 10, 24, 50, 90 }
M.HEART_COINS = { 15, 25, 40, 65, 100 }

M.MAX_STARS = 3
M.STAR_TRIPLES = { 6, 20, 45 }
M.STAR_COINS = { 20, 40, 75 }

-- a small permanent bonus for the collection: +0.25% coins per heart or dish star
M.BONUS_PER_MARK = 0.0025

local function default(data)
	data.guests = data.guests or {}
	data.food = data.food or {}
	return data
end

function M.ensure(data)
	data = default(data or {})
	for i = 1, M.GUEST_COUNT do
		if type(data.guests[i]) ~= "number" then data.guests[i] = 0 end
	end
	for t = 1, M.DISH_COUNT do
		if type(data.food[t]) ~= "number" then data.food[t] = 0 end
	end
	return data
end

-- hearts/stars for a number of visits/triples
function M.hearts(visits)
	local n = 0
	for _, at in ipairs(M.HEART_VISITS) do
		if visits >= at then n = n + 1 end
	end
	return n
end

function M.stars(triples)
	local n = 0
	for _, at in ipairs(M.STAR_TRIPLES) do
		if triples >= at then n = n + 1 end
	end
	return n
end

-- next visit/triple mark (nil when the collection entry is complete)
function M.next_heart(visits)
	for i, at in ipairs(M.HEART_VISITS) do
		if visits < at then return at, M.HEART_COINS[i] end
	end
end

function M.next_star(triples)
	for i, at in ipairs(M.STAR_TRIPLES) do
		if triples < at then return at, M.STAR_COINS[i] end
	end
end

function M.heart_reward(heart)
	return M.HEART_COINS[heart] or 0
end

function M.star_reward(star)
	return M.STAR_COINS[star] or 0
end

function M.guest_visits(data, kind)
	data = M.ensure(data)
	return data.guests[kind] or 0
end

function M.food_triples(data, food)
	data = M.ensure(data)
	return data.food[food] or 0
end

-- totals for the menu badge and the win popup
function M.totals(data)
	data = M.ensure(data)
	local hearts, stars = 0, 0
	for i = 1, M.GUEST_COUNT do hearts = hearts + M.hearts(data.guests[i] or 0) end
	for t = 1, M.DISH_COUNT do stars = stars + M.stars(data.food[t] or 0) end
	return hearts, stars, M.GUEST_COUNT * M.MAX_HEARTS, M.DISH_COUNT * M.MAX_STARS
end

function M.bonus(data)
	local hearts, stars = M.totals(data)
	return (hearts + stars) * M.BONUS_PER_MARK
end

-- Applies a won level: guest_done = served guests per kind, food_triples = triples per food.
-- Returns a report for the win popup and a toast helper:
-- { coins, hearts = { {kind, from, to, coins} }, stars = { {food, from, to, coins} },
--   changed = bool, heart_gain = n, star_gain = n }
function M.apply(data, guest_done, food_triples)
	data = M.ensure(data)
	local rep = { coins = 0, hearts = {}, stars = {}, changed = false, heart_gain = 0, star_gain = 0 }

	for kind, add in pairs(guest_done or {}) do
		if add > 0 then
			local visits = data.guests[kind] or 0
			local before = M.hearts(visits)
			visits = visits + add
			data.guests[kind] = visits
			local after = M.hearts(visits)
			if after > before then
				local coins = 0
				for h = before + 1, after do coins = coins + M.heart_reward(h) end
				rep.coins = rep.coins + coins
				rep.heart_gain = rep.heart_gain + (after - before)
				rep.hearts[#rep.hearts + 1] = { kind = kind, from = before, to = after, coins = coins }
				rep.changed = true
			end
		end
	end

	for food, add in pairs(food_triples or {}) do
		if add > 0 then
			local triples = data.food[food] or 0
			local before = M.stars(triples)
			triples = triples + add
			data.food[food] = triples
			local after = M.stars(triples)
			if after > before then
				local coins = 0
				for s = before + 1, after do coins = coins + M.star_reward(s) end
				rep.coins = rep.coins + coins
				rep.star_gain = rep.star_gain + (after - before)
				rep.stars[#rep.stars + 1] = { food = food, from = before, to = after, coins = coins }
				rep.changed = true
			end
		end
	end

	return rep
end

return M
