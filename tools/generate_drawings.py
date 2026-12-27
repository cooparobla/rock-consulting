import sys, math
OUT = sys.argv[1]
INK = "#1f2d33"; PAPER = "#fbf9f4"; ACC = "#a8502a"; SOFT = "#8a979b"
W, H = 800, 560

class D:
    def __init__(s): s.e = []
    def line(s, x1, y1, x2, y2, w=1.4, c=INK, dash=None, op=1):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        s.e.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" opacity="{op}"{d}/>')
    def rect(s, x, y, w, h, sw=1.4, c=INK, fill="none", rx=0):
        s.e.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{c}" stroke-width="{sw}"/>')
    def poly(s, pts, sw=1.4, c=INK, fill="none", close=True):
        p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        tag = "polygon" if close else "polyline"
        s.e.append(f'<{tag} points="{p}" fill="{fill}" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round"/>')
    def path(s, d, sw=1, c=INK, fill="none"):
        s.e.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{sw}"/>')
    def circ(s, x, y, r, sw=1, c=INK, fill="none"):
        s.e.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{sw}"/>')
    def text(s, x, y, t, size=10, c=INK, anchor="middle", rot=None, ls=1.2):
        r = f' transform="rotate({rot} {x} {y})"' if rot is not None else ''
        s.e.append(f'<text x="{x}" y="{y}" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="{size}" letter-spacing="{ls}" fill="{c}" text-anchor="{anchor}"{r}>{t}</text>')
    def hdim(s, x1, x2, y, label):
        s.line(x1, y, x2, y, 0.8, ACC)
        for x in (x1, x2):
            s.line(x, y-7, x, y+7, 0.8, ACC); s.line(x-4, y+4, x+4, y-4, 1.2, ACC)
        s.text((x1+x2)/2, y-6, label, 10, ACC)
    def vdim(s, x, y1, y2, label):
        s.line(x, y1, x, y2, 0.8, ACC)
        for y in (y1, y2):
            s.line(x-7, y, x+7, y, 0.8, ACC); s.line(x-4, y+4, x+4, y-4, 1.2, ACC)
        s.text(x-6, (y1+y2)/2, label, 10, ACC, rot=-90)
    def conifer(s, x, base, h, c=SOFT):
        s.line(x, base, x, base-h, 1, c)
        n = 5
        for i in range(n):
            top = base - h + i*h*0.16
            half = h*0.09 + i*h*0.045
            bot = top + h*0.24
            s.poly([(x-half, bot), (x, top), (x+half, bot)], 1, c, close=False)
    def ground(s, x1, y1, x2, y2):
        s.line(x1, y1, x2, y2, 2.4)
        n = int((x2-x1)/14)
        for i in range(n):
            x = x1 + i*14 + 6; y = y1 + (y2-y1)*(x-x1)/(x2-x1)
            s.line(x, y+2, x-8, y+11, 0.7, SOFT)
    def save(s, name, title):
        body = "\n".join(s.e)
        open(f"{OUT}/{name}", "w").write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{title}">\n'
            f'{body}\n</svg>\n')

# ---------- 1. House elevation ----------
d = D(); G = 440
d.conifer(95, G, 250); d.conifer(140, G, 170)
d.ground(40, G, 760, G)
d.poly([(180, G), (180, 222), (520, 182), (520, G)], 2, fill=PAPER)
d.poly([(155, 219), (545, 173), (545, 163), (155, 209)], 1.6, fill=PAPER)     # shed roof
for y in range(236, 330, 9):                                                  # upper cladding
    d.line(181, y, 519, y, 0.4, SOFT)
