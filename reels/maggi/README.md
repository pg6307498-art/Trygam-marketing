# Maggi reel: how to re-render

1. Get the 3d-skill engine (scripts/engine.py and assets/fonts) and install numpy, opencv-python-headless, pillow, ffmpeg.
2. Put the ElevenLabs voice file next to build_scene.py and name it voice2.mp3 (13.2 s).
3. python3 build_scene.py   (writes scene3.json)
4. python3 scripts/engine.py scene3.json --stills 0.9,4.2,7,10.5   (check frames first)
5. python3 scripts/engine.py scene3.json --jobs 2   (renders trygam_maggi_voice.mp4)

Change the watermark by editing handle in build_scene.py (currently @trygam, a placeholder).
The mp4 files themselves are not in this repo: the Handoff Notes connector accepts text files only.
