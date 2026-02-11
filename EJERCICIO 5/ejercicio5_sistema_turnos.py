import sys
import os
from collections import deque

def resolver():
    ruta = os.path.join("EJERCICIO 5", "entradas.txt")
    if os.path.exists(ruta):
        with open(ruta, "r") as f:
            datos = f.read().split()
    else:
        datos = sys.stdin.read().split()
    
    if not datos: return

    idx = 0
    while idx < len(datos):
        try:
            n = int(datos[idx])
            idx += 1
            
            clientes = []
            for _ in range(n):
                t = int(datos[idx])
                tipo = datos[idx+1]
                clientes.append((t, tipo))
                idx += 2

            colas = {'V': deque(), 'J': deque(), 'C': deque(), 'S': deque()}
            
            caja1_libre = 0
            caja2_libre = 0
            procesados = 0
            minuto = 0
            idx_llegada = 0

            while procesados < n:
                while idx_llegada < n and clientes[idx_llegada][0] <= minuto:
                    t, tipo = clientes[idx_llegada]
                    colas[tipo].append(t)
                    idx_llegada += 1

                if minuto >= caja2_libre and colas['S']:
                    colas['S'].popleft()
                    caja2_libre = minuto + 2
                    procesados += 1

                if minuto >= caja1_libre:
                    elegido = None
                    if colas['V']: elegido = 'V'
                    elif colas['J']: elegido = 'J'
                    elif colas['C']: elegido = 'C'
                    elif colas['S'] and (minuto - colas['S'][0]) > 10:
                        elegido = 'S'
                    
                    if elegido:
                        colas[elegido].popleft()
                        caja1_libre = minuto + 5
                        procesados += 1

                if not any(colas.values()) and idx_llegada < n:
                    minuto = max(minuto + 1, clientes[idx_llegada][0])
                else:
                    minuto += 1

            print(max(caja1_libre, caja2_libre))

        except (ValueError, IndexError):
            break

if __name__ == "__main__":
    resolver()