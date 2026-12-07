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
    draw.text((cx, 250), "GGS Beauty", font=font(62, "bold"), fill=COLORS["ink"], anchor="ma")
    draw.text((cx, 350), DATA["eyebrow"], font=font(48, "bold"), fill=COLORS["accent"], anchor="ma")
    # Real font glyphs keep the exact spelling, unlike the previous AI lettering.
    title_font = font(213, "title")
    draw.text((cx + 4, 418), "Treatment", font=title_font, fill=COLORS["line"], anchor="ma", stroke_width=2)
    draw.text((cx, 410), "Treatment", font=title_font, fill=COLORS["accent"], anchor="ma")
    draw.line((730, 667, 980, 667), fill=COLORS["line"], width=4)
    draw.line((1140, 667, 1390, 667), fill=COLORS["line"], width=4)
    draw.polygon([(cx, 654), (cx + 13, 667), (cx, 680), (cx - 13, 667)], fill=COLORS["accent"])

    # Larger portrait with an arched top and a contrasting caption ribbon.
    photo = Image.open(INPUTS / "treatment.jpg").convert("RGB")
    photo = ImageOps.fit(photo, (1480, 740), method=Image.Resampling.LANCZOS, centering=(0.5, 0))
    mask = Image.new("L", photo.size)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, 1479, 739), radius=220, fill=255)
    content.paste(photo, (cx - 740, 740), mask)
    draw = ImageDraw.Draw(content)
    draw.rounded_rectangle((610, 1375, 1510, 1490), radius=57, fill=COLORS["accent"])
    draw.text((cx, 1404), "Nyaman. Terawat. Lebih percaya diri.", font=font(36, "bold"), fill=COLORS["white"], anchor="ma")

    def wrap(value, size, max_width, face="body"):
        lines, line = [], ""
        for word in value.split():
            candidate = f"{line} {word}".strip()
            if line and draw.textlength(candidate, font=font(size, face)) > max_width:
                lines.append(line)
                line = word
            else:
                line = candidate
        return lines + [line]

    # Four paired benefits and a full-width fifth create a varied rhythm.
    for i, item in enumerate(DATA["benefits"]):
        wide = i == 4
        x = 385 if wide or i % 2 == 0 else 1130
        y = 1550 + (i // 2) * 300
        w = 1360 if wide else 670
        draw.rounded_rectangle((x, y, x + w, y + (225 if wide else 270)), radius=36,
                               fill=COLORS["soft"] if i % 2 == 0 else COLORS["white"],
                               outline=COLORS["line"], width=3)
        draw.text((x + 32, y + 26), f"0{i + 1}", font=font(46, "title"), fill=COLORS["accent"])
        tx = x + 132
        titles = wrap(item["title"], 48, w - 155, "bold")
        for n, line in enumerate(titles):
            draw.text((tx, y + 28 + n * 57), line, font=font(48, "bold"), fill=COLORS["ink"])
        for n, line in enumerate(wrap(item["detail"], 35, w - 155)):
            draw.text((tx, y + 44 + len(titles) * 57 + n * 44), line, font=font(35), fill=COLORS["muted"])

    draw.text((cx, 2445), DATA["cta"], font=font(43, "bold"), fill=COLORS["accent"], anchor="ma")
    draw.line((660, 2533, 1460, 2533), fill=COLORS["line"], width=3)
    draw.text((cx, 2560), DATA["phone"], font=font(49, "bold"), fill=COLORS["ink"], anchor="ma")
    draw.text((cx, 2633), DATA["instagram"], font=font(34), fill=COLORS["accent"], anchor="ma")
    result = frame.copy()
    result.paste(content, (0, 0), opening)
    output.parent.mkdir(parents=True, exist_ok=True)
    result.save(output, optimize=True)
    print(output, result.size, output.stat().st_size)
    return result


if __name__ == "__main__":
    build()