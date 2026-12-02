"""Voice narration for the guided tour: one MP3 per step from narration.json (Piper TTS, en_US-lessac-high).
usage: python3 build/make_audio.py <tour dir> <voice .onnx>"""
import json, os, subprocess, sys, tempfile
tour, voice = sys.argv[1], sys.argv[2]
N = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'narration.json')))
out = os.path.join(tour, 'audio'); os.makedirs(out, exist_ok=True)
dur = {}
for t, lines in N.items():
    dur[t] = []
    for k, txt in enumerate(lines, 1):
        wav = tempfile.mktemp(suffix='.wav'); mp3 = os.path.join(out, f'{t}_{k:02d}.mp3')
        subprocess.run([sys.executable, '-m', 'piper', '-m', voice, '-f', wav, '--sentence-silence', '0.35'], input=txt.encode(), check=True, capture_output=True)
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', wav, '-af', 'adelay=250,apad=pad_dur=0.3,loudnorm=I=-16', '-ar', '44100', '-ac', '1', '-b:a', '80k', mp3], check=True)
        d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp3], capture_output=True, text=True).stdout)
        dur[t].append(round(d, 2)); os.remove(wav)
    print(t, len(lines), 'clips', round(sum(dur[t])), 's')
json.dump(dur, open(os.path.join(out, 'durations.json'), 'w'))
