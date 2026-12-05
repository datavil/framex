INK,BLUE,RED,LIGHT,DARK="#1c1b19","#2485f1","#e4572e","#f7f5f0","#161513"
# arms of the x, drawn pointing up from the centre then rotated
def mark(shape,ink,out=0,gap=16,w=24,L=42):
    s=""
    for angle,color in ((-45,ink),(45,RED),(135,ink),(225,BLUE)):
        g=gap+(out if angle==45 else 0); a,b=-w/2,w/2; n=-g; f=-g-L
        if shape=="bar": d=f"M{a} {n}V{f}H{b}V{n}Z"
        if shape=="roof": d=f"M{a} {n}V{f}L0 {f-w/2}L{b} {f}V{n}Z"
        if shape=="point": d=f"M{a} {n-w/2}V{f}H{b}V{n-w/2}L0 {n}Z"
        if shape=="both": d=f"M0 {n}L{a} {n-w/2}V{f}L0 {f-w/2}L{b} {f}V{n-w/2}Z"
        s+=f'<path transform="translate(60 60) rotate({angle})" d="{d}" fill="{color}"/>'
    return s
V={"c3-village":dict(shape="roof",L=32),"c4-converge":dict(shape="point",gap=7,L=48),
   "c5-merged":dict(shape="both",gap=7,L=39),"c5-merged-long":dict(shape="both",gap=7,L=45)}
for n,k in V.items():
    for suffix,ink in (("",INK),("-dark",LIGHT)):
        open(f"{n}{suffix}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120">{mark(ink=ink,**k)}</svg>')
s=f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1200" font-family="Helvetica"><rect width="1200" height="1200" fill="{LIGHT}"/>'
for i,(n,k) in enumerate(V.items()):
    y=i*300
    for x,ink,bg in ((0,INK,LIGHT),(600,LIGHT,DARK)):
        m=mark(ink=ink,**k)
        s+=f'<rect x="{x}" y="{y}" width="600" height="300" fill="{bg}"/><svg x="{x+50}" y="{y+50}" width="180" height="180" viewBox="0 0 120 120">{m}</svg><text x="{x+260}" y="{y+160}" font-size="68" font-weight="bold" fill="{ink}">framex</text>'
        for j,z in enumerate((48,32,16)): s+=f'<svg x="{x+265+j*65}" y="{y+200}" width="{z}" height="{z}" viewBox="0 0 120 120">{m}</svg>'
    s+=f'<text x="20" y="{y+35}" font-size="22" fill="{INK}">{n}</text>'
open("merged.svg","w").write(s+"</svg>")
