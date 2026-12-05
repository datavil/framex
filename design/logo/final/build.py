STYLE = ("<style>.ink{fill:#1c1b19}.line{stroke:#1c1b19}.py{fill:#2485f1}.accent{fill:#e4572e}"
         "@media (prefers-color-scheme: dark){.ink{fill:#f7f5f0}.line{stroke:#f7f5f0}"
         ".py{fill:#3e95fe}.accent{fill:#f26b43}}</style>")
THEMES = {"": None, "-light": ("#1c1b19", "#2485f1", "#e4572e"), "-dark": ("#f7f5f0", "#3e95fe", "#f26b43")}

def mark(gap=7, width=24, length=45):
    half = width / 2
    near, far = -gap, -gap - length
    path = f"M0 {near}L{-half} {near-half}V{far}L0 {far-half}L{half} {far}V{near-half}Z"
    arms = ((-45, "ink"), (45, "accent"), (135, "ink"), (225, "py"))
    return "".join(f'<path class="{name}" transform="translate(60 60) rotate({angle})" d="{path}"/>' for angle, name in arms)

# monoline lowercase "frame x": x-height 40..90, ascender 16
WORD = ('<g class="line" fill="none" stroke-width="11" stroke-linejoin="round">'
        '<path d="M14 90V32Q14 18 30 18H36M3 45H34"/>'
        '<path d="M52 90V40M52 62Q53 45 76 45"/>'
        '<path d="M89 45H108Q121 45 121 59V90M121 65H101Q88 65 88 75Q88 85 101 85H121"/>'
        '<path d="M142 90V40M142 59Q143 45 157 45Q171 45 171 59V90M171 59Q172 45 186 45Q200 45 200 59V90"/>'
        '<path d="M221 65H262Q262 45 242 45Q221 45 221 65Q221 85 243 85H260"/>'
        '<path d="M279 41L317 89M317 41L279 89"/></g>')

def write(name, box, body):
    for suffix, colors in THEMES.items():
        text = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" role="img" aria-label="framex">{STYLE}{body}</svg>'
        if colors:
            ink, py, accent = colors
            text = text.replace(STYLE, "").replace('class="ink"', f'fill="{ink}"').replace('class="py"', f'fill="{py}"')
            text = text.replace('class="accent"', f'fill="{accent}"').replace('class="line"', f'stroke="{ink}"')
        open(f"{name}{suffix}.svg", "w").write(text)

write("framex-mark", "12 12 96 96", mark())
write("framex-logo", "0 0 455 120", f'<g>{mark()}</g><g transform="translate(130 0)">{WORD}</g>')
write("framex-favicon", "12 12 96 96", mark(gap=5, width=28, length=41))

sheet = '<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1000"><rect width="1000" height="500" fill="#f7f5f0"/><rect y="500" width="1000" height="500" fill="#161513"/>'
for y, theme in ((0, "-light"), (500, "-dark")):
    for name, x, top, w, h in (("framex-logo", 80, 60, 840, 222), ("framex-mark", 80, 320, 120, 120),
                               ("framex-favicon", 300, 350, 64, 64), ("framex-favicon", 420, 366, 32, 32), ("framex-favicon", 510, 374, 16, 16)):
        inner = open(f"{name}{theme}.svg").read().replace("<svg ", f'<svg x="{x}" y="{y+top}" width="{w}" height="{h}" ', 1)
        sheet += inner
open("preview.svg", "w").write(sheet + "</svg>")
