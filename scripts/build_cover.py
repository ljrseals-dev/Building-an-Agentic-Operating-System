#!/usr/bin/env python3
"""Build the KDP covers: ebook cover (1600x2560) and full-wrap paperback cover sized to the interior page count.
Usage: build_cover.py [paper]   paper = white (default, 0.002252 in/page) | cream (0.0025 in/page)"""
import re, sys, subprocess, textwrap, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
paper = sys.argv[1] if len(sys.argv) > 1 else "white"
pages = int(re.search(r"Pages:\s+(\d+)", subprocess.check_output(["pdfinfo", str(R/"build/interior.pdf")], text=True)).group(1))
ppi = {"white": 0.002252, "cream": 0.0025}[paper]
DPI, TW, TH, BLEED = 300, 6.0, 9.0, 0.125
spine_in = pages * ppi
W_in = BLEED*2 + TW*2 + spine_in; H_in = TH + BLEED*2
W, H = round(W_in*DPI), round(H_in*DPI); sp = spine_in*DPI; bl = BLEED*DPI; tw = TW*DPI
src = (R/"cover/cover.svg").read_text()
# --- print front: same artwork, 144 px shorter so it fits a 6x9 trim
VH = 2416
inner = re.search(r"<svg[^>]*>(.*)</svg>", src, re.S).group(1)
defs = re.search(r"<defs>.*?</defs>", inner, re.S).group(0)
rest = inner.replace(defs, "")
rest = rest.replace('height="2560"', f'height="{VH}"')
a, b = rest.split("<!-- kernel emblem", 1)
emb, ttl = b.split("<!-- title block -->", 1)
tt, au = ttl.split("<!-- authors -->", 1)
front = f'{defs}{a}<g transform="translate(0,-90)"><!-- kernel emblem{emb}</g><g transform="translate(0,-120)">{tt}</g><g transform="translate(0,-144)">{au}</g>'
fx = bl + tw + sp
back_x0 = bl + 150
lines = lambda s, n: textwrap.wrap(s, n)
def para(txt, y, size=46, fill="#C9D4EE", n=50, lh=1.45):
    out = []
    for ln in lines(txt, n): out.append(f'<text x="{back_x0}" y="{y}" font-size="{size}" fill="{fill}">{ln}</text>'); y += size*lh
    return "".join(out), y + size*0.7
b1, y = para("Most agent projects fail for the same reason most software projects fail: nobody defined what “working” means before they started building.", 640, 50, "#F4F7FF", 46)
b2, y = para("This book is built around a single artifact: the agentic operating system kernel agentic-os-v1. It is not a framework or a product. It is a specification that turns agent development from craft into engineering.", y, 44, "#C9D4EE", 50)
b3, y = para("An agent without a named owner, a versioned prompt, a runnable eval suite, and a recorded pass rate is a draft, not a system.", y, 44, "#F5B544", 50)
inside = ["Ten invariants that may not be traded away", "Four layers: prompt, tools, harness, evaluator", "Research, analysis and assistance processes", "Contracts, escalation and a code-enforced approval gate", "Agent memory as an attack surface"]
ins = f'<text x="{back_x0}" y="{y+20}" font-size="30" letter-spacing="7" fill="#3DD6C6">INSIDE</text>'; yy = y + 80
for i in inside: ins += f'<text x="{back_x0}" y="{yy}" font-size="42" fill="#F4F7FF">•  {i}</text>'; yy += 64
byline = f'<text x="{back_x0}" y="{H-bl-150}" font-size="34" letter-spacing="6" fill="#8FA3C8">LEWIS JAMES SEALS JR  ·  LAILA STAR SEALS</text><text x="{back_x0}" y="{H-bl-98}" font-size="28" letter-spacing="5" fill="#8FA3C8">A FATHER–DAUGHTER COLLABORATION</text>'
cx = bl + tw + sp/2
spine_txt = (f'<g transform="translate({cx+16},{bl+120}) rotate(90)" font-family="Inter, sans-serif" fill="#F4F7FF">'
  f'<text x="0" y="0" font-size="50" font-weight="700" letter-spacing="1">Building an Agentic Operating System</text>'
  f'<text x="{tw*1.25:.0f}" y="0" font-size="34" letter-spacing="5" fill="#C9D4EE">SEALS</text></g>')
spine_mark = f'<rect x="{cx-22}" y="{H-bl-130}" width="44" height="44" rx="8" fill="#F5B544"/><path d="M{cx-12} {H-bl-106} l8 10 l16 -18" stroke="#0A1020" stroke-width="6" fill="none" stroke-linecap="round"/>'
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W_in:.4f}in" height="{H_in:.4f}in" viewBox="0 0 {W} {H}">
<defs><pattern id="g" width="120" height="120" patternUnits="userSpaceOnUse"><path d="M120 0H0V120" fill="none" stroke="#9FB3D9" stroke-opacity=".07" stroke-width="3"/></pattern></defs>
<rect width="{W}" height="{H}" fill="#0A1020"/><rect width="{W}" height="{H}" fill="url(#g)"/>
<rect x="{bl+tw}" width="{sp}" height="{H}" fill="#0E1730"/>
<g font-family="Inter, sans-serif">
<text x="{back_x0}" y="{bl+190}" font-size="30" letter-spacing="8" fill="#8FA3C8">AGENTIC-OS-V1.0  ·  KERNEL SPECIFICATION</text>
<text x="{back_x0}" y="{bl+330}" font-size="76" font-weight="700" fill="#F4F7FF">Ship agents reliable</text><text x="{back_x0}" y="{bl+420}" font-size="76" font-weight="700" fill="#F4F7FF">enough to trust.</text>
<rect x="{back_x0}" y="{bl+455}" width="130" height="9" fill="#F5B544"/>
{b1}{b2}{b3}{ins}{byline}</g>
<g font-family="Inter, sans-serif">{spine_txt}</g>{spine_mark}
<svg x="{fx}" y="0" width="{W-fx:.2f}" height="{H}" viewBox="0 0 1600 {VH}" preserveAspectRatio="xMidYMid slice">{front}</svg>
</svg>'''
out = R/"cover"; (out/"cover-print-wrap.svg").write_text(svg)
subprocess.check_call(["rsvg-convert", "-w", str(W), "-h", str(H), str(out/"cover-print-wrap.svg"), "-o", str(out/"cover-print-wrap.png")])
subprocess.check_call(["rsvg-convert", "-f", "pdf", str(out/"cover-print-wrap.svg"), "-o", str(out/"cover-print-wrap.pdf")])
subprocess.check_call(["rsvg-convert", "-w", "1600", str(out/"cover.svg"), "-o", str(out/"cover.png")])
subprocess.check_call(["rsvg-convert", "-w", "800", str(out/"cover.svg"), "-o", str(out/"cover-800.png")])
print(f"pages={pages} paper={paper} spine={spine_in:.4f}in  wrap={W_in:.4f}x{H_in:.4f}in ({W}x{H}px)")
open(R/"build/cover-spec.txt","w").write(f"pages={pages}\npaper={paper}\nspine_in={spine_in:.4f}\nwrap_in={W_in:.4f}x{H_in:.4f}\n")
