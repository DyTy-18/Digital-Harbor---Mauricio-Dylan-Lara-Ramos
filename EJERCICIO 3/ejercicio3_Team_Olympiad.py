import sys
import os

def resolver():
    ruta = os.path.join("EJERCICIO 3", "entradas.txt")
    if os.path.exists(ruta):
        with open(ruta, "r") as f:
            datos = f.read().split()
    else:
        datos = sys.stdin.read().split()
    
    if not datos:
        return

    idx = 0
    while idx < len(datos):
        try:
            n = int(datos[idx])
            idx += 1
            
            habilidades = datos[idx : idx + n]
            idx += n

            prog = []
            mat = []
            pe = []

            for i in range(n):
                tipo = habilidades[i]
                posicion = i + 1
                if tipo == '1':
                    prog.append(posicion)
                elif tipo == '2':
                    mat.append(posicion)
                elif tipo == '3':
                    pe.append(posicion)

            w = min(len(prog), len(mat), len(pe))

            print(w)
            for j in range(w):
                print(f"{prog[j]} {mat[j]} {pe[j]}")
                
        except (ValueError, IndexError):
            break

if __name__ == "__main__":
    resolver()