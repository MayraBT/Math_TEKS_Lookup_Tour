# Math TEKS Lookup · Guided tour

A self-running, narrated walkthrough of the two teacher TEKS Lookup tools:

- **Elementary** (Kindergarten–Grade 5): https://mayrabt.github.io/Eureka_Teacher/
- **Secondary** (Grade 6–Algebra II): https://mayrabt.github.io/Carnegie_Teacher/

The tour opens the live tools in a frame and drives them step by step, so it must be served from the same site
(mayrabt.github.io). Narration: `audio/<track>_NN.mp3`, one clip per step, made with Piper TTS (voice
en_US-lessac-high) from `build/narration.json`:

    python3 build/make_audio.py . path/to/en_US-lessac-high.onnx

If you change a step's text in `index.html`, change its line in `build/narration.json` and remake the audio.
