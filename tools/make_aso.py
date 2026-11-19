import os
import sys
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

CANVAS_W, CANVAS_H = 1080, 1920
FONT_PATH = "main/assets/fonts/Nunito-Black.ttf"

# Colors
C_ESPRESSO = (43, 29, 22)
C_MOCHA = (105, 78, 62)
C_WHITE = (255, 255, 255)
C_GOLD = (235, 160, 48)
C_TEAL = (38, 142, 130)
C_ORANGE = (230, 95, 50)
C_CORAL = (235, 107, 86)
C_CARAMEL = (168, 107, 65)
C_PLUM = (130, 80, 140)

def get_font(size):
    return ImageFont.truetype(FONT_PATH, size)

def create_gradient_bg(color_top, color_bottom):
    base = Image.new("RGBA", (CANVAS_W, CANVAS_H), color_top)
    draw = ImageDraw.Draw(base)
    for y in range(CANVAS_H):
        t = y / (CANVAS_H - 1)
        t = t * t * (3 - 2 * t)
        r = int(color_top[0] + (color_bottom[0] - color_top[0]) * t)
        g = int(color_top[1] + (color_bottom[1] - color_top[1]) * t)
        b = int(color_top[2] + (color_bottom[2] - color_top[2]) * t)
        draw.line([(0, y), (CANVAS_W, y)], fill=(r, g, b, 255))
    
    # Subtle dots pattern in header
    dot_overlay = Image.new("RGBA", (CANVAS_W, CANVAS_H), (0, 0, 0, 0))
    dot_draw = ImageDraw.Draw(dot_overlay)
    dot_color = (255, 255, 255, 22)
    spacing = 46
    for x in range(24, CANVAS_W, spacing):
        for y in range(20, 360, spacing):
            dot_draw.ellipse([x - 2, y - 2, x + 2, y + 2], fill=dot_color)
    
    # Soft glowing radial halo
    glow = Image.new("RGBA", (CANVAS_W, CANVAS_H), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)
    cx, cy = CANVAS_W // 2, 1000
    glow_draw.ellipse([cx - 480, cy - 650, cx + 480, cy + 650], fill=(255, 255, 255, 55))
    glow = glow.filter(ImageFilter.GaussianBlur(90))

    base = Image.alpha_composite(base, dot_overlay)
    base = Image.alpha_composite(base, glow)
    return base

def add_sticker(canvas, img_path, center_x, center_y, target_size, angle=0, border_w=4):
    if not os.path.exists(img_path):
        return
    stk = Image.open(img_path).convert("RGBA")
    w, h = stk.size
    scale = target_size / max(w, h)
    nw, nh = int(w * scale), int(h * scale)
    stk = stk.resize((nw, nh), Image.Resampling.LANCZOS)
    
    # White sticker border
    if border_w > 0:
        bw = nw + border_w * 4
        bh = nh + border_w * 4
        border_img = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
        alpha = stk.split()[3]
        for dx in range(-border_w, border_w + 1):
            for dy in range(-border_w, border_w + 1):
                if dx*dx + dy*dy <= border_w*border_w:
                    border_img.paste(Image.new("RGBA", (nw, nh), (255, 255, 255, 255)), (border_w * 2 + dx, border_w * 2 + dy), alpha)
        border_img.paste(stk, (border_w * 2, border_w * 2), stk)
        stk = border_img
        nw, nh = bw, bh

    if angle != 0:
        stk = stk.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)
        nw, nh = stk.size

    # Soft drop shadow
    pad = 32
    shadow = Image.new("RGBA", (nw + pad * 2, nh + pad * 2), (0, 0, 0, 0))
    s_alpha = stk.split()[3]
    s_black = Image.new("RGBA", (nw, nh), (30, 20, 15, 125))
    shadow.paste(s_black, (pad, pad + 10), s_alpha)
    shadow = shadow.filter(ImageFilter.GaussianBlur(14))

    px = center_x - nw // 2
    py = center_y - nh // 2
    canvas.paste(shadow, (px - pad, py - pad), shadow)
    canvas.paste(stk, (px, py), stk)

