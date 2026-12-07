"""GGS Feed 79: Sherlina lotion discount poster (AI product scene + real-font text)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FONTS = ROOT / "scripts/ggs-story/promo-inputs"
W, H = 2160, 2880
INK, ACCENT, PINK = "#7a0f3c", "#c2185b", "#ee5c95"


def f(size, face="bold"):
    return ImageFont.truetype(str(FONTS / f"{face}.ttf"), size)


def center(d, y, text, font, fill):
    w = d.textlength(text, font=font)
    d.text(((W - w) / 2, y), text, font=font, fill=fill)


def build(out=ROOT / "public/ggs-feed/ggs-feed-79-promo-lotion.png"):
    img = Image.open(HERE / "promo79-inputs/lotion-ai.png").convert("RGB").resize((W, H), Image.Resampling.LANCZOS)
    d = ImageDraw.Draw(img)
    center(d, 150, "GGS BEAUTY", f(70), ACCENT)
    center(d, 250, "SHERLINA SILK", f(150, "title"), INK)
    center(d, 420, "MOISTURIZER LOTION", f(120, "title"), INK)
    tag = "PROMO SPESIAL · NETTO 250 GR"
    tf = f(62)
    tw = d.textlength(tag, font=tf)
    d.rounded_rectangle(((W - tw) / 2 - 50, 590, (W + tw) / 2 + 50, 700), radius=55, fill="#fff1f6")
    center(d, 608, tag, tf, ACCENT)
    # price corner badge (bottom-left), like the reference's 50% OFF block
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.polygon([(0, 2080), (1680, 2230), (1780, H), (0, H)], fill=(236, 96, 146, 245))
    shadow = layer.filter(ImageFilter.GaussianBlur(30))
    img.paste(Image.new("RGB", (W, H), "#a0144f"), (12, 18), shadow.split()[3].point(lambda a: a * 0.35))
    img.paste(layer, (0, 0), layer)
    d = ImageDraw.Draw(img)
    d.text((110, 2300), "DISKON JADI", font=f(90), fill="white")
    d.text((90, 2390), "Rp", font=f(130), fill="white")
    d.text((300, 2330), "60.000", font=f(330), fill="white")
    d.text((110, 2730), "Tersedia di GGS Beauty · @ggsbeauty.hair.co", font=f(48, "body"), fill="white")
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, optimize=True)
    return out


if __name__ == "__main__":
    print(build())
