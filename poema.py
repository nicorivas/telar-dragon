"""Un poema doblado: la tira se abre n veces y cada giro es una de dos frases.
La segunda mitad es la primera al revés, con cada frase cambiada por su par."""
A = "Doblo la hoja por la mitad."
B = "Alguien la desdobla en otra mesa."
PAR = {A: B, B: A}
def abre(n):
    s = [A]
    for _ in range(n - 1):
        s = s + [A] + [PAR[x] for x in reversed(s)]
    return s
if __name__ == "__main__":
    import sys
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    for l in abre(n):
        print(l)
