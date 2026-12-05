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
| blue | `#2485f1` | `#3e95fe` |
| orange | `#e4572e` | `#f26b43` |
| background used on sheets | `#f7f5f0` | `#161513` |

Wordmarks are custom monoline strokes (width 11, x-height 40..90, ascender 16), so no
font is needed. Every final SVG ships as auto (follows the system theme), `-light` and `-dark`.

## Regenerating

```bash
cd design/logo/final && python3 build.py
```

Concept scripts in `concepts/` write into the current folder. Previews were rendered on
macOS with `qlmanage -t -s 1200 -o . sheet.svg`. Layouts use seeded randomness.
