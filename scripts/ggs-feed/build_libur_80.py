"""GGS Feed 80: Family Gathering holiday + 'treat yourself today' promo poster.
Full-bleed cartoon AI scene (owner: no braid frame, cartoon faces), real-font text, prices from promo19.json."""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FONTS = ROOT / "scripts/ggs-story/promo-inputs"
DATA = json.loads((ROOT / "scripts/ggs-story/promo19.json").read_text())
W, H, CX = 2160, 2880, 1080
INK, ACCENT, RED = "#7a0f3c", "#c2185b", "#e0303a"


def f(size, face="bold"):
    return ImageFont.truetype(str(FONTS / f"{face}.ttf"), size)


def rp(n):
    return "Rp" + f"{n:,}".replace(",", ".")


def shadowed(img, draw_fn, blur=16, offset=16, alpha=90):
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(sh), (20, 40, 110, alpha), offset)
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    draw_fn(ImageDraw.Draw(img), None, 0)


def title(img, xy, text, font, fill, stroke, sw):
    def fn(d, sc, off):
        d.text((xy[0], xy[1] + off), text, font=font, fill=sc or fill, anchor="mm",
               stroke_width=sw, stroke_fill=sc or stroke)
    shadowed(img, fn)


def card(img, center, angle, kicker, name, price, start):
    cw, ch = 620, 360
    c = Image.new("RGBA", (cw + 80, ch + 80), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((40, 40, 40 + cw, 40 + ch), radius=60, fill="#ffffff")
    d.text((40 + cw / 2, 110), kicker, font=f(44), fill=ACCENT, anchor="mm")
    d.text((40 + cw / 2, 200), name, font=f(84, "title"), fill=RED, anchor="mm")
    if start:
        d.text((40 + cw / 2, 270), "mulai", font=f(38), fill="#9b6a80", anchor="mm")
    d.text((40 + cw / 2, 330 if start else 305), price, font=f(80), fill=INK, anchor="mm")
    c = c.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0))
    sh.putalpha(c.getchannel("A").point(lambda v: v * 0.35))
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    pos = (center[0] - c.width // 2, center[1] - c.height // 2)
    img.alpha_composite(sh, (pos[0], pos[1] + 20))
    img.alpha_composite(c, pos)


def build(out=ROOT / "public/ggs-feed/ggs-feed-80-libur-family-gathering.png"):
    img = Image.open(HERE / "libur80-inputs/promo-ai.png").convert("RGB").resize((W, H), Image.Resampling.LANCZOS).convert("RGBA")
    d = ImageDraw.Draw(img)
    # top logo-style chip
    d.rounded_rectangle((CX - 330, -60, CX + 330, 140), radius=70, fill="#ffffff")
    d.text((CX, 75), "GGS BEAUTY", font=f(64), fill=ACCENT, anchor="mm")
    title(img, (CX, 300), "LIBUR FAMILY", f(190, "title"), "#ffffff", INK, 14)
    title(img, (CX, 490), "GATHERING", f(210, "title"), "#ffd6e7", INK, 14)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((CX - 640, 610, CX + 640, 740), radius=65, fill="#ffc83d", outline="#ffffff", width=8)
    d.text((CX, 675), "9–10 Des 2026 · Buka lagi 11 Des", font=f(68), fill=INK, anchor="mm")
    d.rounded_rectangle((CX - 560, 790, CX + 560, 900), radius=55, fill=RED)
    d.text((CX, 845), "Mau perawatan? Hari ini ya!", font=f(66), fill="#ffffff", anchor="mm")
    o = {x["name"]: x for x in DATA["offers"]}
    card(img, (390, 1180), 8, "PROMO HARI INI", "Nail Art", rp(o["Nail Art"]["price"]), True)
    card(img, (1780, 1140), -8, "PROMO HARI INI", "Creambath", rp(o["Creambath"]["price"]), True)
    card(img, (400, 2330), -6, "60 MENIT", "Massage", rp(o["Massage"]["price"]), False)
    pk = DATA["package"]
    card(img, (1770, 2390), 7, "PAKET LENGKAP", "Body Spa", rp(pk["price"]), False)
    # bottom contact bar
    d = ImageDraw.Draw(img)
    d.rectangle((0, H - 170, W, H), fill="#ffffff")
    d.text((W * 0.27, H - 85), "WA " + DATA["phone"], font=f(58), fill=INK, anchor="mm")
    d.line((CX, H - 130, CX, H - 40), fill="#f3a6c4", width=5)
    d.text((W * 0.73, H - 85), "IG " + DATA["instagram"], font=f(58), fill=INK, anchor="mm")
    out.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(out, optimize=True)
    return out


if __name__ == "__main__":
    print(build())
