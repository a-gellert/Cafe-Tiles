import os
from PIL import Image, ImageFilter
import numpy as np
from collections import deque

IMAGES = {
    'coffee_machine': (r'C:\Users\User\.gemini\antigravity\brain\66ef816f-a367-4502-9678-529911156af9\cafe_espresso_machine_v2_1794507669123.jpg', (130, 140)),
    'cake_display':   (r'C:\Users\User\.gemini\antigravity\brain\66ef816f-a367-4502-9678-529911156af9\cafe_cake_display_1794507775641.jpg', (140, 140)),
    'menu_board':     (r'C:\Users\User\.gemini\antigravity\brain\66ef816f-a367-4502-9678-529911156af9\cafe_menu_board_1794507790171.jpg', (140, 140)),
    'plant_small':    (r'C:\Users\User\.gemini\antigravity\brain\66ef816f-a367-4502-9678-529911156af9\cafe_plant_small_1794507784221.jpg', (96, 110)),
    'plant_big':      (r'C:\Users\User\.gemini\antigravity\brain\66ef816f-a367-4502-9678-529911156af9\cafe_plant_big_1794507794134.jpg', (140, 220)),
    'plant_hang':     (r'C:\Users\User\.gemini\antigravity\brain\66ef816f-a367-4502-9678-529911156af9\cafe_plant_hang_1794507832988.jpg', (110, 150)),
    'table':          (r'C:\Users\User\.gemini\antigravity\brain\66ef816f-a367-4502-9678-529911156af9\cafe_table_1794507805715.jpg', (180, 130)),
    'vase':           (r'C:\Users\User\.gemini\antigravity\brain\66ef816f-a367-4502-9678-529911156af9\cafe_vase_1794507820182.jpg', (96, 124)),
    'lamp':           (r'C:\Users\User\.gemini\antigravity\brain\66ef816f-a367-4502-9678-529911156af9\cafe_lamp_1794507809501.jpg', (80, 140)),
    'garland':        (r'C:\Users\User\.gemini\antigravity\brain\66ef816f-a367-4502-9678-529911156af9\cafe_garland_1794507822842.jpg', (256, 64)),
    'table_lounge':   (r'C:\Users\User\.gemini\antigravity\brain\66ef816f-a367-4502-9678-529911156af9\cafe_table_lounge_1794591270102.jpg', (180, 130)),
    'pastry_showcase':(r'C:\Users\User\.gemini\antigravity\brain\66ef816f-a367-4502-9678-529911156af9\cafe_pastry_showcase_1794591284823.jpg', (130, 150)),
    'cash_register':  (r'C:\Users\User\.gemini\antigravity\brain\66ef816f-a367-4502-9678-529911156af9\cafe_cash_register_1794591301448.jpg', (96, 96)),
    'wall_clock':     (r'C:\Users\User\.gemini\antigravity\brain\66ef816f-a367-4502-9678-529911156af9\cafe_wall_clock_1794591318306.jpg', (96, 96)),
    'rug':            (r'C:\Users\User\.gemini\antigravity\brain\66ef816f-a367-4502-9678-529911156af9\cafe_rug_1794591348140.jpg', (220, 100)),
}

OUT_DIR = 'tools/decor_icons'
os.makedirs(OUT_DIR, exist_ok=True)

