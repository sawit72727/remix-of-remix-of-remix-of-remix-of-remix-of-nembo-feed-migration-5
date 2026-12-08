"""GGS Feed 80: Family Gathering holiday notice (AI rafting scene + real-font text, braid frame)."""
from pathlib import Path
from build_promo_73 import make_frame
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FONTS = ROOT / "scripts/ggs-story/promo-inputs"
W, H = 2160, 2880
CX = 1080
INK, ACCENT, PINK = "#7a0f3c", "#c2185b", "#ee5c95"


def f(size, face="bold"):
    return ImageFont.truetype(str(FONTS / f"{face}.ttf"), size)


def glow_text(img, xy, text, font, fill, stroke="#ffffff", sw=14, shadow=(20, 60, 140, 110)):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.text((xy[0], xy[1] + 14), text, font=font, fill=shadow, anchor="mm", stroke_width=sw, stroke_fill=shadow)
    layer = layer.filter(ImageFilter.GaussianBlur(12))
    img.alpha_composite(layer)
    ImageDraw.Draw(img).text(xy, text, font=font, fill=fill, anchor="mm", stroke_width=sw, stroke_fill=stroke)


def build(out=ROOT / "public/ggs-feed/ggs-feed-80-libur-family-gathering.png"):
    # Owner: full-bleed design, no braid frame.
    scene = Image.open(HERE / "libur80-inputs/rafting-ai.png").convert("RGB")
    img = scene.resize((W, H), Image.Resampling.LANCZOS).convert("RGBA")
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shade)
    for i in range(500):
        sd.line((0, H - i, W, H - i), fill=(122, 15, 60, int(170 * (1 - i / 500))))
    img.alpha_composite(shade)
    glow_text(img, (CX, 300), "LIBUR", f(150), "#ffffff", stroke=ACCENT, sw=10)
    glow_text(img, (CX, 500), "FAMILY GATHERING", f(170, "title"), "#ffffff", stroke=INK, sw=12)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((CX - 460, 640, CX + 460, 760), radius=60, fill="#ffffff")
    d.text((CX, 700), "9–10 Desember 2026", font=f(70), fill=ACCENT, anchor="mm")
    # bottom plaque: reopening + invitation for today
    d.rounded_rectangle((280, 2480, 1880, 2780), radius=52, fill="#fff4f8", outline="#f3a6c4", width=6)
    d.text((CX, 2575), "Buka lagi 11 Desember", font=f(92, "title"), fill=INK, anchor="mm")
    d.text((CX, 2690), "Mau perawatan? Hari ini ya!", font=f(64), fill=ACCENT, anchor="mm")
    result = img
    out.parent.mkdir(parents=True, exist_ok=True)
    result.convert("RGB").save(out, optimize=True)
    return out


if __name__ == "__main__":
    print(build())
