"""GGS Feed 79: Sherlina lotion discount poster (AI product scene + real-font text)."""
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


def center(d, y, text, font, fill):
    w = d.textlength(text, font=font)
    d.text(((W - w) / 2, y), text, font=font, fill=fill)


def build(out=ROOT / "public/ggs-feed/ggs-feed-79-promo-lotion.png"):
    # Owner wants the GGS braid frame kept: the poster lives inside the Feed 71/73 opening.
    frame, mask = make_frame()
    x0, y0, x1, y1 = mask.getbbox()
    scene = Image.open(HERE / "promo79-inputs/lotion-ai.png").convert("RGB")
    k = max((x1 - x0) / scene.width, (y1 - y0) / scene.height)
    scene = scene.resize((round(scene.width * k), round(scene.height * k)), Image.Resampling.LANCZOS)
    img = Image.new("RGB", (W, H), "#f8c6d8")
    img.paste(scene, (CX - scene.width // 2, y0))
    d = ImageDraw.Draw(img)
    # Owner: price must not be a heavy block and keep text minimal.
    center(d, 400, "SHERLINA SILK", f(140, "title"), INK)
    center(d, 560, "Moisturizer Lotion", f(84, "title"), ACCENT)
    # bottom plaque of the frame carries the price
    d.rounded_rectangle((330, 2470, 1830, 2770), radius=52, fill="#fff4f8", outline="#f3a6c4", width=6)
    # normal price struck through (owner: dari 80.000 jadi 60.000)
    lf, pf = f(52), f(60)
    a, b = "DARI ", "Rp80.000"
    c = "  JADI"
    wa, wb, wc = d.textlength(a, font=lf), d.textlength(b, font=pf), d.textlength(c, font=lf)
    x = CX - (wa + wb + wc) / 2
    d.text((x, 2540), a, font=lf, fill=ACCENT, anchor="lm")
    d.text((x + wa, 2540), b, font=pf, fill="#9b6a80", anchor="lm")
    d.line((x + wa - 6, 2542, x + wa + wb + 6, 2542), fill=ACCENT, width=7)
    d.text((x + wa + wb, 2540), c, font=lf, fill=ACCENT, anchor="lm")
    d.text((CX, 2665), "Rp60.000", font=f(150, "title"), fill=INK, anchor="mm")
    result = frame.copy()
    result.paste(img, (0, 0), mask)
    out.parent.mkdir(parents=True, exist_ok=True)
    result.save(out, optimize=True)
    return out


if __name__ == "__main__":
    print(build())
