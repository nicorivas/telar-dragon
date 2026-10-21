#!/usr/bin/env python3
"""Dragón de papel plegado: doblo una tira n veces, la abro y miro los giros. Compara con la fórmula y busca cruces."""
import sys

def plegar(n):
    """Giros tras n dobleces: se repite la tira, un giro en medio y la tira invertida y volteada."""
    g = []
    for _ in range(n):
        g = g + [1] + [-x for x in reversed(g)]
    return g

def formula(k):
    """Giro k (desde 1): mira el bit sobre el último 1 de k."""
    while k % 2 == 0:
        k //= 2
    return 1 if k % 4 == 1 else -1

def trazar(giros):
    x, y, dx, dy = 0, 0, 1, 0
    pts = [(x, y)]
    x, y = x + dx, y + dy
    pts.append((x, y))
    for t in giros:
        dx, dy = (-dy, dx) if t == 1 else (dy, -dx)
        x, y = x + dx, y + dy
        pts.append((x, y))
    return pts

def aristas_repetidas(pts):
    vistas, rep = set(), 0
    for a, b in zip(pts, pts[1:]):
        e = (min(a, b), max(a, b))
        rep += e in vistas
        vistas.add(e)
    return rep

def svg(n, ruta):
    pts = trazar(plegar(n))
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    x0, y0, W, H = min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)
    s = 900 / max(W, H)
    N = len(pts) - 1
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*s+40:.0f}" height="{H*s+40:.0f}"><rect width="100%" height="100%" fill="#f4efe6"/>']
    paso = max(1, N // 64)
    for i in range(0, N, paso):
        seg = pts[i:i + paso + 1]
        d = " ".join(f"{20+(p[0]-x0)*s:.1f},{20+(p[1]-y0)*s:.1f}" for p in seg)
        h = 20 + 280 * i / N
        out.append(f'<polyline fill="none" stroke="hsl({h:.0f},55%,38%)" stroke-width="1.2" stroke-linecap="round" points="{d}"/>')
    out.append("</svg>")
    open(ruta, "w").write("\n".join(out))

if __name__ == "__main__" and "--pagina" in sys.argv:
    import json, pathlib
    print(json.dumps({"titulo": "dragón", "subtitulo": "una tira de papel doblada n veces",
        "bloques": [{"lienzo": {"archivo": str(pathlib.Path(__file__).resolve().parent / "app.html"), "alto": "lleno"}}]}))
elif __name__ == "__main__":
    n = 14
    g = plegar(n)
    bad = [k + 1 for k, t in enumerate(g) if t != formula(k + 1)]
    pts = trazar(g)
    print(f"n={n} giros={len(g)} difieren de la fórmula={len(bad)} aristas repetidas={aristas_repetidas(pts)} puntos distintos={len(set(pts))}/{len(pts)}")
    for m in (4, 8, 12, 16):
        p = trazar(plegar(m))
        xs, ys = [q[0] for q in p], [q[1] for q in p]
        print(m, "ancho x alto", max(xs)-min(xs), max(ys)-min(ys), "área/pasos", round((max(xs)-min(xs))*(max(ys)-min(ys))/(len(p)-1), 3))
    svg(n, "dragon.svg")
