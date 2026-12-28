#!/bin/bash
# make.sh check | prepare | stills [fraction] | render [jobs] | sound | video | all
cd "$(dirname "$0")"; mkdir -p tex/p screen raw frames audio out/test
web(){ node server.mjs "$1" | tail -1; }
total(){ python -c "import json;print(json.load(open('meta.json',encoding='utf-8'))['total'])"; }
prepare(){ ./run.sh collect.py | grep -E 'SPECS|Error'; web "page=paint.html&dir=tex/p"; web "page=news.html&dir=tex"; ./run.sh film.py -- screen | grep -E 'SCREEN|Error'; web "page=tex.html&dir=tex"; ./run.sh meta.py | grep -E 'FRAMES|Error'; }
stills(){ L=$(python -c "import json;m=json.load(open('meta.json',encoding='utf-8'));print(','.join(str(int((s['s']+(s['e']-s['s'])*float('${1:-.5}'))*24)) for s in m['shots']))"); ./run.sh film.py -- frames 0 0 50 "$L" | grep -E 'DONE|Error'; web "raw=out/test&dir=out/stills&stills=$L"; echo "stills are in out/stills"; }
render(){ N=$(total); J=${1:-1}; for((j=0;j<J;j++)); do ./run.sh film.py -- frames $((N*j/J)) $((N*(j+1)/J)) | grep -E 'SET|DONE|Error' & done; wait; web "raw=raw&dir=frames&from=0&to=$N"; }
sound(){ node make_audio.mjs; ./run.sh mix.py | grep -E 'MIX|Error'; }
case "$1" in
 check) for c in node python; do command -v $c >/dev/null && echo "ok       $c" || echo "MISSING  $c"; done; ./run.sh --version >/dev/null && echo "ok       blender"; C="${CHROME:-/c/Program Files/Google/Chrome/Application/chrome.exe}"; [ -e "$C" ] && echo "ok       chrome" || echo "MISSING  chrome";;
 prepare) prepare;; stills) stills "$2";; render) render "$2";; sound) sound;; video) ./run.sh compose.py | tail -1;;
 all) prepare; render "$2"; sound; ./run.sh compose.py | tail -1;;
 *) sed -n 2p "$0";;
esac
