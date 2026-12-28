---
name: paper-cinema
description: Make or change a narrated vertical short with flat, ink-outlined paper characters in real 3D sets, rendered with Blender and code. Use when someone wants a story, history or explainer short in the paper cut-out style, or wants to change the example film in this skill.
---

# Paper Cinema

The `engine/` folder beside this file holds a complete example film: *The Birth of Cinema*, 93 seconds, 47 shots. Study it, then make a new film from it.

## Rules

1. **True stories need sources.** Give a source for every date, number and quote. Say when something is disputed. Never invent evidence.
2. **Ask before you download or install anything.** Say what it is, where it comes from and how big it is.
3. **Original designs only.** Do not copy another channel's characters, frames, script or music. Real people become simple cartoons, not realistic likenesses.
4. **Never upload or publish** unless the user asks for it.
5. **Do not claim checks you did not do.** You cannot hear the sound, so ask the user to listen.

## Workflow

1. Offer 5 stories with sources. The user picks one.
2. Write the narration: hook, build-up, explanation, payoff. Get it approved.
3. Get the voice: the user's recording, or a voice model they approve. Never clone a real person's voice without permission.
4. Copy `engine/` into the user's project and work on the copy. Never edit the installed skill.
5. Run `./make.sh check`. On Windows, use Git Bash.
6. Write `script.json`, record the voice, and check `timing.json`. The voice decides the timing, never the other way round.
7. Write the captions in `captime.py` and the shots in `shots.py`. Build new places in `scenes.py`.
8. Run `./make.sh prepare`, then `./make.sh stills`. Look at every still. Fix cropped faces, blocked views, dark pictures and captions over faces. Show the user.
9. Run `./make.sh render`, `./make.sh sound` and `./make.sh video`.
10. Check the finished MP4: length, size, black or frozen parts, loudness, sync, and one still per shot.

## Where things are

| File | What it does |
|---|---|
| `script.json` | Narration lines: id, text, pause after the line, speed |
| `timing.json` | Start and end of each spoken line, in seconds |
| `captime.py` | Caption pieces and their colours (`y:` yellow, `r:` red, `g:` green) |
| `shots.py` | The shot list: time, place, camera, options, and crowd moods |
| `scenes.py`, `sets.py` | Places and large props |
| `paper.py` | The paper characters: body, face, arms, legs |
| `paint.html` | Paints costumes, hair, hats and faces |
| `kit.py` | Materials, shapes, lights, camera and movement curves |
| `film.py` | Renders frames |
| `post.js` | Film look, blur, captions and closing text |
| `make_audio.mjs`, `mix.py` | Music, effects and the mix with the voice |

## Characters

A character is a small description, for example:

```python
Paper(dict(coat='#4a3a5c', hat='top', hatc='#1b1920', band='#7a2a35', mou=2, tie='#c8a050', hair='#4a3020'))
```

Place it with `set(x, y, z, turn, pose)`. A pose mixes `mouth` (smile, flat, o, laugh, sad, grit), `eyes` (dot, wide, happy, lid), `brow`, `look`, `tilt`, `blink`, `armL` and `armR`. Run `prepare` again after adding a character, or it will have no costume.

## Shots

```python
(start, end, 'place', inner, camera, options)
```

`inner(t)` turns shot time into scene time. `mv(from, to)` moves the camera between two positions of x, y, z, look-at x, y, z, lens angle, and optional roll and focus distance. Options include `whip`, `card`, `bw`, `mood`, `shake`, `freeze` and `final`.

The music and effects in `make_audio.mjs` refer to shot numbers and caption words, so update them when the shot list changes.