d.line(180, 330, 520, 330, 1)
d.rect(520, 320, 160, 120, 2, fill=PAPER); d.rect(508, 310, 186, 10, 1.6, fill=PAPER)  # wing
x = 532
while x < 680: d.line(x, 321, x, 439, 0.4, SOFT); x += 12
def window(x, y, w, h, vs=(), hs=()):
    d.rect(x, y, w, h, 1.6, fill=PAPER); d.rect(x+4, y+4, w-8, h-8, 0.7)
    for v in vs: d.line(x+v, y, x+v, y+h, 1.2)
    for hh in hs: d.line(x, y+hh, x+w, y+hh, 1.2)
window(205, 250, 100, 62, vs=(50,)); window(345, 236, 150, 78, vs=(50, 100), hs=(22,))
window(310, 348, 185, 78, vs=(62, 123))
d.rect(222, 348, 52, 92, 1.6, fill=PAPER); d.rect(230, 358, 14, 60, 0.7); d.circ(266, 396, 2)
d.rect(196, 432, 104, 8, 1, fill=PAPER)                                       # step
d.rect(545, 352, 112, 88, 1.6, fill=PAPER)
for y in range(370, 440, 18): d.line(545, y, 657, y, 0.7)
for y, t in ((182, "T.O. ROOF"), (330, "UPPER FLOOR"), (G, "MAIN FLOOR")):
    d.line(690, y, 770, y, 0.7, ACC, dash="8 3 2 3"); d.text(770, y-5, t, 9, ACC, "end")
d.hdim(180, 520, 486, "10 400"); d.hdim(520, 680, 486, "4 900"); d.hdim(180, 680, 516, "15 300")
d.text(60, 60, "SOUTH ELEVATION", 13, INK, "start", ls=2.5); d.text(60, 78, "SCALE 1:100", 9, SOFT, "start")
d.save("elevation-house.svg", "Sample drawing: south elevation of a two-storey house with a shed roof")

# ---------- 2. Tower elevation ----------
d = D(); G = 500
d.poly([(60, G), (60, 400), (150, 400), (150, 350), (215, 350), (215, G)], 0.9, SOFT, close=False)
d.poly([(660, G), (660, 440), (740, 440), (740, G)], 0.9, SOFT, close=False)
d.ground(40, G, 760, G)
TX1, TX2, TOP, POD = 300, 500, 80, 416
d.rect(250, POD, 300, G-POD, 2, fill=PAPER)                                   # podium
d.line(250, 458, 550, 458, 1)
x = 262
while x < 550: d.line(x, 459, x, G, 0.7); d.line(x, POD+6, x, 452, 0.4, SOFT); x += 24
d.rect(240, 452, 320, 6, 1, fill=PAPER)                                       # canopy
d.rect(TX1, TOP, TX2-TX1, POD-TOP, 2, fill=PAPER)
d.rect(350, 58, 100, 22, 1.4, fill=PAPER); d.line(400, 58, 400, 28, 1)
FL = 14; n = (POD-TOP)//FL
for i in range(1, n):
    y = TOP + i*FL
    d.line(TX1, y, TX2, y, 0.6)
for x in range(TX1+25, TX2, 25):
    d.line(x, TOP, x, POD, 0.4, SOFT)
d.rect(385, TOP, 30, POD-TOP, 0.9, fill=PAPER)                                # core strip
for i in range(n):
    y = TOP + i*FL
    if i % 2 == 0: d.rect(288, y+5, 12, 9, 0.9, fill=PAPER)
    else: d.rect(500, y+5, 12, 9, 0.9, fill=PAPER)
for lvl in (5, 10, 15, 20):
    y = POD - (lvl-2)*FL
    d.line(520, y, 640, y, 0.7, ACC, dash="8 3 2 3"); d.text(640, y-5, f"LEVEL {lvl:02d}", 9, ACC, "end")
d.line(520, TOP, 640, TOP, 0.7, ACC, dash="8 3 2 3"); d.text(640, TOP-5, "T.O. PARAPET", 9, ACC, "end")
d.vdim(232, TOP, G, "78 600"); d.hdim(250, 550, 536, "36 000")
d.text(60, 60, "EAST ELEVATION", 13, INK, "start", ls=2.5); d.text(60, 78, "SCALE 1:400", 9, SOFT, "start")
d.save("elevation-tower.svg", "Sample drawing: east elevation of a residential tower on a two-storey podium")

