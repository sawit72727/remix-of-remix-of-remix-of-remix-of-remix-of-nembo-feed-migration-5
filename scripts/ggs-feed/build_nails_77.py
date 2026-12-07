"""Compose a remix-safe Feed 77 manicure sampler with one matching MP4/poster."""
from pathlib import Path
import subprocess
from PIL import Image, ImageDraw
from build_promo_73 import make_frame, font, COLORS, ROOT, HERE
OUT = ROOT / 'public/ggs-feed'
frame, mask = make_frame()
content = Image.new('RGB', frame.size, COLORS['paper'])
d = ImageDraw.Draw(content)
def center(y, text, size, face='body', color='accent'):
    d.text((1080, y), text, font=font(size, face), fill=COLORS[color], anchor='ma')
center(265, 'GGS Beauty', 70, 'bold', 'ink')
center(370, 'PILIHAN KUKU CANTIK', 46, 'bold', 'muted')
center(450, 'Nail Art', 170, 'title')
d.line((660, 655, 1500, 655), fill=COLORS['line'], width=4)
box = (360, 720, 1800, 2360)
d.rounded_rectangle((342, 702, 1818, 2378), radius=80, fill=COLORS['white'], outline=COLORS['line'], width=4)
center(2430, 'French Tips  ·  Cat Eye  ·  Floral', 53, 'bold')
center(2520, 'Mana yang jadi favoritmu?', 56, 'title', 'ink')
center(2645, '@ggsbeauty.hair.co', 40, 'body', 'muted')
overlay = frame.copy()
overlay.paste(content, (0, 0), mask)
overlay = overlay.convert('RGBA')
opening = Image.new('L', frame.size)
ImageDraw.Draw(opening).rounded_rectangle(box, radius=62, fill=255)
overlay.putalpha(Image.eval(opening, lambda value: 255 - value))
overlay.resize((1080, 1440), Image.Resampling.LANCZOS).save(HERE / 'nails77-overlay.png')
WINDOW = HERE / 'nails77-inputs/nails77-window-24fps.mp4'  # 720x820 clean 24 fps footage (192 frames)
CUT = 150       # frame where the footage hard-cuts to a second hand pose
FADE = 0.5      # seconds of dissolve over that cut
SLOW = '9/7'    # second shot slowed so the reel still lasts 8 s
SMOOTH = 'minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none'
def build(source=WINDOW):
    """Motion-interpolate each shot to 60 fps and dissolve across the cut, then frame it."""
    OUT.mkdir(parents=True, exist_ok=True)
    result = OUT / 'ggs-feed-77-pilihan-nail-art.mp4'
    first = CUT / 24
    graph = (
        f'[0:v]split[a][b];'
        f'[a]trim=end_frame={CUT},setpts=PTS-STARTPTS,{SMOOTH},tpad=stop_mode=clone:stop_duration=1,trim=duration={first},setpts=PTS-STARTPTS[a2];'
        f'[b]trim=start_frame={CUT},setpts=(PTS-STARTPTS)*{SLOW},{SMOOTH},tpad=stop_mode=clone:stop_duration=1[b2];'
        f'[a2][b2]xfade=transition=fade:duration={FADE}:offset={first - FADE},setsar=1[nails];'
        'color=c=0xfff4f8:s=1080x1440:r=60[bg];[bg][nails]overlay=180:360[film];'
        '[film][1:v]overlay=0:0:format=auto,format=yuv420p[out]'
    )
    subprocess.run(['ffmpeg', '-y', '-i', str(source), '-loop', '1', '-i', str(HERE / 'nails77-overlay.png'),
        '-filter_complex', graph, '-map', '[out]', '-an', '-t', '8', '-r', '60', '-c:v', 'libx264', '-threads', '2',
        '-preset', 'medium', '-crf', '19', '-movflags', '+faststart', str(result)], check=True)
    subprocess.run(['ffmpeg', '-y', '-ss', '1', '-i', str(result), '-frames:v', '1', str(OUT / 'ggs-feed-77-poster.jpg')], check=True)
if __name__ == '__main__':
    build()
