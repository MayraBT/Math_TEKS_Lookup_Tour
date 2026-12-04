"""Make single narration clips (same settings as make_audio.py) and update durations.json.
usage: python3 one_clip.py [--replace] <tour dir> <model dir> <track> <1-based number> [...more track number pairs]"""
import json, os, subprocess, sys, tempfile
import soundfile as sf
from kokoro_onnx import Kokoro
rep = '--replace' in sys.argv; args = [x for x in sys.argv[1:] if x != '--replace']
tour, mdir, rest = args[0], args[1], args[2:]
k = Kokoro(os.path.join(mdir, 'kokoro-v1.0.onnx'), os.path.join(mdir, 'voices-v1.0.bin'))
N = json.load(open(os.path.join(tour, 'build', 'narration.json')))
dp = os.path.join(tour, 'audio', 'durations.json'); dur = json.load(open(dp))
for t, n in zip(rest[::2], map(int, rest[1::2])):
    a, sr = k.create(N[t][n-1], voice='af_heart', speed=1.0, lang='en-us')
    wav = tempfile.mktemp(suffix='.wav'); sf.write(wav, a, sr)
    mp3 = os.path.join(tour, 'audio', f'{t}_{n:02d}.mp3')
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',wav,'-af','adelay=250,apad=pad_dur=0.3,loudnorm=I=-16','-ar','44100','-ac','1','-b:a','96k',mp3], check=True)
    d = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',mp3], capture_output=True, text=True).stdout)
    if rep: dur[t][n-1] = round(d, 2)
    else: dur[t].insert(n-1, round(d, 2))
    os.remove(wav); print(t, n, d)
json.dump(dur, open(dp, 'w'))
