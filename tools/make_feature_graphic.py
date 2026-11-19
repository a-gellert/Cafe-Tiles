import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

CANVAS_W, CANVAS_H = 1024, 500
FONT_PATH = "main/assets/fonts/Nunito-Black.ttf"

def get_font(size):
    return ImageFont.truetype(FONT_PATH, size)

def add_sticker(canvas, img_path, center_x, center_y, target_size, angle=0, border_w=4):
    if not os.path.exists(img_path):
        return
    stk = Image.open(img_path).convert("RGBA")
    w, h = stk.size
    scale = target_size / max(w, h)
    nw, nh = int(w * scale), int(h * scale)
    stk = stk.resize((nw, nh), Image.Resampling.LANCZOS)
    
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

    pad = 28
    shadow = Image.new("RGBA", (nw + pad * 2, nh + pad * 2), (0, 0, 0, 0))
    s_alpha = stk.split()[3]
    s_black = Image.new("RGBA", (nw, nh), (20, 10, 5, 140))
    shadow.paste(s_black, (pad, pad + 8), s_alpha)
    shadow = shadow.filter(ImageFilter.GaussianBlur(12))

    px = center_x - nw // 2
    py = center_y - nh // 2
    canvas.paste(shadow, (px - pad, py - pad), shadow)
    canvas.paste(stk, (px, py), stk)

def draw_3d_text(draw, text, x, y, font, fill_color, outline_color=(255, 255, 255), outline_w=4, shadow_color=(25, 12, 8, 200), shadow_offset=6):
    # Shadow
    for so in range(1, shadow_offset + 1):
        draw.text((x, y + so), text, font=font, fill=shadow_color)
    
    # Outline
    if outline_w > 0:
        for dx in range(-outline_w, outline_w + 1):
            for dy in range(-outline_w, outline_w + 1):
                if dx*dx + dy*dy <= outline_w * outline_w:
                    draw.text((x + dx, y + dy), text, font=font, fill=outline_color)
    
    # Main text fill
    draw.text((x, y), text, font=font, fill=fill_color)

