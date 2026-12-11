"""GGS Feed 81 (framed): closed-today notice in the shared braid frame with an AI Indonesian hair photo."""
from pathlib import Path
from build_promo_73 import make_frame
from build_promo_79 import f, center, CX, W, H, INK, ACCENT
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def build(out=ROOT / "public/ggs-feed/ggs-feed-81-libur-hari-ini.png"):
    # Owner wanted the usual braid-frame design (not the rafting video) and an Indonesian hair photo.
    frame, mask = make_frame()
    x0, y0, x1, y1 = mask.getbbox()
    scene = Image.open(HERE / "libur81-inputs/pinterest-ai.png").convert("RGB")
    k = max((x1 - x0) / scene.width, (y1 - y0) / scene.height)
    scene = scene.resize((round(scene.width * k), round(scene.height * k)), Image.Resampling.LANCZOS)
    img = Image.new("RGB", (W, H), "#f8c6d8")
    img.paste(scene, (CX - scene.width // 2, y0))
    d = ImageDraw.Draw(img)
    # Pinterest-style: quiet serif text on the empty wall, no outlines
    soft = "#8a4a63"
    d.text((640, 560), "mohon maaf,", font=f(84, "body"), fill=soft, anchor="mm")
    d.text((640, 700), "Hari Ini", font=f(150, "title"), fill=INK, anchor="mm")
    d.text((640, 860), "Libur", font=f(190, "title"), fill=ACCENT, anchor="mm")
    d.line((520, 975, 760, 975), fill=soft, width=4)
    d.text((640, 1030), "sampai jumpa besok", font=f(48, "body"), fill=soft, anchor="mm")
    d.rounded_rectangle((330, 2470, 1830, 2770), radius=52, fill="#fff4f8", outline="#f3a6c4", width=6)
    d.text((CX, 2550), "Besok buka kembali", font=f(60), fill=ACCENT, anchor="mm")
    d.text((CX, 2665), "Sabtu, 12 Desember 2026", font=f(104, "title"), fill=INK, anchor="mm")
    result = frame.copy()
    result.paste(img, (0, 0), mask)
    result.save(out, optimize=True)
    return out


if __name__ == "__main__":
    print(build())
