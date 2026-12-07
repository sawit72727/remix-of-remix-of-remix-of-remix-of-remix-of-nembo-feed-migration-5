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
    center(d, 330, "GGS BEAUTY", f(64), ACCENT)
    center(d, 420, "SHERLINA SILK", f(140, "title"), INK)
    center(d, 580, "MOISTURIZER LOTION", f(104, "title"), INK)
    tag = "PROMO SPESIAL · NETTO 250 GR"
    tf = f(56)
    tw = d.textlength(tag, font=tf)
    d.rounded_rectangle((CX - tw / 2 - 46, 730, CX + tw / 2 + 46, 830), radius=50, fill="#fff1f6")
    d.text((CX, 780), tag, font=tf, fill=ACCENT, anchor="mm")
    # angled price badge, kept above the plaque and inside the braid
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(layer).polygon([(150, 1930), (1560, 2010), (1610, 2440), (150, 2440)], fill=(236, 96, 146, 245))
    shadow = layer.filter(ImageFilter.GaussianBlur(30))
    img.paste(Image.new("RGB", (W, H), "#a0144f"), (12, 18), shadow.split()[3].point(lambda a: a * 0.35))
    img.paste(layer, (0, 0), layer)
    d = ImageDraw.Draw(img)
    d.text((270, 2050), "DISKON JADI", font=f(80), fill="white")
    d.text((260, 2150), "Rp", font=f(110), fill="white")
    d.text((440, 2095), "60.000", font=f(280), fill="white")
    # bottom plaque of the frame
    d.rounded_rectangle((330, 2470, 1830, 2770), radius=52, fill="#fff4f8", outline="#f3a6c4", width=6)
    d.text((CX, 2575), "Tersedia di GGS Beauty", font=f(84, "title"), fill=ACCENT, anchor="mm")
    d.text((CX, 2680), "@ggsbeauty.hair.co", font=f(54, "body"), fill=INK, anchor="mm")
    result = frame.copy()
    result.paste(img, (0, 0), mask)
    out.parent.mkdir(parents=True, exist_ok=True)
    result.save(out, optimize=True)
    return out


if __name__ == "__main__":
    print(build())
