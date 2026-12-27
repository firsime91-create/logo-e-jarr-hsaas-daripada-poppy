#!/bin/bash
# Gabung segmen + bunyi -> 4K dan 1080p
set -e
printf "file 'seg%d.mp4'\n" 0 1 2 3 > seg.txt
C="-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart"
A="loudnorm=I=-18:TP=-1.5:LRA=11,aresample=48000"
ffmpeg -v error -y -f concat -i seg.txt -i bunyi.wav -vf "format=yuv420p10le,deband=1thr=0.012:2thr=0.012:3thr=0.012:range=40:blur=1,format=yuv420p,noise=c0s=4:c0f=t+u:c1s=3:c1f=t+u:c2s=3:c2f=t+u" -af $A -c:v libx264 -preset veryfast -tune grain -crf 20 -maxrate 60M -bufsize 80M -profile:v high $C -t 8 e-JARR-Intro-4K.mp4
ffmpeg -v error -y -f concat -i seg.txt -i bunyi.wav -vf "scale=1920:1080:flags=lanczos,noise=c0s=2:c0f=t+u" -af $A -c:v libx264 -preset slow -crf 18 -profile:v high $C -t 8 e-JARR-Intro-1080p.mp4
