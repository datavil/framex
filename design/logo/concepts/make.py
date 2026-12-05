INK,BLUE,RED,BG="#1c1b19","#2485f1","#e4572e","#f7f5f0"
def p(d,c): return f'<path d="{d}" fill="{c}"/>'
def r(x,y,w,h,c,rx=0): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}"/>'
C={
# A: a dataframe of village pillars: header roofs over columns
"a-frame-houses": "".join(p(f"M{x} 44V34L{x+14} 20L{x+28} 34V44Z",c)+r(x,50,28,14,c)+r(x,70,28,14,c)+r(x,90,28,14,c) for x,c in ((12,INK),(46,BLUE),(80,RED))),
# B: frame brackets around a fetched cell
"b-fetch-frame": p("M16 16H56V32H32V56H16Z",INK)+p("M104 104H64V88H88V64H104Z",INK)+p("M64 16H104V56H88V32H64Z",BLUE)+p("M16 64H32V88H56V104H16Z",BLUE)+r(46,46,28,28,RED),
# C: x built from four table cells, one arriving
"c-x-cells": p("M14 28L28 14L58 44L44 58Z",INK)+p("M62 76L76 62L106 92L92 106Z",INK)+p("M14 92L44 62L58 76L28 106Z",BLUE)+p("M62 44L92 14L106 28L76 58Z",RED),
# D: evolution of the current rows mark, rows ending in a download tip
"d-rows": r(14,20,92,18,INK)+p("M14 51H70L80 60L70 69H14Z",BLUE)+r(14,82,70,18,RED),
}
def svg(b): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120">{b}</svg>'
s=f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1200" font-family="Helvetica" fill="{INK}"><rect width="1200" height="1200" fill="{BG}"/>'
for i,(n,b) in enumerate(C.items()):
    open(n+".svg","w").write(svg(b)); x=(i%2)*600+180; y=(i//2)*600
    s+=f'<svg x="{x}" y="{y+60}" width="240" height="240" viewBox="0 0 120 120">{b}</svg><text x="{x+120}" y="{y+350}" text-anchor="middle" font-size="22">{n[0].upper()}</text><text x="{x+120}" y="{y+410}" text-anchor="middle" font-size="38" font-weight="bold">framex</text>'
    for k,z in enumerate((48,32,16)): s+=f'<svg x="{x+60+k*60}" y="{y+450}" width="{z}" height="{z}" viewBox="0 0 120 120">{b}</svg>'
open("sheet.svg","w").write(s+"</svg>")