# ---------- 3. Floor plan ----------
d = D()
X1, Y1, X2, Y2 = 140, 100, 660, 450
d.rect(X1, Y1, X2-X1, Y2-Y1, 8, fill=PAPER)
iw = 5
d.line(420, Y1, 420, Y2, iw); d.line(420, 235, X2, 235, iw); d.line(420, 325, X2, 325, iw); d.line(540, 235, 540, 325, iw)
def gap(x1, y1, x2, y2, w=10): d.line(x1, y1, x2, y2, w, PAPER)
def win(x1, y1, x2, y2):
    gap(x1, y1, x2, y2)
    if y1 == y2:
        for o in (-4, 0, 4): d.line(x1, y1+o, x2, y2+o, 0.8)
        d.line(x1, y1-4, x1, y1+4, 0.8); d.line(x2, y1-4, x2, y1+4, 0.8)
    else:
        for o in (-4, 0, 4): d.line(x1+o, y1, x2+o, y2, 0.8)
        d.line(x1-4, y1, x1+4, y1, 0.8); d.line(x1-4, y2, x1+4, y2, 0.8)
win(X1, 200, X1, 350); win(200, Y1, 340, Y1); win(490, Y1, 610, Y1); win(490, Y2, 610, Y2); win(X2, 262, X2, 298); win(170, Y2, 270, Y2)
gap(300, Y2, 340, Y2); d.line(300, Y2, 300, 410, 1.4); d.path("M300 410 A40 40 0 0 1 340 450", 0.7)
gap(440, 235, 476, 235, 7); d.line(440, 235, 440, 199, 1.4); d.path("M440 199 A36 36 0 0 1 476 235", 0.7)
gap(440, 325, 476, 325, 7); d.line(440, 325, 440, 361, 1.4); d.path("M440 361 A36 36 0 0 0 476 325", 0.7)
gap(540, 262, 540, 298, 7); d.line(540, 262, 504, 262, 1.4); d.path("M504 262 A36 36 0 0 0 540 298", 0.7)
gap(420, 245, 420, 315, 7)
d.poly([(148, 108), (412, 108), (412, 200), (384, 200), (384, 136), (148, 136)], 1)   # counters
d.rect(252, 112, 40, 20, 0.8, rx=3); d.rect(340, 112, 30, 20, 0.8)
for cx in (348, 362): d.circ(cx, 122, 4, 0.6)
d.rect(215, 178, 120, 38, 1)                                                  # island
d.rect(185, 290, 150, 60, 1, rx=4)                                            # dining table
for cx in (215, 260, 305):
    d.rect(cx-12, 272, 24, 12, 0.7, rx=2); d.rect(cx-12, 356, 24, 12, 0.7, rx=2)
d.rect(566, 112, 78, 104, 1, rx=3); d.line(566, 138, 644, 138, 0.7)
d.rect(566, 338, 78, 98, 1, rx=3); d.line(566, 412, 644, 412, 0.7)
d.rect(600, 243, 52, 74, 1, rx=8); d.rect(548, 243, 34, 16, 0.8, rx=2)
s = d; s.e.append(f'<ellipse cx="566" cy="306" rx="8" ry="10" fill="none" stroke="{INK}" stroke-width="0.8"/>')
for x, y, t, sz in ((270, 245, "LIVING / DINING", 11), (280, 160, "KITCHEN", 10), (490, 165, "BED 1", 11), (490, 400, "BED 2", 11), (470, 300, "HALL", 9), (372, 420, "ENTRY", 9)):
    d.text(x, y, t, sz)
