import os
import subprocess
import shutil

os.makedirs('aso_raw_en', exist_ok=True)
os.makedirs('out_en_tmp', exist_ok=True)

runs = [
    {
        'name': '01_and_02_and_03',
        'cmd': 'node tools/web_smoke.js "wasm-web/Cafe Tiles" out_en_l5 --size=720x1280 --dpr=1.5 --lang=en --level=5 --autoplay=1 --shots=5,8,12 --secs=14',
        'maps': [
            ('out_en_l5/web_5s.png', 'aso_raw_en/01_match_tiles.png'),
            ('out_en_l5/web_8s.png', 'aso_raw_en/02_serve_guests.png'),
            ('out_en_l5/web_12s.png', 'aso_raw_en/03_combos_boosters.png'),
        ]
    },
    {
        'name': '04_decor',
        'cmd': 'node tools/web_smoke.js "wasm-web/Cafe Tiles" out_en_decor --size=720x1280 --dpr=1.5 --lang=en --popup=decor --autoplay=0 --shots=3 --secs=4',
        'maps': [
            ('out_en_decor/web_3s.png', 'aso_raw_en/04_decorate_cafe.png'),
        ]
    },
    {
        'name': '05_win',
        'cmd': 'node tools/web_smoke.js "wasm-web/Cafe Tiles" out_en_win --size=720x1280 --dpr=1.5 --lang=en --popup=win --autoplay=0 --shots=4 --secs=5',
        'maps': [
            ('out_en_win/web_4s.png', 'aso_raw_en/05_victory_stars.png'),
        ]
    },
    {
        'name': '06_album',
        'cmd': 'node tools/web_smoke.js "wasm-web/Cafe Tiles" out_en_album --size=720x1280 --dpr=1.5 --lang=en --popup=album --autoplay=0 --shots=3 --secs=4',
        'maps': [
            ('out_en_album/web_3s.png', 'aso_raw_en/06_guest_album.png'),
        ]
    }
]

for r in runs:
    print(f"Running {r['name']}...")
    res = subprocess.run(r['cmd'], shell=True)
    if res.returncode != 0:
        print(f"Error in {r['name']}")
    for src, dst in r['maps']:
        if os.path.exists(src):
            shutil.copyfile(src, dst)
            print(f"Saved {dst}")
        else:
            print(f"Missing {src}")

print("All English captures done!")
