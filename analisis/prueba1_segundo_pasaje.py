"""Prueba 1: ¿la tabla v1, sacada del primer pasaje, da en el segundo lo que dice el descifrado del margen?
Uso: python3 -I analisis/prueba1_segundo_pasaje.py .        Semilla 20450001
Escrito antes de copiar el segundo pasaje (solo se había visto la hoja entera en pequeño).
Medida: letras iguales, en orden, entre lo que da la tabla y el descifrado de la época (alineación de edición), dividido por el número de signos. Un signo sin valor cuenta como fallo.
u = v, i = j = y. Se exige: al menos 0,80, y más que las 1.000 tablas con los valores barajados."""
import random, re, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(R / "analisis")); sys.dont_write_bytecode = True
from tabla_v1 import TABLA
def signos(f): return [s.rstrip("?") for l in f.read_text(encoding="utf-8").splitlines() if re.match(r"\d\.\d\d ", l) for s in l.split()[1:]]
def claro(f):
    t = " ".join(l for l in f.read_text(encoding="utf-8").splitlines() if not l.startswith("#")).lower()
    return re.sub("[^a-z]", "", t.translate(str.maketrans("vjyéèç", "uiieec")))
def iguales(a, b):
    ant = [0] * (len(b) + 1)
    for x in a:
        act = [0]
        for j, y in enumerate(b): act.append(max(ant[j] + (x == y), ant[j + 1], act[j]))
        ant = act
    return ant[-1]
if __name__ == "__main__":
    S, C = signos(R / "transcripcion/pasaje2_v1.txt"), claro(R / "transcripcion/descifrado_margen_2.txt")
    nota = lambda T: iguales([T.get(s, "?") for s in S], C) / len(S)
    v, rng, k = nota(TABLA), random.Random(20450001), sorted(TABLA)
    b = []
    for _ in range(1000):
        w = [TABLA[x] for x in k]; rng.shuffle(w); b.append(nota(dict(zip(k, w))))
    print(f"signos {len(S)}; con valor {sum(s in TABLA for s in S)}; letras del margen {len(C)}")
    print("tabla v1:", "".join(TABLA.get(s, "?") for s in S)); print("margen:  ", C)
    print(f"acuerdo {v:.3f} (exigido 0,80); máximo de 1.000 barajadas {max(b):.3f}; media {sum(b)/1000:.3f}")
    print("SE CUMPLE" if v >= .8 and v > max(b) else "NO SE CUMPLE")
