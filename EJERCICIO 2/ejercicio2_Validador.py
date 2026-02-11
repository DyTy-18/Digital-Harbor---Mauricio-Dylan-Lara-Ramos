import sys
import os

def resolver():
    ruta = os.path.join("EJERCICIO 2", "entradas.txt")
    
    if os.path.exists(ruta):
        with open(ruta, "r") as f:
            datos = f.read().split()
    else:
        datos = sys.stdin.read().split()
    # ------------------------------------

    if not datos:
        return

    idx = 0
    while idx < len(datos):
        try:
            n = int(datos[idx])
            q = int(datos[idx + 1])
            idx += 2
            
            grafo = {i: set() for i in range(1, n + 1)}

            for _ in range(q):
                tipo = datos[idx]
                
                if tipo == 'A':
                    n1, n2 = int(datos[idx+1]), int(datos[idx+2])
                    grafo[n1].add(n2)
                    idx += 3
                elif tipo == 'R':
                    n1, n2 = int(datos[idx+1]), int(datos[idx+2])
                    if n2 in grafo[n1]:
                        grafo[n1].remove(n2)
                    idx += 3
                elif tipo == 'D':
                    inicio = int(datos[idx+1])
                    idx += 2
                    
                    cola = [inicio]
                    visitados = {inicio}
                    hay_ciclo = False
                    
                    p = 0
                    while p < len(cola):
                        actual = cola[p]
                        p += 1
                        
                        for vecino in grafo[actual]:
                            if vecino == inicio:
                                hay_ciclo = True
                                break
                            
                            if vecino not in visitados:
                                visitados.add(vecino)
                                cola.append(vecino)
                        
                        if hay_ciclo: break
                    
                    if hay_ciclo:
                        print("-1")
                    else:
                        print(len(visitados))
                        
        except (ValueError, IndexError):
            break

if __name__ == "__main__":
    resolver()