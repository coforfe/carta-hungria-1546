"""Lectura palabra por palabra con la tabla v2 y recuento. Uso: python3 -I analisis/lectura.py ."""
import re, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(R / "analisis")); sys.dont_write_bytecode = True
from tabla_v2 import TABLA, DUDOSOS
PAL = {1: "pour non les faire partir sans quelque advantageux advertissement", 2: "bien pourra elle entendre l'anxieté en laquelle les bons serviteurs souvent icy se retreuvent"}
n = {1: 0, 2: 0, 3: 0}
for k, t in PAL.items():
    S = [s for l in (R / f"transcripcion/pasaje{k}_v1.txt").read_text(encoding="utf-8").splitlines() if re.match(r"\d\.\d\d ", l) for s in l.split()[1:]]
    i = 0
    for w in t.split():
        c = re.sub("[^a-z]", "", w.lower().translate(str.maketrans("vjé", "uie"))); y = "icy" == c
        if y: c = "icy"
        g, d = [], ""
        while len(d) < len(c) or (i < len(S) and TABLA[S[i].rstrip("?")] == ""):
            g.append(S[i]); d += TABLA[S[i].rstrip("?")]; i += 1
        malo = d != c; dud = any(s.endswith("?") or s in DUDOSOS for s in g); e = 3 if malo else 2 if dud else 1; n[e] += 1
        print(k, f"{w:<16}", " ".join(g), "" if e == 1 else ("  << sale «%s»" % d if malo else "  << signo dudoso o nulo"))
    assert i == len(S), (i, len(S))
T = sum(n.values()); print(f"\npalabras {T}: seguras {n[1]}, con un signo dudoso o nulo {n[2]}, con un descuido {n[3]}")
