# framex logo record (December 2026)

## Final mark

An X made of four cells, each pointed at both ends, converging on the center
(`c5-merged-long`): gap 7, width 24, length 45, arms at -45, 45, 135 and 225 degrees.
The favicon is a heavier cut (gap 5, width 28, length 41).

## How we got there

| Step | Sheet | Outcome |
| --- | --- | --- |
| Four concepts: A table houses, B fetch frame, C x cells, D rows | `sheet.png` | C chosen |
| C1 balanced, C2 arriving, C3 roof outer ends, C4 pointed inner ends | `refine.png` | merge C3 and C4 |
| Merged, short and long | `merged.png` | long chosen |

Previous identity: three blue rows icon and a gradient gridded "FrameX" banner
(`.github/framex_banner*.png`, still in the repo).

Scripts: `make.py` (concepts), `refine.py` (C variants), `refine-merged.py` (merge).

## Shared Datavil system

| Role | Light | Dark |
| --- | --- | --- |
| ink | `#1c1b19` | `#f7f5f0` |
| blue | `#0161bd` | `#047df1` |
| orange | `#ef6505` | `#ff772f` |
| background used on sheets | `#f7f5f0` | `#161513` |

Palette update (December 2026): orange and blue moved to the "p4 vivid cobalt" pair. The
old pair (`#e4572e` / `#2485f1` light, `#f26b43` / `#3e95fe` dark) had identical luminance
and hues 142 degrees apart in OKLCH, so neither color led. p4 keeps orange near hue 45 at
full chroma and makes blue clearly darker (OKLCH lightness 0.67 vs 0.50 on light pages).
The colors were swapped by hex code and the PNGs recolored pixel by pixel; the study is in
datavil.github.io `design/palette/`.

Wordmarks are Space Grotesk, weight 600, tracking -0.03em, the datavil.org wordmark
setting (until December 2026 they were custom monoline strokes). `final/bake.py` turns the
word into one path on the old grid (baseline y=90, x-height 40..90) and writes
`final/wordmark-*.svgfrag`, so no font is needed to view or rebuild the logos; rerun it
(`python -I bake.py SpaceGrotesk.ttf 600 <word>`, Space Grotesk is under the SIL OFL 1.1)
only to change the word. Every final SVG ships as auto (follows the system theme), `-light` and `-dark`.

## Regenerating

```bash
cd design/logo/final && python3 build.py
```

Concept scripts in `concepts/` write into the current folder. Previews were rendered on
macOS with `qlmanage -t -s 1200 -o . sheet.svg`. Layouts use seeded randomness.
