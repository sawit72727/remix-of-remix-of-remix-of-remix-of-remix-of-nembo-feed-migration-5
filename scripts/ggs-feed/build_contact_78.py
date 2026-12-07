"""Build the embedded GGS Feed 78 "Contact Center" slide and its matching download."""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

import build_open_74
from build_promo_73 import COLORS, HEIGHT, ROOT, font, make_frame

HERE = Path(__file__).resolve().parent
INPUTS = HERE / "contact78-inputs"
DATA = json.loads((HERE / "contact78.json").read_text())
CARD_TOP = 1480
# Optical centre of the braid opening (measured from the frame mask), not the canvas centre.
CX = 1082
LEFT, RIGHT = CX - 780, CX + 780
# The frame's bottom pedestal: the tagline sits exactly in its middle.
PEDESTAL_MID = 2704


def backdrop():
    """Feed 74's pink studio backdrop, re-centred on this slide's opening."""
    old = build_open_74.CX
    build_open_74.CX = CX
    try:
        return build_open_74.backdrop()
    finally:
        build_open_74.CX = old


def trimmed(path):
    image = Image.open(path).convert("RGBA")
    return image.crop(image.getchannel("A").point(lambda v: 255 if v > 12 else 0).getbbox())


def icon(name, size):
    """White brand glyph (rasterised from src/lib/brand-icons.tsx)."""
    glyph = trimmed(INPUTS / f"{name}.png")
    scale = size / max(glyph.size)
    return glyph.resize((round(glyph.width * scale), round(glyph.height * scale)), Image.Resampling.LANCZOS)


def build(output=ROOT / "public/ggs-feed/ggs-feed-78-contact-center.png"):
    frame, mask = make_frame()
    content = backdrop().convert("RGBA")
    draw = ImageDraw.Draw(content)
    # No typed brand line on top: the owner found it detached; the GGS logo on the scooter box carries the brand.

    # The Feed 75 couple on the GGS scooter (same embedded AI cutout).
    for y, x0, x1 in [(990, 300, 530), (1080, 270, 460), (1170, 320, 570)]:
        draw.rounded_rectangle((x0, y, x1, y + 12), radius=6, fill="#f7a9c8")
    motor = trimmed(HERE / "home75-inputs/motor-ai.png")
    width = 1160
    motor = motor.resize((width, round(motor.height * width / motor.width)), Image.Resampling.LANCZOS)
    top = CARD_TOP + 34 - motor.height
    ground = Image.new("RGBA", content.size)
    ImageDraw.Draw(ground).ellipse((CX - 560, CARD_TOP - 60, CX + 560, CARD_TOP + 50), fill=(150, 30, 80, 120))
    content.alpha_composite(ground.filter(ImageFilter.GaussianBlur(36)))
    content.alpha_composite(motor, (CX - width // 2, top))

    card = Image.new("RGBA", content.size)
    ImageDraw.Draw(card).rounded_rectangle((CX - 910, CARD_TOP + 14, CX + 910, HEIGHT), radius=150, fill=(150, 30, 80, 110))
    content.alpha_composite(card.filter(ImageFilter.GaussianBlur(30)))
    draw = ImageDraw.Draw(content)
    draw.rounded_rectangle((CX - 910, CARD_TOP, CX + 910, HEIGHT), radius=150, fill=COLORS["paper"])

    # Title in real font glyphs so the spelling is exact.
    y = CARD_TOP + 50
    draw.text((CX + 5, y + 6), DATA["title"], font=font(200, "title"), fill=COLORS["line"], anchor="ma")
    draw.text((CX, y), DATA["title"], font=font(200, "title"), fill=COLORS["accent"], anchor="ma")
    y += 258
    for side in (-1, 1):
        draw.line((CX + side * 50, y, CX + side * 420, y), fill=COLORS["line"], width=5)
    draw.polygon([(CX, y - 16), (CX + 16, y), (CX, y + 16), (CX - 16, y)], fill=COLORS["pink"])
    y += 40
    draw.text((CX, y), DATA["subtitle"], font=font(52, "body"), fill=COLORS["muted"], anchor="ma")
    y += 110

    # Two main channels.
    for name, label, value, colour in (
        ("whatsapp", "WhatsApp", DATA["whatsapp"], "#1faa59"),
        ("instagram", "Instagram", DATA["instagram"], COLORS["pink"]),
    ):
        shadow = Image.new("RGBA", content.size)
        ImageDraw.Draw(shadow).rounded_rectangle((LEFT, y + 12, RIGHT, y + 202), radius=95, fill=(150, 30, 80, 70))
        content.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(16)))
        draw = ImageDraw.Draw(content)
        draw.rounded_rectangle((LEFT, y, RIGHT, y + 190), radius=95, fill=COLORS["white"], outline=COLORS["line"], width=4)
        draw.ellipse((LEFT + 20, y + 20, LEFT + 170, y + 170), fill=colour)
        glyph = icon(name, 88)
        content.alpha_composite(glyph, (LEFT + 95 - glyph.width // 2, y + 95 - glyph.height // 2))
        draw = ImageDraw.Draw(content)
        draw.text((LEFT + 212, y + 30), label.upper(), font=font(38, "bold"), fill=COLORS["muted"])
        size = 88
        while draw.textlength(value, font=font(size, "bold")) > RIGHT - LEFT - 290:
            size -= 2
        draw.text((LEFT + 212, y + 78), value, font=font(size, "bold"), fill=COLORS["ink"])
        y += 220

    # Opening hours and booking side by side.
    y += 6
    gap = 32
    half = (RIGHT - LEFT - gap) // 2
    for i, (label, value) in enumerate(((DATA["hoursLabel"], DATA["hours"]), (DATA["bookingLabel"], DATA["booking"]))):
        x0 = LEFT + i * (half + gap)
        fill = COLORS["accent"] if i == 0 else COLORS["soft"]
        draw.rounded_rectangle((x0, y, x0 + half, y + 190), radius=60, fill=fill)
        mid = x0 + half // 2
        draw.text((mid, y + 30), label, font=font(36, "bold"), fill=COLORS["white"] if i == 0 else COLORS["accent"], anchor="ma")
        size = 76
        while draw.textlength(value, font=font(size, "bold")) > half - 70:
            size -= 2
        draw.text((mid, y + 132), value, font=font(size, "bold"), fill=COLORS["white"] if i == 0 else COLORS["ink"], anchor="mm")
    print("motor top", top, "chips bottom", y + 190)
    draw.text((CX, PEDESTAL_MID), DATA["tagline"], font=font(62, "title"), fill=COLORS["ink"], anchor="mm")

    result = frame.copy()
    result.paste(content.convert("RGB"), (0, 0), mask)
    output.parent.mkdir(parents=True, exist_ok=True)
    result.save(output, optimize=True)
    print(output, result.size, output.stat().st_size)
    return result


if __name__ == "__main__":
    build()
