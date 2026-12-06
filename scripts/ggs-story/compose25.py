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
MODEL = "Model: Chrome Ombre & Gold Tips"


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

    # Model pill under the plaque.
    font = ImageFont.truetype(str(HERE / "promo-inputs/bold.ttf"), 80)
    d = ImageDraw.Draw(img)
    tw = d.textlength(MODEL, font=font)
    mw, mh = int(tw + 160), 170
    mx0 = (W - mw) // 2; my0 = py0 - mh - 40  # inside the central 3:4 feed crop
    d.rounded_rectangle((mx0, my0 + 12, mx0 + mw, my0 + mh + 12), radius=85, fill=(196, 30, 96))
    d.rounded_rectangle((mx0, my0, mx0 + mw, my0 + mh), radius=85, fill=(255, 255, 255))
    d.rounded_rectangle((mx0 + 10, my0 + 10, mx0 + mw - 10, my0 + mh - 10), radius=75, fill=(196, 30, 96))
    d.text((W / 2, my0 + mh / 2), MODEL, font=font, fill=(255, 255, 255), anchor="mm")

    img.save(HERE / "story25-overlay.png", optimize=True)
    ys, xs = np.where(win)
    json.dump({"x": int(xs.min()), "y": int(ys.min()), "w": int(xs.max() - xs.min() + 1), "h": int(ys.max() - ys.min() + 1)}, open(HERE / "story25-window.json", "w"))
    print("ok", xs.min(), ys.min(), xs.max(), ys.max())


if __name__ == "__main__":
    build()
