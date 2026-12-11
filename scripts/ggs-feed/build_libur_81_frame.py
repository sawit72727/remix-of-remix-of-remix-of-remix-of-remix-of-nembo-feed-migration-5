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
    scene = Image.open(HERE / "libur81-inputs/hair-ai.png").convert("RGB")
    k = max((x1 - x0) / scene.width, (y1 - y0) / scene.height)
    scene = scene.resize((round(scene.width * k), round(scene.height * k)), Image.Resampling.LANCZOS)
    img = Image.new("RGB", (W, H), "#f8c6d8")
    img.paste(scene, (CX - scene.width // 2 - 120, y0))
    d = ImageDraw.Draw(img)
    # title sits over the hair on the left, away from the face
    for i, (t, s, c) in enumerate([("Mohon Maaf", 96, ACCENT), ("HARI INI", 150, INK), ("LIBUR", 190, INK)]):
        pass
    y = 1500
    for t, s, c in [("Mohon maaf,", 90, "#ffffff"), ("HARI INI", 150, "#ffffff"), ("LIBUR", 200, "#ffd6e6")]:
        fo = f(s, "title")
        d.text((560, y), t, font=fo, fill=c, anchor="mm", stroke_width=8, stroke_fill=INK)
        y += s + 30
    d.rounded_rectangle((330, 2470, 1830, 2770), radius=52, fill="#fff4f8", outline="#f3a6c4", width=6)
    d.text((CX, 2550), "Besok buka kembali", font=f(60), fill=ACCENT, anchor="mm")
    d.text((CX, 2665), "Sabtu, 12 Desember 2026", font=f(104, "title"), fill=INK, anchor="mm")
    result = frame.copy()
    result.paste(img, (0, 0), mask)
    result.save(out, optimize=True)
    return out


if __name__ == "__main__":
    print(build())
