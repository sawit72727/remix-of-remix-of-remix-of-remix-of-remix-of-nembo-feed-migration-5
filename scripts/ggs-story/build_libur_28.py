"""GGS Story 28: 'Hari ini libur' — 9:16 version of Feed 80 (same cartoon rafting
clip, hat title, pink date pill and white 'Buka lagi' pill), uncropped clip."""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ggs-feed"))
import build_libur_80 as f80

ROOT = Path(__file__).resolve().parents[2]
IN = ROOT / "scripts/ggs-feed/libur80-inputs"
W, H, CX = 2160, 3840, 1080
f, ACCENT, RED = f80.f, f80.ACCENT, f80.RED


def overlay():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sc = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sc)
    for i in range(1500):
        sd.line((0, i, W, i), fill=(25, 70, 160, int(120 * (1 - i / 1500))))
    for i in range(900):
        sd.line((0, H - i, W, H - i), fill=(122, 15, 60, int(210 * (1 - i / 900))))
    img.alpha_composite(sc)
    d = ImageDraw.Draw(img)
    # pink 'Hari ini' kicker pill above the title
    k, kf = "HARI INI KAMI", f(70)
    hw = round(d.textlength(k, font=kf) / 2) + 90
    d.rounded_rectangle((CX - hw, 180, CX + hw, 320), radius=70, fill="#ffffff")
    d.rounded_rectangle((CX - hw + 12, 192, CX + hw - 12, 308), radius=58, fill="#ff5cb3")
    d.text((CX, 250), k, font=kf, fill="#ffffff", anchor="mm", stroke_width=3, stroke_fill="#b0116b")
    t = Image.open(IN / "judul-libur-family-gathering.png")
    t = t.resize((1900, round(t.height * 1900 / t.width)), Image.Resampling.LANCZOS)
    img.alpha_composite(f80.lighten_pink(t), (CX - t.width // 2, 340))
    d = ImageDraw.Draw(img)
    # bottom: date pill, reopen pill, contact (no 'perawatan hari ini' — salon is closed today)
    d.rounded_rectangle((CX - 560, 2980, CX + 560, 3140), radius=80, fill="#ffffff")
    d.rounded_rectangle((CX - 546, 2994, CX + 546, 3126), radius=66, fill="#ff5cb3")
    d.rounded_rectangle((CX - 526, 3004, CX + 526, 3052), radius=24, fill="#ff8fcd")
    d.text((CX, 3060), "9–10 Desember 2026", font=f(86), fill="#ffffff", anchor="mm", stroke_width=3, stroke_fill="#b0116b")
    note, nf = "Buka lagi 11 Desember", f(66)
    hw = round(d.textlength(note, font=nf) / 2) + 100
    d.rounded_rectangle((CX - hw, 3190, CX + hw, 3340), radius=75, fill="#ffffff", outline="#ff8cc8", width=6)
    d.text((CX, 3265), note, font=nf, fill=ACCENT, anchor="mm")
    d.text((CX, 3450), "Sampai ketemu lagi ya!", font=f(64), fill="#ffffff", anchor="mm", stroke_width=3, stroke_fill="#7a0f3c")
    d.text((CX, 3560), f"WA {f80.DATA['phone']}   •   IG {f80.DATA['instagram']}", font=f(52), fill="#ffffff", anchor="mm")
    return img


def build():
    ov = overlay(); ovp = IN / "overlay-story28.png"; ov.save(ovp)
    out = ROOT / "public/ggs-story/ggs-story-28-libur-hari-ini.mp4"
    poster = ROOT / "public/ggs-story/ggs-story-28-poster.jpg"
    vf = ("[0:v]fps=30,scale=2160:3840:flags=lanczos,hqdn3d=1.5:1.5:3:3,unsharp=5:5:0.8:5:5:0,setsar=1[v];"
          "[v][1:v]overlay=0:0,format=yuv420p")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(IN / "rafting-9x16.mp4"), "-loop", "1", "-i", str(ovp),
                    "-filter_complex", vf, "-t", "8", "-an", "-c:v", "libx264", "-profile:v", "high", "-crf", "28",
                    "-preset", "slow", "-tune", "film", "-movflags", "+faststart", str(out)], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1", "-i", str(out), "-frames:v", "1", "-q:v", "2", str(poster)], check=True)
    return out


if __name__ == "__main__":
    print(build())