def round_corners(im, radius):
    mask = Image.new("L", im.size, 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle([(0, 0), im.size], radius=radius, fill=255)
    result = im.copy()
    result.putalpha(mask)
    return result

def make_device_mockup(screen_img_path, target_screen_w=836, target_screen_h=1486):
    screen = Image.open(screen_img_path).convert("RGBA")
    screen = screen.resize((target_screen_w, target_screen_h), Image.Resampling.LANCZOS)
    screen = round_corners(screen, 38)

    bezel = 14
    frame_w = target_screen_w + bezel * 2
    frame_h = target_screen_h + bezel * 2

    frame = Image.new("RGBA", (frame_w, frame_h), (0, 0, 0, 0))
    fdraw = ImageDraw.Draw(frame)
    fdraw.rounded_rectangle([(0, 0), (frame_w, frame_h)], radius=52, fill=(32, 24, 20, 255))
    fdraw.rounded_rectangle([(1, 1), (frame_w - 1, frame_h - 1)], radius=51, outline=(85, 65, 55, 190), width=2)
    fdraw.rounded_rectangle([(bezel, bezel), (bezel + target_screen_w, bezel + target_screen_h)], radius=38, fill=(0, 0, 0, 255))

    frame.paste(screen, (bezel, bezel), screen)

    pad = 70
    shadow = Image.new("RGBA", (frame_w + pad * 2, frame_h + pad * 2), (0, 0, 0, 0))
    sdraw = ImageDraw.Draw(shadow)
    sdraw.rounded_rectangle([(pad, pad + 24), (pad + frame_w, pad + frame_h + 24)], radius=56, fill=(30, 20, 15, 80))
    shadow = shadow.filter(ImageFilter.GaussianBlur(34))
    sdraw2 = ImageDraw.Draw(shadow)
    sdraw2.rounded_rectangle([(pad, pad + 12), (pad + frame_w, pad + frame_h + 12)], radius=52, fill=(20, 12, 8, 100))
    shadow = shadow.filter(ImageFilter.GaussianBlur(14))

    mockup = shadow
    mockup.paste(frame, (pad, pad), frame)
    return mockup, pad

def render_header(canvas, pill_text, pill_color, title_text, subtitle_text):
    draw = ImageDraw.Draw(canvas)
    
    # 1. Pill badge
    if pill_text:
        font_pill = get_font(25)
        bbox = font_pill.getbbox(pill_text)
        pw = bbox[2] - bbox[0] + 46
        ph = 48
        px = (CANVAS_W - pw) // 2
        py = 64
        draw.rounded_rectangle([(px, py), (px + pw, py + ph)], radius=24, fill=pill_color)
        draw.rounded_rectangle([(px + 1, py + 1), (px + pw - 1, py + ph - 1)], radius=23, outline=(255, 255, 255, 95), width=1)
        tx = px + (pw - (bbox[2] - bbox[0])) // 2
        ty = py + (ph - (bbox[3] - bbox[1])) // 2 - 2
        draw.text((tx, ty), pill_text, font=font_pill, fill=C_WHITE)

    # 2. Main Title
    title_size = 68 if len(title_text) <= 17 else 60
    font_title = get_font(title_size)
    t_bbox = font_title.getbbox(title_text)
    tw = t_bbox[2] - t_bbox[0]
    th = t_bbox[3] - t_bbox[1]
    tx = (CANVAS_W - tw) // 2
    ty = 130 if pill_text else 100

    draw.text((tx, ty + 3), title_text, font=font_title, fill=(255, 255, 255, 220))
    draw.text((tx, ty), title_text, font=font_title, fill=C_ESPRESSO)

    # 3. Subtitle
    font_sub = get_font(31)
    s_bbox = font_sub.getbbox(subtitle_text)
    sw = s_bbox[2] - s_bbox[0]
    sx = (CANVAS_W - sw) // 2
    sy = ty + th + 18
    draw.text((sx, sy), subtitle_text, font=font_sub, fill=C_MOCHA)

def build_aso_slide(slide_cfg, out_path):
    print(f"Building {out_path}...")
    canvas = create_gradient_bg(slide_cfg["bg_top"], slide_cfg["bg_bottom"])
    render_header(canvas, slide_cfg["pill"], slide_cfg["pill_color"], slide_cfg["title"], slide_cfg["subtitle"])

    mockup, pad = make_device_mockup(slide_cfg["raw_img"], target_screen_w=836, target_screen_h=1486)
    mw, mh = mockup.size
    dev_x = (CANVAS_W - mw) // 2
    dev_y = 275
    canvas.paste(mockup, (dev_x, dev_y), mockup)

    for st in slide_cfg.get("stickers", []):
        add_sticker(
            canvas,
            img_path=st["path"],
            center_x=st["x"],
            center_y=st["y"],
            target_size=st["size"],
            angle=st.get("angle", 0),
            border_w=st.get("border", 4)
        )

    canvas.convert("RGB").save(out_path, quality=95)
    print(f"Saved {out_path}")

SLIDES_CONFIG = {
    "ru": [
        {
            "id": "01_match_tiles",
            "bg_top": (252, 248, 242),
            "bg_bottom": (244, 230, 214),
            "pill": "УЮТНЫЙ МАДЖОНГ",
            "pill_color": C_CARAMEL,
            "title": "СОБИРАЙ ТРОЙКИ!",
            "subtitle": "Вкусный маджонг и любимые блюда",
            "raw_img": "aso_raw/01_match_tiles.png",
            "stickers": [
                {"path": "main/assets/images/cust_bear.png", "x": 125, "y": 360, "size": 140, "angle": -8, "border": 5},
                {"path": "main/assets/images/food_croissant.png", "x": 955, "y": 380, "size": 130, "angle": 14, "border": 4},
                {"path": "main/assets/images/food_burger.png", "x": 105, "y": 1560, "size": 155, "angle": -12, "border": 5},
                {"path": "main/assets/images/star.png", "x": 965, "y": 1540, "size": 120, "angle": 15, "border": 4},
                {"path": "main/assets/images/coin.png", "x": 960, "y": 1660, "size": 85, "angle": -10, "border": 3},
            ]
        },
        {
            "id": "02_serve_guests",
            "bg_top": (246, 252, 249),
            "bg_bottom": (226, 242, 237),
            "pill": "ГОСТИ И ЗАКАЗЫ",
            "pill_color": C_TEAL,
            "title": "ОБСЛУЖИВАЙ ГОСТЕЙ!",
            "subtitle": "Выполняй заказы и получай чаевые",
            "raw_img": "aso_raw/02_serve_guests.png",
            "stickers": [
                {"path": "main/assets/images/cust_cat.png", "x": 125, "y": 360, "size": 140, "angle": -10, "border": 5},
                {"path": "main/assets/images/cust_fox.png", "x": 955, "y": 370, "size": 140, "angle": 10, "border": 5},
                {"path": "main/assets/images/food_coffee.png", "x": 105, "y": 1550, "size": 145, "angle": -8, "border": 4},
                {"path": "main/assets/images/food_pizza.png", "x": 965, "y": 1540, "size": 140, "angle": 12, "border": 4},
                {"path": "main/assets/images/coin.png", "x": 960, "y": 1660, "size": 85, "angle": -15, "border": 3},
            ]
        },
        {
            "id": "03_combos_boosters",
            "bg_top": (254, 248, 243),
            "bg_bottom": (248, 226, 212),
            "pill": "ЯРКИЕ ЭМОЦИИ",
            "pill_color": C_ORANGE,
            "title": "ДЕЛАЙ КОМБО!",
            "subtitle": "Используй бустеры и золотые блюда",
            "raw_img": "aso_raw/03_combos_boosters.png",
            "stickers": [
                {"path": "main/assets/images/cust_bunny.png", "x": 125, "y": 360, "size": 140, "angle": -10, "border": 5},
                {"path": "main/assets/images/cloche.png", "x": 955, "y": 375, "size": 140, "angle": 12, "border": 4},
                {"path": "main/assets/images/food_fries.png", "x": 105, "y": 1550, "size": 145, "angle": -10, "border": 4},
                {"path": "main/assets/images/food_donut.png", "x": 965, "y": 1540, "size": 140, "angle": 14, "border": 4},
                {"path": "main/assets/images/star.png", "x": 965, "y": 1665, "size": 90, "angle": -8, "border": 3},
            ]
        },
        {
            "id": "04_decorate_cafe",
            "bg_top": (252, 248, 244),
            "bg_bottom": (241, 228, 212),
            "pill": "ДЕКОР И РЕМОНТ",
            "pill_color": C_PLUM,
            "title": "УКРАШАЙ КАФЕ!",
            "subtitle": "Создай уютное заведение своей мечты",
            "raw_img": "aso_raw/04_decorate_cafe.png",
            "stickers": [
                {"path": "main/assets/images/plant_small.png", "x": 120, "y": 365, "size": 140, "angle": -8, "border": 4},
                {"path": "main/assets/images/cake_display.png", "x": 955, "y": 375, "size": 140, "angle": 8, "border": 4},
                {"path": "main/assets/images/coffee_machine.png", "x": 110, "y": 1550, "size": 145, "angle": -8, "border": 4},
                {"path": "main/assets/images/coin.png", "x": 965, "y": 1545, "size": 105, "angle": 12, "border": 3},
                {"path": "main/assets/images/food_cake.png", "x": 960, "y": 1660, "size": 100, "angle": -10, "border": 3},
            ]
        },
        {
            "id": "05_victory_rewards",
            "bg_top": (255, 251, 242),
            "bg_bottom": (251, 237, 202),
            "pill": "ПОБЕДЫ И НАГРАДЫ",
            "pill_color": C_GOLD,
            "title": "СОБИРАЙ НАГРАДЫ!",
            "subtitle": "3 звезды, сундуки и щедрые бонусы",
            "raw_img": "aso_raw/05_victory_stars.png",
            "stickers": [
                {"path": "main/assets/images/crown.png", "x": 120, "y": 360, "size": 140, "angle": -12, "border": 4},
                {"path": "main/assets/images/star.png", "x": 960, "y": 365, "size": 140, "angle": 15, "border": 4},
                {"path": "main/assets/images/chest.png", "x": 115, "y": 1550, "size": 150, "angle": -8, "border": 5},
                {"path": "main/assets/images/food_icecream.png", "x": 965, "y": 1540, "size": 135, "angle": 14, "border": 4},
                {"path": "main/assets/images/coin.png", "x": 960, "y": 1660, "size": 90, "angle": -12, "border": 3},
            ]
        },
        {
            "id": "06_guest_album",
            "bg_top": (253, 247, 245),
            "bg_bottom": (245, 228, 224),
            "pill": "КОЛЛЕКЦИЯ ДРУЗЕЙ",
            "pill_color": C_CORAL,
            "title": "АЛЬБОМ ГОСТЕЙ!",
            "subtitle": "Открой всех милых зверят и десерты",
            "raw_img": "aso_raw/06_guest_album.png",
            "stickers": [
                {"path": "main/assets/images/cust_panda.png", "x": 125, "y": 360, "size": 140, "angle": -10, "border": 5},
                {"path": "main/assets/images/cust_frog.png", "x": 955, "y": 365, "size": 140, "angle": 10, "border": 5},
                {"path": "main/assets/images/cust_pig.png", "x": 110, "y": 1550, "size": 145, "angle": -10, "border": 5},
                {"path": "main/assets/images/food_cupcake.png", "x": 965, "y": 1540, "size": 140, "angle": 12, "border": 4},
                {"path": "main/assets/images/star.png", "x": 965, "y": 1660, "size": 90, "angle": -8, "border": 3},
            ]
        }
    ],
    "en": [
        {
            "id": "01_match_tiles",
            "bg_top": (252, 248, 242),
            "bg_bottom": (244, 230, 214),
            "pill": "COZY TILE MATCHING",
            "pill_color": C_CARAMEL,
            "title": "MATCH 3 TILES!",
            "subtitle": "Relaxing puzzle with delicious treats",
            "raw_img": "aso_raw_en/01_match_tiles.png",
            "stickers": [
                {"path": "main/assets/images/cust_bear.png", "x": 125, "y": 360, "size": 140, "angle": -8, "border": 5},
                {"path": "main/assets/images/food_croissant.png", "x": 955, "y": 380, "size": 130, "angle": 14, "border": 4},
                {"path": "main/assets/images/food_burger.png", "x": 105, "y": 1560, "size": 155, "angle": -12, "border": 5},
                {"path": "main/assets/images/star.png", "x": 965, "y": 1540, "size": 120, "angle": 15, "border": 4},
                {"path": "main/assets/images/coin.png", "x": 960, "y": 1660, "size": 85, "angle": -10, "border": 3},
            ]
        },
        {
            "id": "02_serve_guests",
            "bg_top": (246, 252, 249),
            "bg_bottom": (226, 242, 237),
            "pill": "GUESTS & ORDERS",
            "pill_color": C_TEAL,
            "title": "SERVE CAFE GUESTS!",
            "subtitle": "Complete orders and collect generous tips",
            "raw_img": "aso_raw_en/02_serve_guests.png",
            "stickers": [
                {"path": "main/assets/images/cust_cat.png", "x": 125, "y": 360, "size": 140, "angle": -10, "border": 5},
                {"path": "main/assets/images/cust_fox.png", "x": 955, "y": 370, "size": 140, "angle": 10, "border": 5},
                {"path": "main/assets/images/food_coffee.png", "x": 105, "y": 1550, "size": 145, "angle": -8, "border": 4},
                {"path": "main/assets/images/food_pizza.png", "x": 965, "y": 1540, "size": 140, "angle": 12, "border": 4},
                {"path": "main/assets/images/coin.png", "x": 960, "y": 1660, "size": 85, "angle": -15, "border": 3},
            ]
        },
        {
            "id": "03_combos_boosters",
            "bg_top": (254, 248, 243),
            "bg_bottom": (248, 226, 212),
            "pill": "JUICY COMBOS",
            "pill_color": C_ORANGE,
            "title": "CREATE BIG COMBOS!",
            "subtitle": "Use powerful boosters & golden tiles",
            "raw_img": "aso_raw_en/03_combos_boosters.png",
            "stickers": [
                {"path": "main/assets/images/cust_bunny.png", "x": 125, "y": 360, "size": 140, "angle": -10, "border": 5},
                {"path": "main/assets/images/cloche.png", "x": 955, "y": 375, "size": 140, "angle": 12, "border": 4},
                {"path": "main/assets/images/food_fries.png", "x": 105, "y": 1550, "size": 145, "angle": -10, "border": 4},
                {"path": "main/assets/images/food_donut.png", "x": 965, "y": 1540, "size": 140, "angle": 14, "border": 4},
                {"path": "main/assets/images/star.png", "x": 965, "y": 1665, "size": 90, "angle": -8, "border": 3},
            ]
        },
        {
            "id": "04_decorate_cafe",
            "bg_top": (252, 248, 244),
            "bg_bottom": (241, 228, 212),
            "pill": "INTERIOR DESIGN",
            "pill_color": C_PLUM,
            "title": "DECORATE YOUR CAFE!",
            "subtitle": "Design the cozy coffee shop of your dreams",
            "raw_img": "aso_raw_en/04_decorate_cafe.png",
            "stickers": [
                {"path": "main/assets/images/plant_small.png", "x": 120, "y": 365, "size": 140, "angle": -8, "border": 4},
                {"path": "main/assets/images/cake_display.png", "x": 955, "y": 375, "size": 140, "angle": 8, "border": 4},
                {"path": "main/assets/images/coffee_machine.png", "x": 110, "y": 1550, "size": 145, "angle": -8, "border": 4},
                {"path": "main/assets/images/coin.png", "x": 965, "y": 1545, "size": 105, "angle": 12, "border": 3},
                {"path": "main/assets/images/food_cake.png", "x": 960, "y": 1660, "size": 100, "angle": -10, "border": 3},
            ]
        },
        {
            "id": "05_victory_rewards",
            "bg_top": (255, 251, 242),
            "bg_bottom": (251, 237, 202),
            "pill": "WIN & COLLECT",
            "pill_color": C_GOLD,
            "title": "EARN 3 STARS!",
            "subtitle": "Unlock chests, coins and big rewards",
            "raw_img": "aso_raw_en/05_victory_stars.png",
            "stickers": [
                {"path": "main/assets/images/crown.png", "x": 120, "y": 360, "size": 140, "angle": -12, "border": 4},
                {"path": "main/assets/images/star.png", "x": 960, "y": 365, "size": 140, "angle": 15, "border": 4},
                {"path": "main/assets/images/chest.png", "x": 115, "y": 1550, "size": 150, "angle": -8, "border": 5},
                {"path": "main/assets/images/food_icecream.png", "x": 965, "y": 1540, "size": 135, "angle": 14, "border": 4},
                {"path": "main/assets/images/coin.png", "x": 960, "y": 1660, "size": 90, "angle": -12, "border": 3},
            ]
        },
        {
            "id": "06_guest_album",
            "bg_top": (253, 247, 245),
            "bg_bottom": (245, 228, 224),
            "pill": "FRIEND COLLECTION",
            "pill_color": C_CORAL,
            "title": "GUEST ALBUM!",
            "subtitle": "Meet all cute animal visitors & desserts",
            "raw_img": "aso_raw_en/06_guest_album.png",
            "stickers": [
                {"path": "main/assets/images/cust_panda.png", "x": 125, "y": 360, "size": 140, "angle": -10, "border": 5},
                {"path": "main/assets/images/cust_frog.png", "x": 955, "y": 365, "size": 140, "angle": 10, "border": 5},
                {"path": "main/assets/images/cust_pig.png", "x": 110, "y": 1550, "size": 145, "angle": -10, "border": 5},
                {"path": "main/assets/images/food_cupcake.png", "x": 965, "y": 1540, "size": 140, "angle": 12, "border": 4},
                {"path": "main/assets/images/star.png", "x": 965, "y": 1660, "size": 90, "angle": -8, "border": 3},
            ]
        }
    ]
}

def generate(lang="en"):
    slides = SLIDES_CONFIG.get(lang, SLIDES_CONFIG["en"])
    out_dir = f"aso_final_{lang}"
    os.makedirs(out_dir, exist_ok=True)
    for cfg in slides:
        out_file = os.path.join(out_dir, f"{cfg['id']}.png")
        build_aso_slide(cfg, out_file)
    print(f"All {lang.upper()} ASO slides generated in {out_dir}/ successfully!")

if __name__ == "__main__":
    target_lang = sys.argv[1] if len(sys.argv) > 1 else "en"
    generate(target_lang)
