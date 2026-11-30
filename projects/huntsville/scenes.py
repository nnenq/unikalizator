"""3D hologram scenes: Huntsville 1974 ('Trojan Taco')."""
import sys, math
import numpy as np
import cairo
sys.path.insert(0, '/root/docengine')
from d3 import *

def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, k): return a + (b - a) * k
def seg(t, a, b): return max(0.0, min(1.0, (t - a) / (b - a))) if b > a else float(t >= a)
def u(t, d): return max(0.0, min(1.0, t / max(d, 0.1)))

def finish(ctx, t, cap=None, sub=None):
    s = ctx.get_target(); s.flush(); bloom(s, 0.85); s.mark_dirty()
    dust(ctx, t); scanlines(ctx, t)
    if cap:
        ctx.select_font_face('Bebas Neue'); ctx.set_font_size(58)
        w = ctx.text_extents(cap).x_advance; a = min(1.0, t / 0.6)
        ctx.move_to(90, 150); ctx.set_source_rgba(1, 1, 1, 0.95 * a); ctx.show_text(cap)
        ctx.rectangle(90, 168, w * min(1, t / 0.9), 4); ctx.set_source_rgba(*RED, 0.9 * a); ctx.fill()
        if sub:
            ctx.select_font_face('PT Mono'); ctx.set_font_size(24)
            ctx.move_to(92, 212); ctx.set_source_rgba(0.7, 0.85, 1, 0.85 * a); ctx.show_text(sub)

def vary(p):
    v = p.get('v', 0)
    return (v * 1.7) % 6.283 if v else 0.0, 1.0 + ((v * 0.37) % 0.4) if v else 1.0

def orbit(t, d, tgt, r0, r1, a0, a1, h0, h1, fov=50):
    k = ease(u(t, d)); a = lerp(a0, a1, k); r = lerp(r0, r1, k)
    tgt = np.array(tgt, float)
    return Cam(tgt + np.array([r * math.cos(a), r * math.sin(a), lerp(h0, h1, k)]), tgt, fov)

# --------------------------------------------------------------- the shield
def shield(cx=0.0, cy=0.0, cz=0.0, rot=0.0, books=1.0, people=True, outside=True):
    """Box of chalkboards 1.9 long x 1.0 wide x 1.85 high, books on outer faces."""
    ms, ln = [], []
    c, s = math.cos(rot), math.sin(rot)
    def P(x, y, z): return (cx + x * c - y * s, cy + x * s + y * c, cz + z)
    L2, W2, H = 0.95, 0.5, 1.85
    for (x0, y0, x1, y1) in ((-L2, -W2, L2, -W2), (-L2, W2, L2, W2), (-L2, -W2, -L2, W2), (L2, -W2, L2, W2)):
        v = [P(x0, y0, 0.15), P(x1, y1, 0.15), P(x1, y1, H), P(x0, y0, H)]
        ms.append(Mesh(v, [(0, 1, 2, 3)], col=CYAN, alpha=0.20, edge=0.9))
    # books: horizontal strata lines on outer faces
    segs = []
    nb = int(14 * books)
    for i in range(nb):
        z = 0.25 + i * (H - 0.3) / 14
        for (x0, y0, x1, y1, o) in ((-L2, -W2, L2, -W2, -0.06), (-L2, W2, L2, W2, 0.06)):
            segs.append((P(x0, y0 + o, z), P(x1, y1 + o, z)))
        for (x0, y0, x1, y1, o) in ((-L2, -W2, -L2, W2, -0.06), (L2, -W2, L2, W2, 0.06)):
            segs.append((P(x0 + o, y0, z), P(x1 + o, y1, z)))
    ln.append(Lines(segs, col=AMBER, edge=0.55))
    # gun ports
    gp = []
    for x in (-0.5, 0.4):
        for yy in (-W2 - 0.07, W2 + 0.07):
            a, b = P(x, yy, 1.35), P(x + 0.18, yy, 1.35); a2, b2 = P(x, yy, 1.45), P(x + 0.18, yy, 1.45)
            gp += [(a, b), (a2, b2), (a, a2), (b, b2)]
    ln.append(Lines(gp, col=RED, edge=1.0, glow=True))
    # wheels
    wl = []
    for x in (-0.8, 0.8):
        for y in (-0.45, 0.45):
            q = np.array(P(x, y, 0.08)); wl += ring(q, 0.08, 'y', 8)
    ln.append(Lines(wl, col=CYAN, edge=0.8))
    if people:
        for i, (x, y) in enumerate(((-0.6, -0.15), (0.0, 0.15), (0.6, -0.15))):
            ms += person(*P(x, y, 0), h=1.75, col=RED, alpha=0.55)
        for (x, y) in ((-0.3, 0.2), (0.3, -0.2), (-0.75, 0.25), (0.75, 0.2)):
            ms += person(*P(x, y, 0), h=1.6, col=BLUE, alpha=0.45)
    if outside:
        for (x, y) in ((-0.6, -0.95), (0.3, -0.95), (-0.6, 0.95), (0.3, 0.95), (-1.35, -0.25), (-1.35, 0.3), (1.35, -0.25), (1.35, 0.3)):
            ms += person(*P(x, y, 0), h=1.65, col=BLUE, alpha=0.30)
    return ms, ln

