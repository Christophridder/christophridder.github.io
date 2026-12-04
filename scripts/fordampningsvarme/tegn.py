FONT = "Helvetica, Arial, 'Liberation Sans', sans-serif"
INK = "#1f2937"
def lab(x, y, t, a="start", size=16):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{INK}" text-anchor="{a}">{t}</text>'
def lead(x1,y1,x2,y2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#6b7280" stroke-width="1.2"/><circle cx="{x2}" cy="{y2}" r="2.5" fill="#6b7280"/>'
def thermo(x, ytop, ybot, w=10):
    return (f'<rect x="{x-w/2}" y="{ytop}" width="{w}" height="{ybot-ytop}" rx="{w/2}" fill="#f8fafc" stroke="{INK}" stroke-width="1.6"/>'
            f'<rect x="{x-1.6}" y="{ytop+(ybot-ytop)*0.35}" width="3.2" height="{(ybot-ytop)*0.62}" fill="#dc2626"/>'
            f'<circle cx="{x}" cy="{ybot-2}" r="{w*0.75}" fill="#dc2626" stroke="{INK}" stroke-width="1.6"/>'
            + "".join(f'<line x1="{x-w/2}" y1="{ytop+12+i*12}" x2="{x}" y2="{ytop+12+i*12}" stroke="{INK}" stroke-width="1"/>' for i in range(6)))
# ---------- 1: elkedel ----------
s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 430" font-family="{FONT}">', '<rect width="680" height="430" fill="white"/>']
# bord og væg
s.append(f'<line x1="20" y1="380" x2="600" y2="380" stroke="{INK}" stroke-width="2.5"/>')
s.append('<rect x="600" y="20" width="60" height="390" fill="#f3f4f6"/>')
s.append(f'<line x1="600" y1="20" x2="600" y2="410" stroke="{INK}" stroke-width="2.5"/>')
# stikkontakt
s.append(f'<rect x="586" y="196" width="14" height="58" rx="3" fill="#e5e7eb" stroke="{INK}" stroke-width="1.6"/>')
# vægt
s.append(f'<rect x="110" y="340" width="250" height="40" rx="8" fill="#e5e7eb" stroke="{INK}" stroke-width="2"/>')
s.append(f'<rect x="250" y="348" width="88" height="24" rx="3" fill="#1e293b"/>')
s.append(f'<text x="332" y="366" font-size="15" fill="#86efac" text-anchor="end" font-family="Courier New, monospace">- - - g</text>')
s.append(f'<circle cx="135" cy="360" r="7" fill="#9ca3af" stroke="{INK}" stroke-width="1.2"/>')
# kedel: fod
s.append(f'<rect x="150" y="318" width="170" height="22" rx="6" fill="#374151" stroke="{INK}" stroke-width="2"/>')
# kedel: krop (glas)
body = "M162,318 L178,150 L292,150 L308,318 Z"
s.append(f'<clipPath id="k"><path d="{body}"/></clipPath>')
s.append(f'<path d="{body}" fill="#f1f5f9" stroke="none"/>')
s.append('<rect x="150" y="232" width="170" height="90" fill="#bfdbfe" clip-path="url(#k)"/>')
s.append(f'<path d="M150,232 Q190,226 235,232 T320,232" fill="none" stroke="#3b82f6" stroke-width="1.5" clip-path="url(#k)"/>')
for cx,cy,r in [(200,300,4),(214,280,3),(250,305,5),(268,276,3.5),(232,262,3),(282,298,3)]:
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#3b82f6" stroke-width="1.2"/>')
s.append(f'<path d="{body}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>')
# varmelegeme
s.append(f'<line x1="172" y1="310" x2="298" y2="310" stroke="#ef4444" stroke-width="3"/>')
# hank
s.append(f'<path d="M290,170 C345,170 352,190 350,240 C348,285 330,300 304,300" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>')
s.append(f'<path d="M290,170 C345,170 352,190 350,240 C348,285 330,300 304,300" fill="none" stroke="#6b7280" stroke-width="8" stroke-linecap="round"/>')
# tud
s.append(f'<path d="M180,165 L150,150 L156,143 L182,152" fill="#f1f5f9" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>')
# åbent låg
s.append(f'<g transform="rotate(-62 292 150)"><ellipse cx="331" cy="150" rx="40" ry="7" fill="#9ca3af" stroke="{INK}" stroke-width="1.8"/><rect x="326" y="136" width="12" height="8" rx="2" fill="#4b5563" stroke="{INK}" stroke-width="1.2"/></g>')
# damp
for dx in (0, 22, 44):
    x = 205+dx
    s.append(f'<path d="M{x},138 q-10,-14 0,-28 q10,-14 0,-28" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round"/>')
# termometer
s.append(thermo(268, 40, 290))
# ledning til energimåler
s.append(f'<path d="M320,330 C420,330 430,380 480,370 C530,360 520,300 540,276" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')
# energimåler i stikkontakten
s.append(f'<rect x="512" y="176" width="74" height="100" rx="10" fill="#f9fafb" stroke="{INK}" stroke-width="2"/>')
s.append(f'<rect x="522" y="190" width="54" height="30" rx="3" fill="#1e293b"/>')
s.append(f'<text x="570" y="211" font-size="14" fill="#86efac" text-anchor="end" font-family="Courier New, monospace">kWh</text>')
s.append(f'<circle cx="536" cy="240" r="5" fill="#d1d5db" stroke="{INK}" stroke-width="1.2"/><circle cx="562" cy="240" r="5" fill="#d1d5db" stroke="{INK}" stroke-width="1.2"/>')
s.append(f'<circle cx="549" cy="262" r="6" fill="none" stroke="{INK}" stroke-width="1.4"/>')
# etiketter
s.append(lab(300, 46, "termometer")); s.append(lead(296, 52, 274, 70))
s.append(lab(30, 205, "elkedel med")); s.append(lab(30, 224, "200 g vand (+ lidt)")); s.append(lead(110, 232, 182, 262))
s.append(lab(30, 412, "vægt")); s.append(lead(66, 406, 118, 372))
s.append(lab(450, 120, "energimåler")); s.append(lead(500, 128, 530, 178))
s.append(lab(612, 300, "stik-", size=14)); s.append(lab(612, 316, "kontakt", size=14))
s.append('</svg>')
open("elkedel-opstilling.svg","w").write("\n".join(s))

# ---------- 2: termokop ----------
s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 360" font-family="{FONT}">', '<rect width="520" height="360" fill="white"/>']
s.append(f'<line x1="40" y1="330" x2="480" y2="330" stroke="{INK}" stroke-width="2.5"/>')
outer = "M150,90 L170,330 L330,330 L350,90 Z"
inner = "M166,98 L184,316 L316,316 L334,98 Z"
s.append(f'<path d="{outer}" fill="#94a3b8" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>')
s.append(f'<clipPath id="c"><path d="{inner}"/></clipPath>')
s.append(f'<path d="{inner}" fill="#f8fafc"/>')
s.append('<rect x="150" y="150" width="200" height="180" fill="#bfdbfe" clip-path="url(#c)"/>')
s.append(f'<path d="M150,150 Q190,145 230,150 T350,150" fill="none" stroke="#3b82f6" stroke-width="1.5" clip-path="url(#c)"/>')
# isterninger (flyder: ca. 90 % under vandoverfladen)
for x,y,rot in [(196,132,-12),(256,136,9)]:
    s.append(f'<g transform="rotate({rot} {x+22} {y+22})"><rect x="{x}" y="{y}" width="44" height="44" rx="6" fill="#e0f7ff" fill-opacity="0.85" stroke="#0369a1" stroke-width="2"/>'
             f'<path d="M{x+8},{y+10} l12,0 M{x+8},{y+10} l0,12" stroke="white" stroke-width="3" stroke-linecap="round"/></g>')
s.append(f'<path d="M150,150 Q190,145 230,150 T350,150" fill="none" stroke="#3b82f6" stroke-width="1.2" stroke-dasharray="3 3" clip-path="url(#c)"/>')
s.append(f'<path d="{inner}" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>')
s.append(f'<line x1="146" y1="90" x2="354" y2="90" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
s.append(thermo(304, 30, 290))
s.append(lab(360, 50, "termometer")); s.append(lead(356, 56, 310, 72))
s.append(lab(40, 74, "2 isterninger")); s.append(lab(40, 93, "(tørret af)")); s.append(lead(110, 100, 200, 140))
s.append(lab(370, 220, "vand,")); s.append(lab(370, 239, "40–60 °C")); s.append(lead(366, 226, 318, 240))
s.append(lab(40, 260, "termokop")); s.append(lab(40, 279, "(dobbelt væg)")); s.append(lead(110, 266, 160, 250))
s.append('</svg>')
open("termokop-is.svg","w").write("\n".join(s))
