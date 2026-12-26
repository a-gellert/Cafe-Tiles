# Project Architecture & Guidelines

## Core Principles
1. **Target platform**: Yandex Games (wasm-web via Playgama Bridge). Small download (release zip ≈3.5 MB), instant start, portrait (mobile) and landscape (desktop).
2. **GUI only**: there are no game objects with sprites. Everything is drawn by one GUI component (`main/gui/game.gui`) whose nodes are created from code. The `.gui` file only declares the atlas (`game`) and the font (`main`); `adjust_reference` is `ADJUST_REFERENCE_DISABLED`.
3. **Virtual canvas**: `main/modules/layout.lua` maps the window to 720x1280 (portrait, aspect < 0.9) or 1600x900 (landscape) virtual units. The render script uses the same module for the GUI projection. Input: `x = action.x / display.width * vw`.
4. **Logic in pure Lua**: `session.lua`, `board.lua`, `levels.lua`, `rng.lua`, `config.lua` use no Defold API and run in `tools/sim.lua` (LuaJIT). Views never change game state directly; they call session functions and animate `s.events`.
5. **Determinism**: levels use `rng.lua` (Park-Miller), never `math.random` (HTML5 runs Lua 5.1, desktop LuaJIT). `math.random` is allowed only for visual effects.
6. **Rebuildable views**: on resize or orientation change the whole screen is rebuilt from state (`app.rebuild`). Delayed view callbacks go through `ui.after`, which drops them after a rebuild; callbacks made while a popup is built are also dropped when that popup closes (`ui.popup_gen`). Never compare GUI nodes with `==` after they might be deleted (Defold raises "Deleted node"); compare tokens.
7. **Playgama Bridge / Yandex Games** (`main/modules/playgama.lua`, `bridge-defold` v2.5.0): `gameplay_start` / `gameplay_stop` platform messages on the first successful tap of a level (idempotent) and on pause / result popups / menu, `game_ready` after the first playable frame, `commercial_break` before a level starts (from level 5, no own ad timers: Playgama Bridge paces ads), `rewarded` for rush order, second chance, x2 coins and empty boosters (reward granted only in the bridge `rewarded` state). Progress is saved/loaded through `bridge.storage`, language via `bridge.platform.language`, audio/pause via platform events, and "More games" via `bridge.cross_promo` (Yandex catalog; external links are not allowed on Yandex). Leaderboard `cafe` (`bridge.leaderboards`, `in_game` type on Yandex) stores completed levels (`progress.completed_levels()`): submitted on startup/win when authorized, popup `popups.leaderboard` shows `get_entries` with a sign-in button via `bridge.player.authorize`. Input and the session update are paused while an ad is active or the platform is paused.
8. **Localization**: every visible string comes from `main/modules/i18n.lua` (en, ru, es, pt, de, fr, tr). Glyphs must exist in `main/assets/fonts/main.font` (`tools/gen_font.js`).

## Defold 1.14 API notes
- Node factories are `gui.new_box_node` / `gui.new_text_node`.
- `gui.get_text_metrics_from_node` is gone: use `resource.get_text_metrics(gui.get_font_resource("main"), text)` (`ui.text_width`).
- The DF font material is tagged `gui`, so the single `gui` predicate draws text too.

## Directory Structure
- `main/modules/` game rules, economy, save, SDK wrappers.
- `main/gui/` views (`game_view`, `menu_view`, `cafe_view`, `popups`, `meta_view`), helpers (`ui.lua`), generated `sprite_sizes.lua`.
- `main/assets/` generated PNGs + `game.atlas`, OGG/WAV sounds (`main/sounds.go` is generated too), Nunito Black font.
- `main/game.appmanifest` trims the HTML5 engine (no physics, particles, profiler, Basis, ...). Do not use an excluded engine feature without editing it.
- `tools/` asset generators, `sim.lua` (greedy bot), `sim_casual.lua` (casual player, jam popups), `web_smoke.js`, build scripts.

## Mandatory Rule for Agents
Before changing the code read this file and [docs/KNOWLEDGE_BASE.md](docs/KNOWLEDGE_BASE.md). Design rule: a calm cafe for everyone. Guests never leave unserved (patience only scales tips), every triple pays (orders x2, the display case the base price), warnings stay soft (no red alarms, no shaking), and the palette stays neutral (cream, caramel, teal, terracotta, espresso; no pink or lilac themes). Rewarded button rules: a rewarded button always has a plain alternative that is at least as big and sits above or next to it, rewarded buttons are never green, and rewarded buttons are hidden when the platform does not support rewarded ads. Balance changes go through `tools/sim.lua`. Record every gameplay, balance, UI or monetization change in the knowledge base change log. Regenerate assets with the tools instead of editing generated files (`game.atlas`, `sprite_sizes.lua`, `main.font`, `sounds.go`, PNG/OGG/WAV).