def s_taco(ctx, t, d, p):
    background(ctx)
    da, sc = vary(p)
    ph = p.get('phase', 'labels')
    cam = orbit(t, d, (0, 0, 0.9), 11.0 * sc, 9.0 * sc, -2.3 + da, -1.5 + da, 5.0, 3.8, fov=46)
    ground_grid(ctx, cam, size=20, step=1, a=0.16)
    k = ease(seg(t, 0.2, d * 0.6)) if ph == 'build' else 1.0
    ms, ln = shield(books=k, people=(ph != 'build' or t > d * 0.6), outside=(ph == 'labels'))
    render(ctx, cam, ms); render_lines(ctx, cam, ln)
    if ph == 'labels':
        a1 = ease(seg(t, 0.6, 1.2)); a2 = ease(seg(t, 1.4, 2.0)); a3 = ease(seg(t, 2.2, 2.8)); a4 = ease(seg(t, 3.0, 3.6))
        label3d(ctx, cam, (0.95, -0.55, 1.85), 'CHALKBOARDS ~6 x 6 FT', col=CYAN, a=a1)
        label3d(ctx, cam, (-0.95, -0.6, 1.2), '~700 LB OF LAW BOOKS', col=AMBER, a=a2)
        label3d(ctx, cam, (0.0, 0.0, 2.1), '3 CONVICTS + 4 HOSTAGES INSIDE', col=RED, a=a3)
        label3d(ctx, cam, (0.3, -1.0, 1.7), '8 HOSTAGES OUTSIDE', col=BLUE, a=a4)
    finish(ctx, t, p.get('cap'), p.get('sub'))

# --------------------------------------------------------------- the walls / ramp
RAMP = [(0, 0, 9.0), (8, 0, 7.0), (8, 4, 5.0), (0, 4, 3.0), (0, 8, 1.0), (8, 8, 0.0)]
def ramp_point(k):
    n = len(RAMP) - 1; i = min(n - 1e-6, k * n); j = int(i); f = i - j
    a, b = np.array(RAMP[j], float), np.array(RAMP[j + 1], float)
    return a + (b - a) * f, math.atan2(b[1] - a[1], b[0] - a[0])

def walls_scene(hl=True):
    ms, ln = [], []
    for (x, y, w, dd) in ((-40, -30, 90, 1.5), (-40, 40, 90, 1.5), (-40, -30, 1.5, 70), (48.5, -30, 1.5, 70)):
        ms.append(box(x, y, 0, w, dd, 9, col=RED, alpha=0.10))
    for x, y in ((-41, -31), (48, -31), (-41, 39), (48, 39)):
        ms.append(box(x, y, 0, 3, 3, 13, col=RED, alpha=0.2))
    for (x, y, w, dd, h) in ((-34, -24, 26, 14, 10), (-34, 20, 30, 14, 10), (14, 22, 28, 12, 8), (22, -24, 22, 12, 8)):
        b = building(x, y, w, dd, h, floors=3); ms.append(b[0]); ln.append(b[1])
    eb = building(-6, -8, 14, 10, 12, floors=3, col=AMBER if hl else BLUE, alpha=0.25 if hl else 0.14)
    ms.append(eb[0]); ln.append(eb[1])
    return ms, ln

