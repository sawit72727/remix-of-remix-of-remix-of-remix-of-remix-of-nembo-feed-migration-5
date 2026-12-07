"""Compose Feed 76 with embedded artwork and one matching preview/download."""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps

from build_promo_73 import COLORS, HEIGHT, ROOT, WIDTH, font, make_frame

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "benefits76.json").read_text())
INPUTS = HERE / "benefits76-inputs"


def build(output=ROOT / "public/ggs-feed/ggs-feed-76-kelebihan-treatment.png"):
    frame, opening = make_frame()
    content = Image.new("RGB", (WIDTH, HEIGHT), COLORS["paper"])
    draw = ImageDraw.Draw(content)
    cx = WIDTH // 2 - 20
    draw.text((cx, 255), DATA["eyebrow"], font=font(52, "bold"), fill=COLORS["accent"], anchor="ma")
    title = Image.open(INPUTS / "title.png").convert("RGBA")
    title.thumbnail((1260, 370), Image.Resampling.LANCZOS)
    content.paste(title, (cx - title.width // 2, 355), title)
    draw.text((cx, 665), "di GGS Beauty", font=font(66, "bold"), fill=COLORS["ink"], anchor="ma")

    # The rounded photographic window stays fully within the original braid.
    photo = Image.open(INPUTS / "treatment.jpg").convert("RGB")
    photo = ImageOps.fit(photo, (1480, 650), method=Image.Resampling.LANCZOS, centering=(0.5, 0))
    mask = Image.new("L", photo.size)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, 1479, 649), radius=110, fill=255)
    content.paste(photo, (cx - 740, 785), mask)
    draw = ImageDraw.Draw(content)

    for i, item in enumerate(DATA["benefits"]):
        y = 1490 + i * 180
        draw.ellipse((390, y + 10, 480, y + 100), fill=COLORS["accent"])
        draw.text((435, y + 27), str(i + 1).zfill(2), font=font(35, "bold"), fill=COLORS["white"], anchor="ma")
        draw.text((525, y), item["title"], font=font(58, "bold"), fill=COLORS["ink"])
        draw.text((525, y + 79), item["detail"], font=font(38), fill=COLORS["muted"])
        if i < len(DATA["benefits"]) - 1:
            draw.line((525, y + 150, 1720, y + 150), fill=COLORS["line"], width=3)

    draw.text((cx, 2445), DATA["cta"], font=font(47, "bold"), fill=COLORS["accent"], anchor="ma")
    draw.rounded_rectangle((430, 2550, 1700, 2670), radius=60, fill=COLORS["accent"])
    draw.text((cx, 2585), f'{DATA["phone"]}  ·  {DATA["instagram"]}', font=font(35, "bold"), fill=COLORS["white"], anchor="ma")
    result = frame.copy()
    result.paste(content, (0, 0), opening)
    output.parent.mkdir(parents=True, exist_ok=True)
    result.save(output, optimize=True)
    print(output, result.size, output.stat().st_size)
    return result


if __name__ == "__main__":
    build()