d.hdim(X1, 420, 66, "6 900"); d.hdim(420, X2, 66, "5 900"); d.vdim(104, Y1, Y2, "8 800"); d.hdim(X1, X2, 500, "12 800")
d.circ(725, 470, 20, 0.9, ACC); d.poly([(725, 446), (717, 478), (725, 470), (733, 478)], 0.9, ACC, ACC); d.text(725, 440, "N", 10, ACC)
d.text(60, 40, "MAIN FLOOR PLAN", 13, INK, "start", ls=2.5)
d.text(740, 40, "SCALE 1:100", 9, SOFT, "end")
d.save("plan-floor.svg", "Sample drawing: main floor plan of a two-bedroom house")

# ---------- 4. Outbuilding ----------
d = D()
gy = lambda x: 432 + (x-40)*40/720
d.conifer(110, gy(110), 290); d.conifer(170, gy(170), 200); d.conifer(60, gy(60), 150)
d.ground(40, gy(40), 760, gy(760))
for px in (290, 400, 510, 606):
    d.rect(px-7, 430, 14, gy(px)-430, 1, fill=PAPER)
# lean-to
d.poly([(520, 332), (628, 362), (628, 370), (520, 340)], 1.4, fill=PAPER)
d.line(606, 364, 606, 430, 2); d.line(520, 430, 612, 430, 1.6)
for r in range(4):
    for c in range(6 - (r > 1)):
        d.circ(534 + c*12 + (r % 2)*6, 422 - r*11, 5.5, 0.7, SOFT)
d.poly([(280, 430), (280, 305), (400, 215), (520, 305), (520, 430)], 2, fill=PAPER)
x = 292
while x < 520:
    top = 305 - (120 - abs(x-400))*0.75 if abs(x-400) < 120 else 305
    d.line(x, max(top, 216)+2, x, 429, 0.4, SOFT); x += 12
d.poly([(252, 314), (400, 203), (548, 314), (548, 324), (400, 215), (252, 324)], 1.6, fill=PAPER)
d.rect(350, 336, 100, 94, 1.6, fill=PAPER); d.line(400, 336, 400, 430, 1.2)
d.line(350, 336, 400, 430, 0.6); d.line(400, 336, 350, 430, 0.6); d.line(400, 336, 450, 430, 0.6); d.line(450, 336, 400, 430, 0.6)
d.rect(298, 346, 36, 40, 1.4, fill=PAPER); d.line(316, 346, 316, 386, 0.8); d.line(298, 366, 334, 366, 0.8)
d.rect(466, 346, 36, 40, 1.4, fill=PAPER); d.line(484, 346, 484, 386, 0.8); d.line(466, 366, 502, 366, 0.8)
d.rect(385, 256, 30, 30, 1.4, fill=PAPER); d.line(400, 256, 400, 286, 0.8); d.line(385, 271, 415, 271, 0.8)
d.rect(340, 430, 120, 6, 1, fill=PAPER)
for y, t in ((215, "RIDGE"), (305, "T.O. PLATE"), (430, "FLOOR")):
    d.line(640, y, 765, y, 0.7, ACC, dash="8 3 2 3"); d.text(765, y-5, t, 9, ACC, "end")
d.hdim(280, 520, 506, "6 100"); d.hdim(520, 606, 506, "2 200"); d.vdim(228, 215, 430, "5 500")
d.text(60, 60, "WORKSHOP — FRONT ELEVATION", 13, INK, "start", ls=2.5); d.text(60, 78, "SCALE 1:50", 9, SOFT, "start")
d.save("elevation-outbuilding.svg", "Sample drawing: front elevation of a small gabled workshop with a lean-to woodshed on a sloping rural lot")

# ---------- 5. Wall section detail ----------
import random
random.seed(7)
d = D()
def lumber(x, y, w, h):
    d.rect(x, y, w, h, 1.4, fill=PAPER); d.line(x, y, x+w, y+h, 0.6); d.line(x+w, y, x, y+h, 0.6)
