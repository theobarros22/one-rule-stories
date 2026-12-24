# Third-party work

## Stickman Video Director

The characters, worlds, materials and WebGPU renderer (its "B6 / Studio 62" style) come from
[doorlessai/stickman-video-director](https://github.com/doorlessai/stickman-video-director), MIT licensed.
Thank you to its contributors: without that renderer this project would not exist.

- `setup.sh` downloads it from the original repository at a fixed commit. It is not copied into this one.
  When the native library is built, `onerule/library.py` makes a local copy with one line changed, so that small balls look round.
- `onerule/library.py` changes a few lines in the copy it compiles; each change says why.
- `onerule/native/rig.h` contains code adapted from it: `fayHead` is based on `gardenerHead` in `straw.h`,
  and `rigShot` follows the drawing order of `hero` in `actors.h`.
- The pictures shown in this repository were rendered with its characters and worlds.

Its license:

```
MIT License

Copyright (c) 2026 Stickman Video Director contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Archivo Black

Captions use the Archivo Black font, SIL Open Font License 1.1, downloaded together with the renderer.
The license text is in its folder, next to the font.

## Python packages

Installed by `setup.sh`, not included here: wgpu, numpy, resvg-py, Pillow, pocketsphinx and, where there is no C++ compiler, ziglang. `./setup.sh studio` adds opencv-python-headless. Each is under its own license.

## Kokoro (optional)

`./setup.sh voice` installs [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx), and `./story voice` downloads the
[Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) weights (Apache 2.0). It pronounces words with eSpeak NG, which is GPL software.
None of it is included here.

## Audio

No voice, music or sound effect ships with this project. You are responsible for the rights to the audio you add.
