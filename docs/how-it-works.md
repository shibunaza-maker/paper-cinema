# How it works

The film is made in five steps. Each one reads files from the step before.

| Step | Command | What happens |
|---|---|---|
| Prepare | `./make.sh prepare` | Chrome paints the costumes and faces as flat pictures. Blender renders the small films that play on the cinema screen. |
| Test | `./make.sh stills` | One half-size picture per shot, with the film look and captions. |
| Render | `./make.sh render 3` | Blender renders every frame. Chrome then adds blur, grain, colour, captions and the closing text. |
| Sound | `./make.sh sound` | Node.js composes the music and effects, then mixes them under the voice. |
| Video | `./make.sh video` | Blender joins the frames and the sound into `out/film.mp4`. |

## The paper characters

A character is a handful of flat, see-through pictures hung in a 3D scene: body, head, hair, hat, eyes, brows and mouth. The arms and legs are thin black tubes. Before each frame, `flush()` turns every character towards the camera, so the face can always be read. Lamps in the set still light them, and they cast real shadows.

The film uses 69 different costumes. Each is described in one line of settings, and `paint.html` paints it.

## The timing

The voice is recorded first. `timing.json` holds the start and end of every line. `captime.py` splits each line into caption pieces and looks for tiny pauses in the recording, so captions change where the speaker breathes. Shots start on those same times.

## Voice

The recording is not in this repository. You have two choices.

**Use your own voice.** Record all the lines in `script.json` in order as one file, save it as `audio/voice.wav` (mono, 24,000 Hz, 16-bit), and put the start and end of each line in `timing.json`. Claude can measure them for you.

**Use a computer voice.** The example film uses Kokoro-82M, with the voice `am_michael`.

1. Install the helper in its own Python environment: `pip install kokoro-onnx`
2. Make a folder for the model. From [onnx-community/Kokoro-82M-v1.0-ONNX](https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX), download `onnx/model.onnx` (326 MB) and `voices/am_michael.bin` into it.
3. Run `python -I make_voice.py <that folder>`

Then run `prepare`, `render`, `sound` and `video` again, because the timing may have changed.

## Movement curves

`kit.py` has the curves used in the film: `ss` (soft start and stop), `eio` (strong ease-in-out) and `back` (overshoot). Try your own in the [curve editor](https://shibunaza-maker.github.io/paper-cinema/curve-editor/).

## If something goes wrong

| Problem | Try this |
|---|---|
| "Blender not found" | Set `BLENDER` to the full path of the program. |
| Characters have no costume | Run `./make.sh prepare` again. |
| The computer runs out of memory | Use `./make.sh render 1`. |
| "frames" error when making the video | Run `render` again. It only makes the missing frames. |
| Text looks different | Set `FONT_DIR` to a folder with `georgiab.ttf`. |
