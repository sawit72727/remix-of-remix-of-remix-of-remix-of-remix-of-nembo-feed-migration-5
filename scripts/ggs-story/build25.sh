#!/usr/bin/env bash
# Story 25: one 15 s AI clip (same hand, Chrome Ombre then Gold Tips) behind story25-overlay.png.
# Source: copy the 15 s AI clip (kept in Files: ggs-story/story25-ai-source-15s.mp4) to scripts/ggs-story/story25-ai-source.mp4 first.
set -euo pipefail
cd "$(dirname "$0")"; root=../..; out=$root/public/ggs-story
ffmpeg -y -i story25-ai-source.mp4 -i story25-overlay.png -filter_complex "\
[0:v]setsar=1,fps=30,scale=892:1265:force_original_aspect_ratio=increase,crop=892:1265[vid];\
color=c=0xf6c1d6:s=1080x1920:d=15[bg];[bg][vid]overlay=96:315[base];\
[1:v]scale=1080:1920:flags=lanczos[ov];[base][ov]overlay=0:0,format=yuv420p[final]" \
 -map "[final]" -map 0:a -t 15 -c:v libx264 -preset medium -crf 18 -threads 2 -c:a aac -b:a 160k -movflags +faststart $out/ggs-story-25-reel-15s.mp4
ffmpeg -y -ss 3 -i $out/ggs-story-25-reel-15s.mp4 -frames:v 1 -q:v 3 $out/ggs-story-25-reel-poster.jpg
