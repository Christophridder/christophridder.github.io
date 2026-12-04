FONT = "Helvetica, Arial, 'Liberation Sans', sans-serif"
def rich(x, y, parts, size=17, anchor="start", fill="#1f2937"):
    out = [f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}">']
    low = False
    for txt, st in parts:
        attrs = []
        if st == "sub":
            attrs.append(f'dy="{size*0.3:.1f}" font-size="{size*0.68:.1f}"'); 
        elif low:
            attrs.append(f'dy="{-size*0.3:.1f}"')
        if "i" in st and st != "sub": attrs.append('font-style="italic"')
        if "b" in st: attrs.append('font-weight="bold"')
        if "c:" in st: attrs.append(f'fill="{st.split("c:")[1]}"')
        low = (st == "sub")
        txt = txt.replace(" ", " ")
        out.append(f'<tspan {" ".join(attrs)}>{txt}</tspan>')
    out.append('</text>')
    return "".join(out)
def F(parts): return parts
dot = (" · ", "n")
BLUE, BLUEBG = "#1d4ed8", "#e0ebff"
RED, REDBG = "#c2410c", "#ffe8dc"
ox, oy = 90, 540
def Y(T): return 380 - 2*T
# x-knudepunkter
x0 = ox; x1 = x0+40; x2 = x1+150; x3 = x2+190; x4 = x3+320; x5 = x4+38
s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 600" font-family="{FONT}">')
s.append('<rect width="960" height="600" fill="white"/>')
s.append('<defs><marker id="pil" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#111"/></marker></defs>')
# hjælpelinjer
for T in (0, 100):
    s.append(f'<line x1="{ox}" y1="{Y(T)}" x2="{x5+30}" y2="{Y(T)}" stroke="#9ca3af" stroke-width="1.2" stroke-dasharray="5 5"/>')
    s.append(f'<line x1="{ox-7}" y1="{Y(T)}" x2="{ox}" y2="{Y(T)}" stroke="#111" stroke-width="2"/>')
s.append(rich(ox-12, Y(0)+6, [("T","i"),("smelte","sub")], 17, "end"))
s.append(rich(ox-12, Y(100)+6, [("T","i"),("kog","sub")], 17, "end"))
# akser
s.append(f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="40" stroke="#111" stroke-width="2.2" marker-end="url(#pil)"/>')
s.append(f'<line x1="{ox}" y1="{oy}" x2="925" y2="{oy}" stroke="#111" stroke-width="2.2" marker-end="url(#pil)"/>')
s.append(rich(ox-14, 52, [("T","i")], 22, "end"))
s.append(rich(925, oy+34, [("Δ","n"),("E","i"),("  (tilført energi)","n")], 18, "end"))
# brud på x-aksen og plateau
xb = (x3+x4)/2
def brud(xc, yc):
    return (f'<rect x="{xc-7}" y="{yc-14}" width="14" height="28" fill="white"/>'
            f'<line x1="{xc-11}" y1="{yc+12}" x2="{xc-3}" y2="{yc-12}" stroke="#111" stroke-width="2"/>'
            f'<line x1="{xc+3}" y1="{yc+12}" x2="{xc+11}" y2="{yc-12}" stroke="#111" stroke-width="2"/>')
# kurve
seg = lambda a,b,c,d,col,w: f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
s.append(seg(x0,Y(-40),x1,Y(0),"#111",4))
s.append(seg(x1,Y(0),x2,Y(0),BLUE,6))
s.append(seg(x2,Y(0),x3,Y(100),"#111",4))
s.append(seg(x3,Y(100),x4,Y(100),RED,6))
s.append(seg(x4,Y(100),x5,Y(140),"#111",4))
s.append(brud(xb, Y(100)))
s.append(brud(xb, oy))
# fasenavne
def fase(x,y,t,a="middle"): return f'<text x="{x}" y="{y}" font-size="19" font-style="italic" fill="#4b5563" text-anchor="{a}">{t}</text>'
s.append(fase(x0+28, Y(-28), "is", "start"))
s.append(fase((x1+x2)/2, Y(0)-14, "is + vand"))
s.append(fase(x2+98, Y(62), "vand", "end"))
s.append(fase((x3+xb)/2, Y(100)-14, "vand + damp"))
s.append(fase(x5+10, Y(125), "damp", "start"))
# formler
s.append(rich(x0+18, oy-22, [("E","i"),("opvarm-is","sub"),(" = ","n"),("m","i"),dot,("c","i"),("is","sub"),dot,("Δ","n"),("T","i")]))
# smelte-boks
bx, by, bw, bh = x1+34, Y(0)+18, 200, 40
s.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="8" fill="{BLUEBG}" stroke="{BLUE}" stroke-width="1.6"/>')
s.append(rich(bx+bw/2, by+27, [("E","i"),("smelte","sub"),(" = ","n"),("m","i"),("is","sub"),dot,("L","bi c:"+BLUE),("s","sub")], 19, "middle"))
s.append(rich(x2+112, Y(45)+6, [("E","i"),("opvarm-vand","sub"),(" = ","n"),("m","i"),dot,("c","i"),("vand","sub"),dot,("Δ","n"),("T","i")]))
# fordamp-boks
bw2 = 210; bx2, by2 = xb+25, Y(100)+20
s.append(f'<rect x="{bx2}" y="{by2}" width="{bw2}" height="40" rx="8" fill="{REDBG}" stroke="{RED}" stroke-width="1.6"/>')
s.append(rich(bx2+bw2/2, by2+27, [("E","i"),("fordamp","sub"),(" = ","n"),("m","i"),dot,("L","bi c:"+RED),("f","sub")], 19, "middle"))
s.append(rich(x5-12, Y(140)+4, [("E","i"),("opvarm-damp","sub"),(" = ","n"),("m","i"),dot,("c","i"),("damp","sub"),dot,("Δ","n"),("T","i")], 17, "end"))
# energi-markeringer for smelte- og fordampningsvarme
s.append('</svg>')
open("opvarmningskurve.svg","w").write("\n".join(s))
