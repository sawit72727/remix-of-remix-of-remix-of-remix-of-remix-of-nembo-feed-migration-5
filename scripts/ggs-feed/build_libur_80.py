"""GGS Feed 80: Family Gathering holiday + 'perawatan hari ini' promo video.
Cartoon AI rafting clip (owner: cartoon faces, no braid frame, video) under a
transparent real-font overlay; prices come from Story 19's promo19.json."""
import json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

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


def fancy(canvas, xy, text, font, top, bottom, outline, sw=16, depth=14, angle=0):
    """Gradient-filled word with outline, 3D extrusion and soft drop shadow."""
    box = Image.new("L", (W, 600), 0)
    ImageDraw.Draw(box).text((W // 2, 300), text, font=font, fill=255, anchor="mm")
    bb = box.getbbox()
    pad = sw + depth + 40
    m = box.crop((bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad))
    sw_mask = m.filter(ImageFilter.MaxFilter(sw * 2 + 1))
    layer = Image.new("RGBA", m.size, (0, 0, 0, 0))
    shadow = Image.new("RGBA", m.size, (20, 30, 90, 0))
    sh = Image.new("L", m.size, 0)
    sh.paste(sw_mask, (0, depth + 10))
    shadow.putalpha(sh.filter(ImageFilter.GaussianBlur(14)).point(lambda v: v * 0.55))
    layer.alpha_composite(shadow)
    for i in range(depth, 0, -1):
        e = Image.new("RGBA", m.size, outline)
        a = Image.new("L", m.size, 0); a.paste(sw_mask, (0, i))
        e.putalpha(a); layer.alpha_composite(e)
    o = Image.new("RGBA", m.size, outline); o.putalpha(sw_mask); layer.alpha_composite(o)
    w2 = m.filter(ImageFilter.MaxFilter(7))
    wh = Image.new("RGBA", m.size, "#ffffff"); wh.putalpha(w2); layer.alpha_composite(wh)
    g = Image.linear_gradient("L").resize(m.size)
    t, b = Image.new("RGBA", m.size, top), Image.new("RGBA", m.size, bottom)
    fill = Image.composite(b, t, g); fill.putalpha(m)
    layer.alpha_composite(fill)
    gl = Image.new("RGBA", m.size, (255, 255, 255, 0))
    hl = Image.new("L", m.size, 0); hl.paste(m.crop((0, 0, m.width, m.height // 2)), (0, 0))
    gl.putalpha(ImageChops.multiply(hl, Image.new("L", m.size, 70))); layer.alpha_composite(gl)
    if angle:
        layer = layer.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)
    canvas.alpha_composite(layer, (xy[0] - layer.width // 2, xy[1] - layer.height // 2))


def sticker(canvas, center, angle, kicker, name, price, start, bg="#ffffff", kcol=ACCENT):
    cw, ch = 560, 330
    c = Image.new("RGBA", (cw + 60, ch + 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((30, 30, 30 + cw, 30 + ch), radius=56, fill=bg, outline="#ffd6e7", width=8)
    kw = d.textlength(kicker, font=f(38)) + 60
    d.rounded_rectangle((30 + cw / 2 - kw / 2, 58, 30 + cw / 2 + kw / 2, 118), radius=30, fill=kcol)
    d.text((30 + cw / 2, 88), kicker, font=f(38), fill="#ffffff", anchor="mm")
    d.text((30 + cw / 2, 180), name, font=f(80, "title"), fill=RED, anchor="mm")
    if start:
        d.text((30 + cw / 2, 240), "mulai", font=f(36), fill="#9b6a80", anchor="mm")
    d.text((30 + cw / 2, 300 if start else 280), price, font=f(78), fill=INK, anchor="mm")
    c = c.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)
    s = Image.new("RGBA", c.size, (40, 20, 60, 0))
    s.putalpha(c.getchannel("A").point(lambda v: v * 0.4))
    s = s.filter(ImageFilter.GaussianBlur(16))
    p = (center[0] - c.width // 2, center[1] - c.height // 2)
    canvas.alpha_composite(s, (p[0], p[1] + 18)); canvas.alpha_composite(c, p)


def lighten_pink(im):
    """Brighten only the magenta letter faces (owner found the title pink too dark); plants and props stay."""
    import numpy as np
    rgba = np.array(im.convert("RGBA"))
    hsv = np.array(Image.fromarray(rgba[..., :3]).convert("HSV")).astype(float)
    h, sat, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    w = np.clip((h - 205) / 12, 0, 1) * np.clip((246 - h) / 8, 0, 1) * np.clip((sat - 90) / 60, 0, 1)
    hsv[..., 2] = v + w * (255 - v) * 0.55
    hsv[..., 1] = sat * (1 - 0.22 * w)
    out = np.array(Image.fromarray(hsv.clip(0, 255).astype("uint8"), "HSV").convert("RGB"))
    return Image.fromarray(np.dstack([out, rgba[..., 3]]), "RGBA")


def overlay():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # soft scrims so text reads over moving footage
    sc = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sc)
    for i in range(1300):
        sd.line((0, i, W, i), fill=(25, 70, 160, int(120 * (1 - i / 1300))))
    for i in range(700):
        sd.line((0, H - i, W, H - i), fill=(122, 15, 60, int(200 * (1 - i / 700))))
    img.alpha_composite(sc)
    d = ImageDraw.Draw(img)
    # AI-lettered title (owner's reference style); real words stay in the slide alt text
    t = Image.open(HERE / "libur80-inputs/judul-libur-family-gathering.png")
    t = t.resize((1760, round(t.height * 1760 / t.width)), Image.Resampling.LANCZOS)
    img.alpha_composite(lighten_pink(t), (CX - t.width // 2, 90))
    d = ImageDraw.Draw(img)
    # date pill in the title's glossy pink so it reads as part of the lettering
    d.rounded_rectangle((CX - 500, 968, CX + 500, 1108), radius=70, fill="#ffffff")
    d.rounded_rectangle((CX - 488, 980, CX + 488, 1096), radius=58, fill="#ff5cb3")
    d.rounded_rectangle((CX - 470, 988, CX + 470, 1030), radius=22, fill="#ff8fcd")
    d.text((CX, 1036), "9–10 Desember 2026", font=f(76), fill="#ffffff", anchor="mm", stroke_width=3, stroke_fill="#b0116b")
    # reopening note: plain white pill tucked under the date (owner disliked the notched yellow ribbon)
    note, nf = "Buka lagi 11 Desember", f(58)
    hw = round(d.textlength(note, font=nf) / 2) + 90  # roomy side padding (owner found it too tight)
    d.rounded_rectangle((CX - hw, 1144, CX + hw, 1276), radius=66, fill="#ffffff", outline="#ff8cc8", width=6)
    d.text((CX, 1210), note, font=nf, fill=ACCENT, anchor="mm")
    # promo block
    fancy(img, (CX, 2140), "Mau perawatan? Hari ini ya!", f(104, "title"), "#ffffff", "#ffd6e7", RED, sw=12, depth=10, angle=-2)
    o = {x["name"]: x for x in DATA["offers"]}
    sticker(img, (410, 2470), 6, "PROMO", "Nail Art", rp(o["Nail Art"]["price"]), True)
    sticker(img, (1080, 2440), -3, "PROMO", "Creambath", rp(o["Creambath"]["price"]), True, bg="#fff4f8")
    sticker(img, (1750, 2470), 5, "60 MENIT", "Massage", rp(o["Massage"]["price"]), False, kcol=RED)
    d = ImageDraw.Draw(img)
    d.text((CX, 2780), f"WA {DATA['phone']}   •   IG {DATA['instagram']}", font=f(56), fill="#ffffff", anchor="mm")
    return img


def build():
    ov = overlay()
    ov_path = HERE / "libur80-inputs/overlay.png"
    ov.save(ov_path)  # full 2160x2880 so text stays sharp
    src = HERE / "libur80-inputs/rafting-9x16.mp4"
    out = ROOT / "public/ggs-feed/ggs-feed-80-libur-family-gathering.mp4"
    poster = ROOT / "public/ggs-feed/ggs-feed-80-poster.jpg"
    vf = ("[0:v]fps=30,scale=2160:-2:flags=lanczos,crop=2160:2880:0:0,hqdn3d=1.5:1.5:3:3,unsharp=5:5:0.8:5:5:0,setsar=1[v];"
          "[v][1:v]overlay=0:0,format=yuv420p")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-loop", "1", "-i", str(ov_path),
                    "-filter_complex", vf, "-t", "8", "-an", "-c:v", "libx264", "-profile:v", "high",
                    "-crf", "25", "-preset", "slow", "-tune", "film", "-movflags", "+faststart", str(out)], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1", "-i", str(out), "-frames:v", "1", "-q:v", "2", str(poster)], check=True)
    return out


if __name__ == "__main__":
    if "--overlay" in sys.argv:
        o = overlay(); o.save("/tmp/f80/ov.png")
        bg = Image.open("/tmp/f80/fr1.jpg").convert("RGBA").resize((W, 3840)).crop((0, 0, W, H))
        bg.alpha_composite(o); bg.convert("RGB").resize((720, 960)).save("/tmp/f80/c.jpg")
    else:
        print(build())
