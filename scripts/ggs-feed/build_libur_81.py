"""Feed 81: latest holiday notice, using Feed 80's approved cartoon footage."""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw
import build_libur_80 as base

W, H, CX = 2160, 2880, 1080
HERE = Path(__file__).resolve().parent


def overlay():
    img = Image.new('RGBA', (W, H))
    wash = Image.new('RGBA', (W, H))
    wd = ImageDraw.Draw(wash)
    for y in range(1150):
        wd.line((0, y, W, y), fill=(25, 70, 160, int(110 * (1 - y / 1150))))
    for y in range(950):
        wd.line((0, H-y, W, H-y), fill=(105, 20, 66, int(225 * (1-y/950))))
    img.alpha_composite(wash)
    d = ImageDraw.Draw(img)
    d.text((CX, 135), 'Mohon maaf, hari ini kami', font=base.f(82),
           fill='white', anchor='mm', stroke_width=2, stroke_fill='#5982b6')
    title = Image.open(HERE / 'libur80-inputs/judul-libur-family-gathering.png')
    title = title.resize((1760, round(title.height * 1760 / title.width)), Image.Resampling.LANCZOS)
    img.alpha_composite(base.lighten_pink(title), (CX-title.width//2, 230))
    d = ImageDraw.Draw(img)
    note, font = 'Besok buka kembali', base.f(74)
    hw = round(d.textlength(note, font=font)/2)+100
    d.rounded_rectangle((CX-hw, 1960, CX+hw, 2110), radius=75,
                        fill='white', outline='#ff8cc8', width=6)
    d.text((CX, 2035), note, font=font, fill=base.ACCENT, anchor='mm')
    date = 'Sabtu, 12 Desember 2026'
    df = base.f(80)
    hw = round(d.textlength(date, font=df)/2)+95
    d.rounded_rectangle((CX-hw, 2145, CX+hw, 2315), radius=85, fill='white')
    d.rounded_rectangle((CX-hw+12, 2157, CX+hw-12, 2303), radius=73, fill='#ff5cb3')
    d.text((CX, 2230), date, font=df, fill='white', anchor='mm')
    offers = {o['name']: o for o in base.DATA['offers']}
    base.sticker(img, (410, 2540), 4, 'PROMO', 'Nail Art', base.rp(offers['Nail Art']['price']), True)
    base.sticker(img, (1080, 2520), -2, 'PROMO', 'Creambath', base.rp(offers['Creambath']['price']), True, bg='#fff4f8')
    base.sticker(img, (1750, 2540), 4, '60 MENIT', 'Massage', base.rp(offers['Massage']['price']), False, kcol=base.RED)
    d = ImageDraw.Draw(img)
    d.text((CX, 2795), f"WA {base.DATA['phone']}   •   IG {base.DATA['instagram']}",
           font=base.f(52), fill='white', anchor='mm')
    return img


def build(dest):
    dest.mkdir(parents=True, exist_ok=True)
    ov = dest / 'overlay81.png'
    overlay().save(ov)
    out = dest / 'ggs-feed-81-libur-hari-ini.mp4'
    vf = ('[0:v]fps=30,scale=2160:-2:flags=lanczos,crop=2160:2880:0:0,'
          'hqdn3d=1.5:1.5:3:3,unsharp=5:5:0.8:5:5:0,setsar=1[v];'
          '[v][1:v]overlay=0:0,format=yuv420p')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',str(HERE/'libur80-inputs/rafting-9x16.mp4'),
                    '-loop','1','-i',str(ov),'-filter_complex_threads','2','-filter_complex',vf,
                    '-t','8','-an','-c:v','libx264','-threads','2','-crf','21','-preset','fast',
                    '-movflags','+faststart',str(out)], check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss','1','-i',str(out),'-frames:v','1',
                    '-q:v','2',str(dest/'ggs-feed-81-poster.jpg')],check=True)
    print(out)

if __name__ == '__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--dest',type=Path,default=base.ROOT/'public/ggs-feed')
    build(parser.parse_args().dest)
