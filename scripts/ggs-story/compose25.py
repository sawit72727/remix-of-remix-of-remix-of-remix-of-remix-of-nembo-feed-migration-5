"""Build GGS Story 25 overlay: Story 24's braid frame with a transparent window,
the botanical "Nail Art" plaque and a "Model" pill naming the nail design.
The reel video plays behind the window (see build25.sh)."""
from pathlib import Path
import json
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import binary_fill_holes, gaussian_filter, label
from normalize_titles import prepare_title

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
W, H = 2160, 3840
MODEL_NAME = "Chrome Ombre & Gold Tips"
MAGENTA, DEEP, GOLD, GOLD_DARK, CREAM = (214, 40, 112), (150, 18, 72), (232, 190, 98), (176, 128, 46), (255, 246, 236)


def _nail(d, cx, cy, s, tip):
    """Small almond nail icon: blush base with a coloured tip."""
    d.rounded_rectangle((cx - s * .42, cy - s, cx + s * .42, cy + s), radius=int(s * .42), fill=CREAM, outline=GOLD, width=max(3, int(s * .1)))
    d.pieslice((cx - s * .42, cy - s, cx + s * .42, cy - s * .2), 180, 360, fill=tip)


def draw_model_ribbon(img, plaque_top):
    d = ImageDraw.Draw(img)
    name_font = ImageFont.truetype(str(HERE / "promo-inputs/title.ttf"), 96)
    tab_font = ImageFont.truetype(str(HERE / "promo-inputs/bold.ttf"), 46)
    tw = d.textlength(MODEL_NAME, font=name_font)
    bw, bh = int(tw + 300), 170
    bx0 = (W - bw) // 2; by0 = plaque_top - bh - 70  # inside the central 3:4 feed crop
    cy = by0 + bh / 2
    # swallowtail ends tucked behind
    for side in (-1, 1):
        ex = bx0 if side < 0 else bx0 + bw
        tail = [(ex - side * 30, by0 + 40), (ex + side * 150, by0 + 40), (ex + side * 95, cy + 40), (ex + side * 150, by0 + bh + 40), (ex - side * 30, by0 + bh + 40)]
        d.polygon(tail, fill=DEEP)
        d.polygon([(ex - side * 30, by0 + bh), (ex, by0 + bh + 40), (ex - side * 30, by0 + bh + 40)], fill=(100, 10, 48))
    # main banner: shadow, gold trim, magenta body with lighter top band
    d.rounded_rectangle((bx0, by0 + 14, bx0 + bw, by0 + bh + 14), radius=36, fill=(120, 12, 58))
    d.rounded_rectangle((bx0, by0, bx0 + bw, by0 + bh), radius=36, fill=GOLD)
    d.rounded_rectangle((bx0 + 9, by0 + 9, bx0 + bw - 9, by0 + bh - 9), radius=28, fill=MAGENTA)
    d.rounded_rectangle((bx0 + 9, by0 + 9, bx0 + bw - 9, by0 + bh * .48), radius=28, fill=(232, 78, 146))
    d.rectangle((bx0 + 9, by0 + bh * .36, bx0 + bw - 9, by0 + bh * .48), fill=(232, 78, 146))
    d.line((bx0 + 30, by0 + bh - 26, bx0 + bw - 30, by0 + bh - 26), fill=GOLD, width=3)
    # "MODEL" tab on top
    lw = d.textlength("MODEL", font=tab_font) + 90
    lx0 = (W - lw) / 2
    d.rounded_rectangle((lx0, by0 - 46, lx0 + lw, by0 + 30), radius=38, fill=CREAM, outline=GOLD, width=6)
    d.text((W / 2, by0 - 8), "MODEL", font=tab_font, fill=DEEP, anchor="mm")
    # nail icons each side: chrome ombre left, gold tips right
    _nail(d, bx0 + 85, cy + 8, 46, (130, 40, 70))
    _nail(d, bx0 + bw - 85, cy + 8, 46, GOLD)
    d.text((W / 2, cy + 12), MODEL_NAME, font=name_font, fill=(255, 255, 255), anchor="mm", stroke_width=4, stroke_fill=DEEP)


def build():
    base = Image.open(ROOT / "public/ggs-story/ggs-story-18-massage.png").convert("RGB")
    prev = Image.open(ROOT / "public/ggs-story/ggs-story-17-nail-art.png").convert("RGB")
    diff = np.max(np.abs(np.asarray(base).astype(np.int16) - np.asarray(prev).astype(np.int16)), axis=2)
    x0, x1, y0, y1 = 193, 1977, 631, 3184
    region = np.zeros((H, W), bool)
    region[y0:y1, x0:x1] = diff[y0:y1, x0:x1] > 12
    lab, _ = label(region)
    sizes = np.bincount(lab.ravel()); sizes[0] = 0
    win = binary_fill_holes(lab == sizes.argmax())
    alpha = 1 - np.clip(gaussian_filter(win.astype(float), 2.4) * 1.6 - 0.3, 0, 1)

    # Start from Story 24 (frame + plaque already composed) and punch the window out.
    img = Image.open(ROOT / "public/ggs-story/ggs-story-24-nail-art.png").convert("RGBA")
    arr = np.asarray(img).copy()
    a = (alpha * 255).astype("uint8")
    # keep the plaque opaque
    bw = x1 - x0; pw, ph = int(bw * 0.86), 400
    px0 = (x0 + x1 - pw) // 2; py0 = min(y1 - 220, 3000) - 150
    pm = Image.new("L", (W, H), 0)
    ImageDraw.Draw(pm).rounded_rectangle((px0, py0, px0 + pw, py0 + ph + 24), radius=68, fill=255)
    a = np.maximum(a, np.asarray(pm))
    arr[..., 3] = a
    img = Image.fromarray(arr, "RGBA")

    # Model ribbon above the plaque: swallowtail banner, gold trim, small "MODEL" tab, nail icons.
    draw_model_ribbon(img, py0)

    img.save(HERE / "story25-overlay.png", optimize=True)
    ys, xs = np.where(win)
    json.dump({"x": int(xs.min()), "y": int(ys.min()), "w": int(xs.max() - xs.min() + 1), "h": int(ys.max() - ys.min() + 1)}, open(HERE / "story25-window.json", "w"))
    print("ok", xs.min(), ys.min(), xs.max(), ys.max())


if __name__ == "__main__":
    build()
