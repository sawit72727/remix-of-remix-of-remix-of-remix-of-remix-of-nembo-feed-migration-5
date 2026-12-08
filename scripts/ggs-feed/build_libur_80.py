"""GGS Feed 80: Family Gathering holiday notice (AI rafting scene + real-font text, braid frame)."""
from pathlib import Path
from build_promo_73 import make_frame
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FONTS = ROOT / "scripts/ggs-story/promo-inputs"
W, H = 2160, 2880
CX = 1082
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
    frame, mask = make_frame()
    x0, y0, x1, y1 = mask.getbbox()
    scene = Image.open(HERE / "libur80-inputs/rafting-ai.png").convert("RGB")
    k = max((x1 - x0) / scene.width, (y1 - y0) / scene.height)
    scene = scene.resize((round(scene.width * k), round(scene.height * k)), Image.Resampling.LANCZOS)
    img = Image.new("RGBA", (W, H), "#5aa8ee")
    img.paste(scene, (CX - scene.width // 2, y0 + 120))
    # sky fill above the shifted scene
    top = Image.new("RGBA", (W, y0 + 140), "#3f8fe6")
    img.paste(top, (0, 0))
    grad = Image.linear_gradient("L").resize((W, 120))
    img.paste(Image.new("RGBA", (W, 120), "#3f8fe6"), (0, y0 + 120), Image.eval(grad, lambda v: 255 - v))
    glow_text(img, (CX, 400), "LIBUR", f(130), "#ffffff", stroke=ACCENT, sw=10)
    glow_text(img, (CX, 570), "FAMILY GATHERING", f(132, "title"), "#ffffff", stroke=INK, sw=12)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((CX - 460, 680, CX + 460, 800), radius=60, fill="#ffffff")
    d.text((CX, 740), "9–10 Desember 2026", font=f(70), fill=ACCENT, anchor="mm")
    # bottom plaque: reopening + invitation for today
    d.rounded_rectangle((330, 2470, 1830, 2770), radius=52, fill="#fff4f8", outline="#f3a6c4", width=6)
    d.text((CX, 2560), "Buka lagi 11 Desember", font=f(92, "title"), fill=INK, anchor="mm")
    d.text((CX, 2680), "Mau perawatan? Hari ini ya!", font=f(64), fill=ACCENT, anchor="mm")
    result = frame.copy().convert("RGBA")
    result.paste(img, (0, 0), mask)
    out.parent.mkdir(parents=True, exist_ok=True)
    result.convert("RGB").save(out, optimize=True)
    return out


if __name__ == "__main__":
    print(build())
