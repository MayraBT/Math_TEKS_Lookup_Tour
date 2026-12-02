"""Voice narration for the guided tour: one MP3 per step from narration.json.
Voice: Kokoro v1.0 (kokoro-onnx), voice af_heart. Model files: kokoro-v1.0.onnx and voices-v1.0.bin from
https://github.com/thewh1teagle/kokoro-onnx/releases (model-files-v1.0).
usage: python3 build/make_audio.py <tour dir> <folder with the two model files> [voice]"""
import json, os, subprocess, sys, tempfile
import soundfile as sf
from kokoro_onnx import Kokoro
tour, mdir = sys.argv[1], sys.argv[2]
VOICE = sys.argv[3] if len(sys.argv) > 3 else 'af_heart'
k = Kokoro(os.path.join(mdir, 'kokoro-v1.0.onnx'), os.path.join(mdir, 'voices-v1.0.bin'))
N = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'narration.json')))
out = os.path.join(tour, 'audio'); os.makedirs(out, exist_ok=True)
dur = {}
for t, lines in N.items():
    dur[t] = []
    for n, txt in enumerate(lines, 1):
        a, sr = k.create(txt, voice=VOICE, speed=1.0, lang='en-us')
        wav = tempfile.mktemp(suffix='.wav'); sf.write(wav, a, sr)
        mp3 = os.path.join(out, f'{t}_{n:02d}.mp3')
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', wav, '-af', 'adelay=250,apad=pad_dur=0.3,loudnorm=I=-16', '-ar', '44100', '-ac', '1', '-b:a', '96k', mp3], check=True)
        d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp3], capture_output=True, text=True).stdout)
        dur[t].append(round(d, 2)); os.remove(wav)
    print(t, len(lines), 'clips', round(sum(dur[t])), 's')
json.dump(dur, open(os.path.join(out, 'durations.json'), 'w'))
