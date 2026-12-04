# Math TEKS Lookup · Guided tour

A self-running, narrated walkthrough of the two teacher TEKS Lookup tools:

- **Elementary** (Kindergarten–Grade 5): https://mayrabt.github.io/Eureka_Teacher/
- **Secondary** (Grade 6–Algebra II): https://mayrabt.github.io/Carnegie_Teacher/

The tour opens the live tools in a frame and drives them step by step, so it must be served from the same site
(mayrabt.github.io). Narration: `audio/<track>_NN.mp3`, one clip per step, made with Kokoro text-to-speech (kokoro-onnx, voice
af_heart) from `build/narration.json`:

    pip install kokoro-onnx soundfile
    python3 build/make_audio.py . path/to/kokoro-model-folder

If you change a step's text in `index.html`, change its line in `build/narration.json` and remake the audio. To add or remake only some clips, use `build/one_clip.py` (it updates `audio/durations.json`).