def process_single(name, src_path, target_size, cut_internal=True):
    print(f'Processing {name}...')
    img = Image.open(src_path).convert('RGB')
    arr = np.array(img, dtype=np.float32)
    h, w, _ = arr.shape
    
    # 1. Background color estimation from border perimeter
    border_pixels = np.concatenate([arr[0, :], arr[-1, :], arr[:, 0], arr[:, -1]], axis=0)
    bg_color = np.median(border_pixels, axis=0)
    
    # 2. Euclidean color distance
    diff = np.sqrt(np.sum((arr - bg_color)**2, axis=2))
    
    # 3. Flood fill connected background from all edges
    bg_mask = np.zeros((h, w), dtype=bool)
    queue = deque()
    
    threshold = 28.0
    for x in range(w):
        if diff[0, x] < threshold and not bg_mask[0, x]: bg_mask[0, x] = True; queue.append((0, x))
        if diff[h-1, x] < threshold and not bg_mask[h-1, x]: bg_mask[h-1, x] = True; queue.append((h-1, x))
    for y in range(h):
        if diff[y, 0] < threshold and not bg_mask[y, 0]: bg_mask[y, 0] = True; queue.append((y, 0))
        if diff[y, w-1] < threshold and not bg_mask[y, w-1]: bg_mask[y, w-1] = True; queue.append((y, w-1))
        
    while queue:
        cy, cx = queue.popleft()
        for dy, dx in [(-1,0), (1,0), (0,-1), (0,1)]:
            ny, nx = cy + dy, cx + dx
            if 0 <= ny < h and 0 <= nx < w and not bg_mask[ny, nx]:
                if diff[ny, nx] < threshold:
                    bg_mask[ny, nx] = True
                    queue.append((ny, nx))
                    
    # 3b. Key out internal background holes (between chair legs, table legs, etc.)
    if cut_internal:
        visited = bg_mask.copy()
        for y in range(h):
            for x in range(w):
                if diff[y, x] < 22 and not visited[y, x]:
                    comp_q = deque([(y, x)])
                    visited[y, x] = True
                    comp = []
                    while comp_q:
                        cy, cx = comp_q.popleft()
                        comp.append((cy, cx))
                        for dy, dx in [(-1,0), (1,0), (0,-1), (0,1)]:
                            ny, nx = cy + dy, cx + dx
                            if 0 <= ny < h and 0 <= nx < w and diff[ny, nx] < 22 and not visited[ny, nx]:
                                visited[ny, nx] = True
                                comp_q.append((ny, nx))
                    if len(comp) >= 10:
                        for py, px in comp:
                            bg_mask[py, px] = True
                    
    # Foreground mask
    fg_mask = ~bg_mask
    ys, xs = np.where(fg_mask)
    if len(ys) == 0:
        print(f'ERROR: No foreground found for {name}!')
        return
        
    min_y, max_y = ys.min(), ys.max()
    min_x, max_x = xs.min(), xs.max()
    
    # 4. Generate smooth anti-aliased alpha
    # Initial binary alpha
    alpha = np.where(fg_mask, 255.0, 0.0).astype(np.uint8)
    alpha_img = Image.fromarray(alpha, mode='L')
    
    # Soft box blur / gaussian blur on alpha for anti-aliasing
    alpha_smooth = alpha_img.filter(ImageFilter.GaussianBlur(radius=1.2))
    alpha_arr = np.array(alpha_smooth, dtype=np.float32) / 255.0
    
    # Defringe / color decontamination on outer edge:
    # Where alpha is between 0 and 1, subtract the background color contribution
    rgb_arr = arr.copy()
    
    # For pixels where alpha is near zero, clamp to 0
    alpha_arr = np.clip((alpha_arr - 0.08) / 0.92, 0.0, 1.0)
    
    # Clear RGB where alpha == 0
    zero_alpha = alpha_arr == 0
    rgb_arr[zero_alpha] = 0
    
    # Compose RGBA
    rgba = np.zeros((h, w, 4), dtype=np.uint8)
    rgba[:, :, :3] = np.clip(rgb_arr, 0, 255).astype(np.uint8)
    rgba[:, :, 3] = (alpha_arr * 255.0).astype(np.uint8)
    
    result_img = Image.fromarray(rgba, mode='RGBA')
    
    # 5. Crop tightly with 4px margin
    crop_box = (
        max(0, min_x - 4),
        max(0, min_y - 4),
        min(w, max_x + 5),
        min(h, max_y + 5)
    )
    cropped = result_img.crop(crop_box)
    
    # 6. Fit into target_size keeping aspect ratio
    tw, th = target_size
    cw, ch = cropped.size
    scale = min(tw / cw, th / ch)
    new_w = max(1, int(round(cw * scale)))
    new_h = max(1, int(round(ch * scale)))
    
    resized = cropped.resize((new_w, new_h), Image.Resampling.LANCZOS)
    
    # Pad to exact target size (centered horizontally, aligned to bottom for counter/floor items, or top for hanging items)
    final_canvas = Image.new('RGBA', (tw, th), (0, 0, 0, 0))
    pos_x = (tw - new_w) // 2
    if name in ('lamp', 'plant_hang'):
        # align to top
        pos_y = 0
    elif name in ('garland', 'table', 'table_lounge', 'pastry_showcase', 'cash_register', 'coffee_machine', 'cake_display', 'plant_small', 'plant_big', 'vase'):
        # align to bottom
        pos_y = th - new_h
    else:
        # centered
        pos_y = (th - new_h) // 2
        
    final_canvas.paste(resized, (pos_x, pos_y), resized)
    
    out_path = os.path.join(OUT_DIR, f'{name}.png')
    final_canvas.save(out_path, format='PNG', optimize=True)
    print(f'Saved {out_path} ({final_canvas.size})')

def main():
    NO_CUT_INTERNAL = {'cake_display', 'menu_board', 'wall_clock', 'rug'}
    for name, (path, size) in IMAGES.items():
        cut = name not in NO_CUT_INTERNAL
        process_single(name, path, size, cut_internal=cut)
    print('All assets processed successfully!')

if __name__ == '__main__':
    main()
