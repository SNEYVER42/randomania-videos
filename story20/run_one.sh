#!/bin/bash
# usage: run_one.sh name
n=$1; cd /home/claude/randomania-videos/story20
python3 mk.py $n >/dev/null
D=$(python3 -c "print(float(open('probe/$n.dur').read())+0.9)")
rm -rf ep/$n/frames; 
python3 /tmp/rs/pk/randomania-studio/tools/render_html.py ep/$n > logs/$n.render.log 2>&1 || { echo FAIL_RENDER $n; exit 1; }
python3 bgsyn.py $n $D
mkdir -p ../narr20
ffmpeg -y -v error -framerate 30 -i ep/$n/frames/f%05d.jpg -i bg/$n.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -profile:v high -level 5.1 -pix_fmt yuv420p -b:v 12.6M -minrate 12M -maxrate 15M -bufsize 24M -g 60 -r 30 -vf "scale=1440:2560:flags=lanczos,noise=alls=3:allf=t" -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart ../narr20/$n.mp4 || { echo FAIL_ENC $n; exit 1; }
rm -rf ep/$n/frames
ls -la ../narr20/$n.mp4; echo DONE $n
