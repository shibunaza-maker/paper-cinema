# Paper Cinema

Make story shorts with flat paper characters in a real 3D world, using Claude, Blender and code. No video generator and no credits to buy.

![Scenes from The Birth of Cinema](docs/img/film.jpg)
![More scenes from the same film](docs/img/scenes.jpg)

These pictures come from *The Birth of Cinema*, a 93-second film about the Lumière brothers. All the code that draws it is in this repository.

| What you want | Where |
|---|---|
| **Copy the 15 prompts** | [Website with copy buttons](https://shibunaza-maker.github.io/paper-cinema/) or [PROMPTS.md](PROMPTS.md) |
| **Use the skill**, with the paper look ready made | [Install it](#install-the-skill) |
| **Draw a movement curve** | [Curve editor](https://shibunaza-maker.github.io/paper-cinema/curve-editor/) |
| **Understand the code** | [How it works](docs/how-it-works.md) |

## Two ways to use it

- **With the prompts.** Copy the prompt for the style you want, and Claude writes the film code from zero.
- **With the skill.** The paper look is already built: characters, expressions, sets, camera, captions and sound, plus one complete film to study and change.

## Install the skill

In Claude Code:

```bash
claude plugin marketplace add shibunaza-maker/paper-cinema
```

```bash
claude plugin install paper-cinema@paper-cinema
```

Restart Claude, then ask:

```text
Use the paper-cinema skill. Find 5 true, surprising stories about inventions, with sources, for a 60-second short. I will choose one.
```

## What you need

| Program | Used for |
|---|---|
| [Blender](https://www.blender.org/download/) 5.2 | 3D sets, light, rendering and making the MP4 |
| [Google Chrome](https://www.google.com/chrome/) | Painting the costumes, and the film look and captions |
| [Node.js](https://nodejs.org/) | Music, sound effects and the small local server |
| [Python](https://www.python.org/) 3 | Small helper steps |
| [Git for Windows](https://git-scm.com/) | The Bash terminal that runs `make.sh` |

All of them are free.

## Render the example film

In Git Bash:

```bash
cd skills/paper-cinema/engine
./make.sh check        # are the programs installed?
./make.sh prepare      # paint the characters and the small films on the cinema screen
./make.sh stills       # one test picture per shot, in out/stills
./make.sh render 3     # every frame, with 3 jobs at once
```

The render continues where it stopped if you interrupt it. The narration recording is not included. [How it works](docs/how-it-works.md#voice) explains how to add a voice and finish the MP4.

**How long it takes.** On a laptop with an RTX 3070 graphics card, the full render of 2,237 frames took about 45 minutes with three jobs, while the computer was also doing other work.

**Tested on Windows 10 only.** On Mac or Linux you must set `BLENDER`, `CHROME` and `FONT_DIR` yourself, and it has not been tried.

## Facts in the example film

The film says the train film was not among the ten shown on 28 December 1895, and that there is no reliable evidence of a panic. The newspaper page is an illustration made for the film, not a scan. The brothers are simple cartoons, not portraits.

## Credits

The idea of sharing a film as a skill, prompts and a curve editor comes from [Histórias em código](https://github.com/paullabs/historias-em-codigo) by LABS. The code, prompts, text and pictures here were made separately, with Claude.

[MIT licence](LICENSE). Other people's components are listed in [THIRD_PARTY.md](THIRD_PARTY.md).
