-- The cafe interior drawn from the bought decor tiers.
-- mode "strip": wall + counter only (portrait gameplay, customers in front of the wall)
-- mode "full":  wall, counter and floor with furniture (menu, decor shop, landscape gameplay)
-- build() also records which nodes belong to which decor item, so a purchase can be
-- revealed with an animation (M.reveal).
local ui = require "main.gui.ui"
local decor = require "main.modules.decor"

local M = {}

local V3 = vmath.vector3
local H = ui.hex

-- [tier] = wall color, pattern sprite, pattern color, awning color
-- (a coffee-house look for everyone: cream and terracotta, sage, harbour blue, mustard and brick)
local WALL = {
	[0] = { "#f5e9da", "pat_stripes", "#ecdcc6", "#e07a5f" },
	[1] = { "#dcebdc", "pat_stripes", "#cbe0cb", "#4a9b7f" },
	[2] = { "#dde8f0", "pat_dots", "#c9d9e6", "#3d6e9e" },
	[3] = { "#f6e3b4", "pat_diamond", "#ead08f", "#c8553d" },
}
-- [tier] = front color, top plank color, panel line color
local COUNTER = {
	[0] = { "#d9a07a", "#9c623f", "#c98f6a" },
	[1] = { "#f7f1e8", "#c9b4a5", "#e8ddd0" },
	[2] = { "#a8d5c2", "#f7f1e8", "#8cc4ae" },
	[3] = { "#7a4e33", "#f2ece4", "#6a4229" },
}
-- [tier] = floor color, pattern sprite, pattern color
local FLOOR = {
	[0] = { "#e3c4a8", nil, nil },
	[1] = { "#f1e9df", "pat_checker", "#ffffff" },
	[2] = { "#d9a77f", "pat_planks", "#e9bf98" },
	[3] = { "#d3dce2", "pat_checker", "#ffffff" },
}

