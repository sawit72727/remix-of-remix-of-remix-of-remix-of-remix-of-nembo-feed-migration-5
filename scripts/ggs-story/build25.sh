#!/usr/bin/env bash
# Story 25: 15 s reel = AI clip (8 s) + original footage 1.5-8.5 s, behind story25-overlay.png.
set -euo pipefail
cd "$(dirname "$0")"; root=../..; out=$root/public/ggs-story
ffmpeg -y -i story25-ai-source.mp4 -ss 1.5 -t 7 -i $out/ggs-story-25-original.mp4 -i story25-overlay.png -filter_complex "\
[0:v]setsar=1,fps=30[a];[1:v]setsar=1,fps=30[b];[0:a]aresample=44100[aa];[1:a]aresample=44100[ba];\
[a][aa][b][ba]concat=n=2:v=1:a=1[v][au];\
[v]scale=892:1265:force_original_aspect_ratio=increase,crop=892:1265[vid];\
color=c=0xf6c1d6:s=1080x1920:d=15[bg];[bg][vid]overlay=96:315[base];\
[2:v]scale=1080:1920:flags=lanczos[ov];[base][ov]overlay=0:0,format=yuv420p[final]" \
 -map "[final]" -map "[au]" -t 15 -c:v libx264 -preset medium -crf 18 -threads 2 -c:a aac -b:a 160k -movflags +faststart $out/ggs-story-25-reel-15s.mp4
ffmpeg -y -ss 3 -i $out/ggs-story-25-reel-15s.mp4 -frames:v 1 -q:v 3 $out/ggs-story-25-reel-poster.jpg
