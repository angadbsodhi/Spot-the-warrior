# Living photos: adding an artwork

1. Put the artwork image (long side about 1200 px) in `../triggers/<id>.jpg`.
2. Compile just that one (from the repo root, with `python3 -m http.server 8765` running there):
   `NODE_PATH=$(npm root -g) node ar/art/tools/compile.js ar/art/media/t/<id>.mind.json /ar/art/triggers/<id>.jpg`
   Image paths are URLs on that server, e.g. `/ar/art/triggers/<id>.jpg`.
3. Add the video to `../media/` and a line to `PIECES` in `../index.html`.
4. Rebuild the combined file in PIECES order:
   `python3 ar/art/tools/merge.py ar/art/media/targets.mind.json ar/art/media/t/archer.mind.json ...`
5. Bump the `?v=` number on `TARGETS` in `../index.html` so phones fetch the new file.