local function tiled(parent, sprite, cx, cy, w, h, cell, color, list)
	local nx, ny = math.ceil(w / cell), math.ceil(h / cell)
	local x0 = cx - nx * cell / 2 + cell / 2
	local y0 = cy + ny * cell / 2 - cell / 2
	for j = 0, ny - 1 do
		for i = 0, nx - 1 do
			local n = ui.box(parent, sprite, x0 + i * cell, y0 - j * cell, cell + 1, cell + 1, color)
			if list then list[#list + 1] = n end
		end
	end
end

-- Builds the cafe into `parent` for a w x h region centered at the parent origin.
-- counter_y: local y of the counter top.
-- Returns { root, seats = pane for customers, items = { [id] = { paint = {}, pop = {} } } }:
-- "paint" nodes are surfaces (wall, floor, counter), "pop" nodes are objects.
function M.build(parent, w, h, counter_y, opts)
	local owned = opts.decor or {}
	local t_wall = decor.tier(owned, "wall")
	local t_counter = decor.tier(owned, "counter")
	local t_lights = decor.tier(owned, "lights")
	local t_plants = decor.tier(owned, "plants")
	local t_floor = decor.tier(owned, "floor")
	local t_kitchen = decor.tier(owned, "kitchen")
	local t_flowers = decor.tier(owned, "flowers")
	local full = opts.mode == "full"
	local top, bottom = h / 2, -h / 2
	local counter_h = opts.counter_h or 70
	local seat_scale = opts.seat_scale or 1

	local items = {}
	for _, it in ipairs(decor.ITEMS) do items[it.id] = { paint = {}, pop = {} } end
	local function pop(id, n)
		local l = items[id].pop
		l[#l + 1] = n
		return n
	end
	local function paint(id, n)
		local l = items[id].paint
		l[#l + 1] = n
		return n
	end

	-- clip everything to the region
	local root = ui.box(parent, nil, 0, 0, w, h, vmath.vector4(1, 1, 1, 1))
	gui.set_clipping_mode(root, gui.CLIPPING_MODE_STENCIL)
	gui.set_clipping_visible(root, false)

	-- wall
	local wall = WALL[t_wall]
	local wall_bottom = counter_y - 10
	local wall_h = top - wall_bottom
	paint("wall", ui.box(root, "square", 0, wall_bottom + wall_h / 2, w, wall_h, H(wall[1])))
	tiled(root, wall[2], 0, wall_bottom + wall_h / 2, w, wall_h, 72, H(wall[3]), items.wall.paint)
	ui.box(root, "square", 0, wall_bottom + 30, w, 60, H(wall[3], 0.6))
	ui.box(root, "square", 0, wall_bottom + 62, w, 6, H("#ffffff", 0.7))

	-- customers layout coordinates to avoid overlapping
	local in_game = opts.in_game
	local seat_step = opts.seat_step or (full and 190 or 212)
	-- wings: free counter space on left and right outside the customer zone
	local c_span = (in_game or not full) and (seat_step * seat_scale + 66 * seat_scale) or (w * 0.28)
	local wing_w = math.max(64, w / 2 - c_span)
	local left_wing_x = -w / 2 + wing_w * 0.48
	local right_wing_x = w / 2 - wing_w * 0.48
	-- gaps: spaces between customers
	local gap_l = in_game and (-seat_step * seat_scale * 0.5) or (-w * 0.18)
	local gap_r = in_game and (seat_step * seat_scale * 0.5) or (w * 0.08)

	-- windows and wall decor
	local wy = math.min(counter_y + (full and 190 or 140), top - 110)
	local windows = full and { { -w * 0.28, wy, 200 }, { w * 0.06, wy, 200 } }
		or { { -w * 0.24, wy + 10, 160 }, { w * 0.24, wy + 10, 160 } }
	for _, wnd in ipairs(windows) do
		ui.icon(root, "window", wnd[1], wnd[2], wnd[3])
		-- flower boxes under the windows
		if t_flowers >= 2 then pop("flowers", ui.icon(root, "flower_box", wnd[1], wnd[2] - wnd[3] * 0.47, wnd[3] * 0.92)) end
	end
	-- wall clock (appears when wall is decorated)
	if t_wall >= 1 then
		if full then
			pop("wall", ui.icon(root, "wall_clock", -w * 0.11, wy + 20, 72))
		else
			pop("wall", ui.icon(root, "wall_clock", 0, wy + 58, 62))
		end
	end
	if t_kitchen >= 1 then
		if full then
			pop("kitchen", ui.icon(root, "menu_board", w * 0.35, wy + 15, 140))
		else
			pop("kitchen", ui.icon(root, "menu_board", 0, wy + 15, 96))
		end
	end
	if t_plants >= 3 then
		local ph_size = full and 96 or 76
		pop("plants", ui.icon(root, "plant_hang", -w / 2 + ph_size * 0.52, top - ph_size * 0.55, ph_size))
		pop("plants", ui.icon(root, "plant_hang", w / 2 - ph_size * 0.52, top - ph_size * 0.55, ph_size))
	end

	-- lights (hang gracefully in gaps and wings so they never overlap speech bubbles)
	if t_lights >= 1 then
		local xs = (t_lights >= 2) and { left_wing_x, (full and 0 or (w * 0.0)), right_wing_x } or { gap_l, gap_r }
		local lamp_size = full and 88 or 72
		local ly = top - (full and 76 or 50)
		for _, x in ipairs(xs) do
			local glow = ui.box(root, "glow", x, ly - 16, full and 160 or 120, full and 160 or 120, H("#ffe9a8", 0.42))
			pop("lights", ui.icon(root, "lamp", x, ly, lamp_size))
			if opts.animate then ui.pulse(glow, 1.06, 1.4) end
		end
	end

	-- awning
	local seg = 96
	local n = math.ceil(w / seg) + 1
	for i = 0, n - 1 do
		paint("wall", ui.box(root, "awning", -n * seg / 2 + seg / 2 + i * seg, top - 26, seg + 1, 64, H(wall[4])))
	end
	local gn = math.ceil(w / 256) + 1
	if t_flowers >= 3 then
		for i = 0, gn - 1 do pop("flowers", ui.box(root, "flower_garland", -gn * 128 + 128 + i * 256, top - 40, 256, 54)) end
	end
	if t_lights >= 3 then
		local gy = t_flowers >= 3 and (top - 58) or (top - 44)
		for i = 0, gn - 1 do
			local g = pop("lights", ui.box(root, "garland", -gn * 128 + 128 + i * 256, gy, 256, 52))
			if opts.animate then
				gui.animate(g, "color.w", 0.75, gui.EASING_INOUTSINE, 0.8 + i * 0.13, 0, nil, gui.PLAYBACK_LOOP_PINGPONG)
			end
		end
	end

	-- customers stand behind the counter
	local seats = ui.pane(root, 0, counter_y)

	-- floor (full mode)
	local floor_top = counter_y - counter_h
	if full and floor_top > bottom then
		local fl = FLOOR[t_floor]
		local fh = floor_top - bottom
		paint("floor", ui.box(root, "square", 0, bottom + fh / 2, w, fh, H(fl[1])))
		if fl[2] then tiled(root, fl[2], 0, bottom + fh / 2, w, fh, 64, H(fl[3], 0.55), items.floor.paint) end
		ui.box(root, "square", 0, floor_top - 4, w, 8, H("#000000", 0.12))
		local fy = floor_top - math.min(fh * 0.45, 150)
		local tsize = math.min(180, fh * 1.05)
		if t_floor >= 3 then
			pop("floor", ui.icon(root, "rug", -w * 0.1, fy - 14, math.min(260, w * 0.45)))
		end
		pop("floor", ui.icon(root, "table", -w * 0.28, fy, tsize))
		if t_floor >= 2 then
			pop("floor", ui.icon(root, "table_lounge", w * 0.08, fy - 6, tsize))
		end
		if t_plants >= 2 then
			pop("plants", ui.icon(root, "plant_big", w / 2 - 76, floor_top - 85, math.min(210, fh * 1.1)))
		end
		if t_kitchen >= 3 then
			pop("kitchen", ui.icon(root, "pastry_showcase", w * 0.24, fy - 10, math.min(130, fh * 0.88)))
		end
	end

	-- counter
	local cc = COUNTER[t_counter]
	local front_bottom = full and (counter_y - counter_h) or bottom
	local fh = counter_y - front_bottom
	paint("counter", ui.box(root, "square", 0, front_bottom + fh / 2, w, fh, H(cc[1])))
	local step = 150
	local k = math.ceil(w / step)
	for i = 0, k do
		local x = -k * step / 2 + i * step
		paint("counter", ui.box(root, "square", x, front_bottom + fh / 2 - 6, 6, fh - 30, H(cc[3])))
	end
	paint("counter", ui.box(root, "square", 0, counter_y - 3, w, 22, H(cc[2])))
	ui.box(root, "square", 0, counter_y - 16, w, 5, H("#000000", 0.15))

	-- things on the counter (placed on left/right wings and inner gaps with zero customer overlap)
	local ty = counter_y + 4
	local msize = math.min(94, math.max(68, wing_w * 0.92))
	if t_counter >= 1 then
		local mx = left_wing_x
		local m = pop("counter", ui.icon(root, "coffee_machine", mx, ty + msize * 0.42, msize))
		gui.set_pivot(m, gui.PIVOT_CENTER)
		-- fresh coffee: steam curls up from the machine
		if opts.animate then
			for k = 1, 3 do
				local sx = mx + (k - 2) * msize * 0.12
				local p = ui.box(root, "puff", sx, ty + msize * 0.45 + 16, 24, 24, H("#ffffff", 0))
				local d = (k - 1) * 0.7
				gui.animate(p, "position.y", ty + msize * 0.45 + 70, gui.EASING_OUTSINE, 2.1, d, nil, gui.PLAYBACK_LOOP_FORWARD)
				gui.animate(p, "size", V3(50, 50, 0), gui.EASING_OUTSINE, 2.1, d, nil, gui.PLAYBACK_LOOP_FORWARD)
				gui.animate(p, "color.w", 0.5, gui.EASING_INOUTSINE, 1.05, d, nil, gui.PLAYBACK_LOOP_PINGPONG)
				gui.animate(p, "position.x", sx + 6, gui.EASING_INOUTSINE, 0.7, d, nil, gui.PLAYBACK_LOOP_PINGPONG)
			end
		end
	end
	if t_kitchen >= 2 then
		local cx = right_wing_x
		pop("kitchen", ui.icon(root, "cake_display", cx, ty + msize * 0.42, msize))
	end
	-- cash register order terminal (decor counter tier 2+)
	if t_counter >= 2 then
		if full then
			pop("counter", ui.icon(root, "cash_register", -w * 0.14, ty + 20, 58))
		elseif t_kitchen < 2 then
			pop("counter", ui.icon(root, "cash_register", right_wing_x, ty + 22, 60))
		end
	end
	-- plants and flowers go into the natural gaps between the customers
	local gap_size = math.min(58, math.max(40, (seat_step * seat_scale - 136 * seat_scale) * 0.9))
	if t_plants >= 1 then
		pop("plants", ui.icon(root, "plant_small", gap_l, ty + gap_size * 0.42, gap_size))
	end
	if t_flowers >= 1 then
		pop("flowers", ui.icon(root, "vase", gap_r, ty + gap_size * 0.45, gap_size))
	elseif t_plants >= 2 and not full then
		pop("plants", ui.icon(root, "plant_small", gap_r, ty + gap_size * 0.42, gap_size))
	end

	return { root = root, seats = seats, items = items }
end

-- A just-bought tier appears: surfaces repaint in a wave from the middle (big ones flash
-- white), objects pop in one by one with sparkles. Returns the time it takes.
function M.reveal(cv, id)
	local it = cv.items[id]
	if not it then return 0 end
	local last = 0
	for _, n in ipairs(it.paint) do
		local size = gui.get_size(n)
		if size.x > 200 or size.y > 200 then
			local c = gui.get_color(n)
			gui.set_color(n, vmath.vector4(1, 1, 1, c.w))
			gui.animate(n, "color", c, gui.EASING_OUTQUAD, 0.7, 0.1)
		else
			local p = gui.get_position(n)
			local delay = math.sqrt(p.x * p.x + p.y * p.y) * 0.0011
			local s = gui.get_scale(n)
			gui.set_scale(n, V3(0.01, 0.01, 1))
			gui.animate(n, "scale", s, gui.EASING_OUTBACK, 0.35, delay)
			last = math.max(last, delay + 0.35)
		end
	end
	for k, n in ipairs(it.pop) do
		local s = gui.get_scale(n)
		local delay = 0.15 + (k - 1) * 0.12
		gui.set_scale(n, V3(0.01, 0.01, 1))
		gui.animate(n, "scale", s, gui.EASING_OUTBACK, 0.45, delay)
		local p = gui.get_position(n)
		ui.after(delay + 0.12, function()
			ui.burst(cv.root, p.x, p.y, 10, nil, 120)
			ui.ring(cv.root, p.x, p.y, 220, ui.WHITE, 0.4)
		end)
		last = math.max(last, delay + 0.45)
	end
	return last
end

-- Small sample of a decor tier for shop cards and goals: a paint chip for the wallpaper,
-- the counter and the floor, the item sprite for the rest.
function M.swatch(parent, id, tier, x, y, size)
	if id == "wall" or id == "counter" or id == "floor" then
		local chip = ui.box(parent, "square", x, y, size, size, ui.WHITE)
		local s = size - 8
		if id == "wall" then
			local c = WALL[tier] or WALL[0]
			ui.box(chip, "square", 0, 0, s, s, H(c[1]))
			tiled(chip, c[2], 0, 0, s, s, s / 2, H(c[3]))
			ui.box(chip, "awning", 0, s / 2 - s * 0.12, s, s * 0.24, H(c[4]))
			if tier >= 2 then ui.icon(chip, "wall_clock", 0, -s * 0.1, s * 0.44) end
		elseif id == "counter" then
			local c = COUNTER[tier] or COUNTER[0]
			ui.box(chip, "square", 0, 0, s, s, H(c[1]))
			ui.box(chip, "square", -s / 4, -s * 0.08, 4, s * 0.6, H(c[3]))
			ui.box(chip, "square", s / 4, -s * 0.08, 4, s * 0.6, H(c[3]))
			ui.box(chip, "square", 0, s / 2 - s * 0.1, s, s * 0.2, H(c[2]))
			if tier == 1 then
				ui.icon(chip, "coffee_machine", 0, 2, s * 0.58)
			elseif tier == 2 then
				ui.icon(chip, "cash_register", 0, 2, s * 0.58)
			elseif tier >= 3 then
				ui.icon(chip, "coffee_machine", -s * 0.18, 0, s * 0.46)
				ui.icon(chip, "cash_register", s * 0.22, 0, s * 0.42)
			end
		else
			local c = FLOOR[tier] or FLOOR[0]
			ui.box(chip, "square", 0, 0, s, s, H(c[1]))
			if c[2] then tiled(chip, c[2], 0, 0, s, s, s / 2, H(c[3], 0.55)) end
			if tier == 1 then
				ui.icon(chip, "table", 0, 0, s * 0.68)
			elseif tier == 2 then
				ui.icon(chip, "table_lounge", 0, 0, s * 0.68)
			elseif tier >= 3 then
				ui.icon(chip, "rug", 0, -s * 0.08, s * 0.76)
				ui.icon(chip, "table_lounge", 0, s * 0.06, s * 0.52)
			end
		end
		return chip
	end
	local icon = decor.item(id).icon
	if id == "kitchen" then
		icon = (tier == 1 and "menu_board") or (tier == 2 and "cake_display") or "pastry_showcase"
	elseif id == "plants" then
		icon = (tier == 1 and "plant_small") or (tier == 2 and "plant_big") or "plant_hang"
	elseif id == "flowers" then
		icon = (tier == 1 and "vase") or (tier == 2 and "flower_box") or "flower_garland"
	elseif id == "lights" then
		icon = (tier <= 2 and "lamp") or "garland"
	end
	return ui.icon(parent, icon, x, y, size)
end

return M