# grade
d.ground(110, 478, 320, 478)
# foundation wall
d.poly([(320, 432), (410, 432), (410, 536), (320, 536)], 1.8, fill=PAPER, close=False)
for _ in range(70):
    x = random.uniform(326, 404); y = random.uniform(438, 530)
    if random.random() < 0.3: d.poly([(x, y), (x+5, y+1), (x+2, y+5)], 0.6, SOFT)
    else: d.circ(x, y, 0.8, 0.5, SOFT, SOFT)
d.path("M306 536 L350 536 L358 526 L370 546 L378 536 L424 536", 1)          # break line
# sill plate, rim, joist, subfloor
lumber(330, 420, 70, 12)
lumber(330, 340, 15, 80)
d.poly([(650, 340), (345, 340), (345, 420), (650, 420)], 1.4, fill=PAPER, close=False)
d.rect(330, 330, 320, 10, 1.4, fill=PAPER)
d.path("M650 318 L650 366 L640 374 L660 386 L650 394 L650 432", 1)          # break line
# wall above
lumber(330, 318, 70, 12)
d.line(330, 70, 330, 318, 1.4); d.line(400, 70, 400, 318, 1.4)
p = "M334 78"; y = 78; s_ = 1
while y < 306:
    p += f" C{365} {y-10 if s_>0 else y+22}, {365} {y+22 if s_>0 else y-10}, {396 if s_>0 else 334} {y+12}"; y += 12; s_ = -s_
d.path(p, 0.8, SOFT)
d.rect(400, 70, 8, 260, 1, fill=PAPER)                                        # gwb
d.rect(322, 70, 8, 362, 1, fill=PAPER)                                        # sheathing
d.line(321, 70, 321, 432, 0.8, ACC, dash="6 3")                               # wrb
for y in range(110, 420, 100): d.rect(312, y, 9, 34, 0.8, fill=PAPER)         # strapping
d.rect(300, 70, 12, 352, 1.4, fill=PAPER)
for y in range(96, 420, 26): d.line(300, y, 312, y, 0.7)
d.poly([(322, 418), (322, 428), (294, 434)], 1.4, ACC, close=False)           # flashing
d.path("M290 70 L318 70 L326 60 L338 80 L346 70 L420 70", 1)                 # break line top
def note(tx, ty, px, py, t, side):
    ex = tx + (6 if side == "L" else -6)
    d.line(ex, ty-3, px, py, 0.7, INK); d.circ(px, py, 1.8, 0.7, INK, INK)
    d.text(tx, ty, t, 9.5, INK, "end" if side == "L" else "start", ls=1)
note(250, 124, 306, 124, "FIBRE-CEMENT CLADDING", "L")
note(250, 164, 316, 150, "19 RAINSCREEN CAVITY", "L")
note(250, 204, 321, 204, "WEATHER BARRIER", "L")
note(250, 244, 326, 244, "13 SHEATHING", "L")
note(250, 420, 304, 431, "THROUGH-WALL FLASHING", "L")
note(250, 466, 290, 476, "FINISHED GRADE", "L")
note(470, 124, 366, 124, "38x140 STUDS @ 400 O.C.", "R")
note(470, 164, 372, 170, "BATT INSULATION", "R")
note(470, 204, 404, 204, "VAPOUR BARRIER + 13 GWB", "R")
note(470, 300, 440, 334, "19 T&amp;G SUBFLOOR", "R")
note(700 - 40, 470, 560, 400, "FLOOR JOISTS", "R")
note(470, 470, 380, 426, "SILL PLATE ON GASKET", "R")
note(470, 510, 392, 500, "200 CONCRETE FOUNDATION WALL", "R")
d.text(60, 40, "DETAIL 3 — WALL AT FOUNDATION", 13, INK, "start", ls=2.5); d.text(60, 58, "SCALE 1:10", 9, SOFT, "start")
d.save("detail-wall.svg", "Sample drawing: section detail of a wood-frame rainscreen wall where it meets a concrete foundation")