def s_walls(ctx, t, d, p):
    background(ctx)
    da, sc = vary(p)
    cam = orbit(t, d, (5, 5, 3), 120 * sc, 90 * sc, -2.4 + da, -1.7 + da, 75, 55, fov=50)
    ground_grid(ctx, cam, size=150, step=10, a=0.12)
    ms, ln = walls_scene()
    render(ctx, cam, ms); render_lines(ctx, cam, ln)
    a = ease(seg(t, 0.8, 1.5))
    label3d(ctx, cam, (1, -3, 12), p.get('hl', 'EDUCATION BUILDING · LIBRARY, 3RD FLOOR'), col=AMBER, a=a)
    label3d(ctx, cam, (-40, 40, 13), 'THE WALLS', col=RED, a=ease(seg(t, 1.6, 2.2)), size=26)
    finish(ctx, t, p.get('cap'), p.get('sub'))

def ramp_model():
    ms, ln = [], []
    for j in range(len(RAMP) - 1):
        a, b = np.array(RAMP[j], float), np.array(RAMP[j + 1], float)
        dvec = b - a; L = np.linalg.norm(dvec[:2]); n = np.array([-dvec[1], dvec[0], 0]) / max(L, 1e-6) * 1.4
        v = [a - n, b - n, b + n, a + n]
        ms.append(Mesh(v, [(0, 1, 2, 3)], col=BLUE, alpha=0.16, edge=0.7))
        ln.append(Lines([(tuple(a + n + np.array([0, 0, 1.0])), tuple(b + n + np.array([0, 0, 1.0]))), (tuple(a - n + np.array([0, 0, 1.0])), tuple(b - n + np.array([0, 0, 1.0])))], col=CYAN, edge=0.5))
    
    car = box(16, 6.5, 0, 4.5, 2.0, 1.9, col=AMBER, alpha=0.35)
    ms.append(car)
    return ms, ln

def s_ramp(ctx, t, d, p):
    background(ctx)
    da, sc = vary(p)
    ph = p.get('phase', 'plan')
    cam = orbit(t, d, (8, 5, 2.5), 22 * sc, 17 * sc, -2.2 + da, -1.6 + da, 12, 9, fov=50)
    ground_grid(ctx, cam, size=60, step=2, a=0.14)
    ms, ln = ramp_model()
    if ph == 'plan':
        k = ease(seg(t, 0.4, d - 0.6)) * 1.0
        pos, ang = ramp_point(k)
        path = [(tuple(np.array(RAMP[i]) + [0, 0, 0.1]), tuple(np.array(RAMP[i + 1]) + [0, 0, 0.1])) for i in range(len(RAMP) - 1)] + [((8, 8, 0.1), (16, 7.5, 0.1))]
        ln.append(Lines(path, col=AMBER, edge=0.8, glow=True))
        lbl = ('ARMORED CAR', (18, 7.5, 2.2), AMBER)
    else:
        k = 0.8 * ease(seg(t, 0.0, d * 0.35))
        pos, ang = ramp_point(k)
        hk = ease(seg(t, d * 0.35, d * 0.55))
        hoses = []
        for src in ((pos[0] - 9, pos[1] + 3, pos[2] + 1.5), (pos[0] + 7, pos[1] - 4, pos[2] + 2), (pos[0] + 1, pos[1] + 8, pos[2] + 1)):
            sp = np.array(src); tp = np.array(pos) + [0, 0, 1.0]
            hoses.append((tuple(sp), tuple(sp + (tp - sp) * hk)))
        ln.append(Lines(hoses, col=CYAN, edge=1.0, glow=True, width=3))
        lbl = ('LAST TURN · FIRE HOSES', (pos[0], pos[1], pos[2] + 3.2), RED)
    sm, sl = shield(pos[0], pos[1], pos[2], ang, people=False, outside=True)
    render(ctx, cam, ms + sm); render_lines(ctx, cam, ln + sl)
    label3d(ctx, cam, (0, 0, 10.5), '3RD FLOOR · LIBRARY', col=CYAN, a=ease(seg(t, 0.3, 0.9)), size=24)
    label3d(ctx, cam, lbl[1], lbl[0], col=lbl[2], a=ease(seg(t, 1.0, 1.6)))
    finish(ctx, t, p.get('cap'), p.get('sub'))
