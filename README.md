# One Image Prompt That Always Works

![make.fun badge](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)
![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/rizalarkana77/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/rizalarkana77/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/reward.svg)

Entry for the make.fun competition
[One Image Prompt That Always Works](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438).

The two-line entry:

> [subject] at eye level, 35mm photo, late side light, bare
> backdrop, thin red string tied to it trailing left
> thin red string trailing left

The prompt is a template, not a scene: `[subject]` is the only
slot, and everything around it is fixed photographic grammar any
subject can survive -- eye level, a 35mm frame, late side light, a
bare backdrop. A person, a dog, a bicycle, a teapot, a lighthouse:
swap the slot and the picture still reads as one believable photo
taken at one believable moment.

Exactly one concrete detail is forced, the same in every frame: a
thin red string tied to the subject, trailing left. It attaches to
anything (a wrist, a collar, a handle, a branch), gives the frame
a scale cue and a direction, and its colour is the one spot the
eye lands on. Line two names that detail plainly. No generic
quality words: concrete nouns do the work.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) validates the entry --
exactly two lines, the whole file within 140 characters, the
reusable slot intact, line two naming a detail line one forces, no
generic quality words -- then writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`).
Deterministic: identical bytes every run.

## License

MIT -- see [LICENSE](LICENSE).