def build_feature_graphic(lang="en", out_path="feature_graphic.png"):
    print(f"Building {out_path} for lang '{lang}'...")
    
    # 1. Base canvas & right side hero tile illustration
    banner = Image.new("RGB", (CANVAS_W, CANVAS_H), (45, 25, 20))
    icon = Image.open("icon_800x800.png").convert("RGB")
    icon_h = 560
    icon_w = int(icon.width * (icon_h / icon.height))
    icon_scaled = icon.resize((icon_w, icon_h), Image.Resampling.LANCZOS)

    ix = CANVAS_W - icon_w + 40
    iy = (CANVAS_H - icon_h) // 2
    banner.paste(icon_scaled, (ix, iy))

    # Gradient blend mask
    mask = Image.new("L", (CANVAS_W, CANVAS_H), 0)
    mdraw = ImageDraw.Draw(mask)
    fade_start = ix - 20
    fade_end = ix + 160
    for x in range(CANVAS_W):
        if x <= fade_start:
            v = 0
        elif x >= fade_end:
            v = 255
        else:
            t = (x - fade_start) / (fade_end - fade_start)
            v = int(255 * (t * t * (3 - 2 * t)))
        mdraw.line([(x, 0), (x, CANVAS_H)], fill=v)

    # Rich warm coffee shop atmosphere for the left side
    bg_left = Image.new("RGBA", (CANVAS_W, CANVAS_H))
    bdraw = ImageDraw.Draw(bg_left)
    for y in range(CANVAS_H):
        t = y / CANVAS_H
        r = int(58 + 26 * t)
        g = int(32 + 12 * t)
        b = int(22 + 8 * t)
        bdraw.line([(0, y), (CANVAS_W, y)], fill=(r, g, b, 255))
    
    # Warm cafe bokeh lights on left
    bokeh = Image.new("RGBA", (CANVAS_W, CANVAS_H), (0, 0, 0, 0))
    bkdraw = ImageDraw.Draw(bokeh)
    bkdraw.ellipse([80, 40, 240, 200], fill=(255, 220, 150, 28))
    bkdraw.ellipse([340, 260, 520, 440], fill=(255, 180, 100, 24))
    bkdraw.ellipse([20, 280, 180, 440], fill=(255, 200, 120, 22))
    bokeh = bokeh.filter(ImageFilter.GaussianBlur(40))
    bg_left = Image.alpha_composite(bg_left, bokeh)

    # Composite base background
    canvas = Image.composite(banner, bg_left.convert("RGB"), mask).convert("RGBA")

    # 2. Add welcoming cute characters in the composition
    # Bear mascot on bottom left
    add_sticker(canvas, "main/assets/images/cust_bear.png", center_x=105, center_y=385, target_size=155, angle=-6, border_w=5)
    # Cute cat peaking next to bear
    add_sticker(canvas, "main/assets/images/cust_cat.png", center_x=225, center_y=415, target_size=125, angle=8, border_w=4)
    # Happy bunny on top right near the strawberry cake
    add_sticker(canvas, "main/assets/images/cust_bunny.png", center_x=945, center_y=95, target_size=120, angle=14, border_w=4)
    # Sparkling crown / star on top of coffee
    add_sticker(canvas, "main/assets/images/star.png", center_x=960, center_y=420, target_size=90, angle=18, border_w=3)
    add_sticker(canvas, "main/assets/images/coin.png", center_x=545, center_y=435, target_size=75, angle=-12, border_w=3)

    draw = ImageDraw.Draw(canvas)

    # 3. Content configuration per language
    if lang == "ru":
        pill_text = "УЮТНЫЙ МАДЖОНГ 3 В РЯД"
        logo_text = "Cafe Tiles"
        tagline_1 = "Собирай тройки • Обслуживай гостей • Украшай!"
        tagline_2 = "Расслабляющая игра-головоломка без интернета"
    else:
        pill_text = "COZY TRIPLE MATCH"
        logo_text = "Cafe Tiles"
        tagline_1 = "Match 3 • Serve Guests • Decorate!"
        tagline_2 = "Relaxing offline tile matching puzzle"

    # 4. Pill badge (Top-Left area) with mini star icons
    font_pill = get_font(21)
    p_bbox = font_pill.getbbox(pill_text)
    text_w = p_bbox[2] - p_bbox[0]
    star_size = 18
    star_gap = 8
    pw = text_w + (star_size + star_gap) * 2 + 32
    ph = 38
    px = 65
    py = 60
    draw.rounded_rectangle([(px, py), (px + pw, py + ph)], radius=19, fill=(230, 95, 50, 255))
    draw.rounded_rectangle([(px + 1, py + 1), (px + pw - 1, py + ph - 1)], radius=18, outline=(255, 255, 255, 120), width=1)
    
    # Left star, text, right star
    tx = px + star_size + star_gap + 16
    ty = py + (ph - (p_bbox[3] - p_bbox[1])) // 2 - 2
    draw.text((tx, ty), pill_text, font=font_pill, fill=(255, 255, 255))

    # Add small star sprites
    if os.path.exists("main/assets/images/star.png"):
        mstar = Image.open("main/assets/images/star.png").convert("RGBA").resize((star_size, star_size), Image.Resampling.LANCZOS)
        canvas.paste(mstar, (px + 12, py + (ph - star_size) // 2), mstar)
        canvas.paste(mstar, (px + pw - 12 - star_size, py + (ph - star_size) // 2), mstar)

    # 5. Large Brand Logo "Cafe Tiles"
    font_logo = get_font(84)
    logo_x = 65
    logo_y = 110
    draw_3d_text(
        draw,
        text=logo_text,
        x=logo_x,
        y=logo_y,
        font=font_logo,
        fill_color=(255, 185, 45),     # warm golden honey
        outline_color=(255, 255, 255), # thick crisp white border
        outline_w=6,
        shadow_color=(20, 10, 6, 220),
        shadow_offset=8
    )

    # 6. Tagline 1 (Feature bullets with warm amber)
    font_tag1 = get_font(25)
    draw_3d_text(
        draw,
        text=tagline_1,
        x=65,
        y=222,
        font=font_tag1,
        fill_color=(255, 238, 204),
        outline_color=(35, 18, 12),
        outline_w=2,
        shadow_color=(15, 8, 5, 180),
        shadow_offset=3
    )

    # 7. Tagline 2 (Cozy sub-callout with soft teal or cream)
    font_tag2 = get_font(21)
    # Subtle backing pill for tagline 2
    t2_bbox = font_tag2.getbbox(tagline_2)
    t2_w = t2_bbox[2] - t2_bbox[0] + 28
    t2_h = 34
    draw.rounded_rectangle([(65, 268), (65 + t2_w, 268 + t2_h)], radius=12, fill=(35, 130, 120, 210))
    draw.rounded_rectangle([(66, 269), (65 + t2_w - 1, 268 + t2_h - 1)], radius=11, outline=(255, 255, 255, 80), width=1)
    draw.text((79, 272), tagline_2, font=font_tag2, fill=(255, 255, 255))

    # Save 24-bit PNG without alpha (Google Play requirement: JPEG or 24-bit PNG, 1024 x 500)
    canvas.convert("RGB").save(out_path, quality=96)
    print(f"Successfully generated {out_path} ({canvas.size})")

if __name__ == "__main__":
    os.makedirs("aso_final", exist_ok=True)
    os.makedirs("aso_final_en", exist_ok=True)
    build_feature_graphic(lang="en", out_path="aso_final_en/feature_graphic_1024x500.png")
    build_feature_graphic(lang="ru", out_path="aso_final/feature_graphic_1024x500.png")
    print("Done!")
