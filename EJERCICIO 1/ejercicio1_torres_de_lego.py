import sys
import os

def resolver():
    ruta_archivo = os.path.join("EJERCICIO 1", "entradas.txt")
    
    if os.path.exists(ruta_archivo):
        with open(ruta_archivo, "r") as f:
            datos = f.read().split()
    else:
        datos = sys.stdin.read().split()
    # -------------------------------

    if not datos:
        return

    idx = 0
    while idx < len(datos):
        try:
            n = int(datos[idx])
            e = int(datos[idx + 1])
            idx += 2
            
            # Alturas de las torres
            h = list(map(int, datos[idx : idx + n]))
            idx += n

            energia_total = 0
            es_posible = True

            for i in range(1, n):
                if h[i] > h[i-1]:
                    sobrante = h[i] - h[i-1]
                    energia_total += sobrante
                    h[i] = h[i-1]
                    
                    if energia_total > e:
                        es_posible = False
                        break 

            if es_posible:
                print("Valida")
            else:
                print("Invalida")
                
        except (ValueError, IndexError):
            break

if __name__ == "__main__":
    resolver()