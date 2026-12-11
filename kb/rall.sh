for n in "$@"; do
 m=scenes_rest.py; [ $n = s32 ] && m=scenes32.py
 (cd $n && python3 ../studio.py project.json --module ../$m --out out --width 1080 --fps 30 --silent-demo > render.log 2>&1)
done
