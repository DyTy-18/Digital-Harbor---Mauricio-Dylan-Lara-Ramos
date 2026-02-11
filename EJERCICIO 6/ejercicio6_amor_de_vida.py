import sys
import os

def es_primo(n):
    if n < 2: return False
    if n == 2: return True
    if n % 2 == 0: return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def resolver():
    ruta = os.path.join("EJERCICIO 6", "entradas.txt")
    
    if os.path.exists(ruta):
        with open(ruta, "r") as f:
            lineas = f.readlines()
    else:
        lineas = sys.stdin.readlines()

    if not lineas:
        return

    datos_limpios = []
    for line in lineas:
        nums = list(map(int, line.split()))
        if nums:
            datos_limpios.append(nums)

    idx = 0
    while idx < len(datos_limpios):
        try:
            n_pretendientes = datos_limpios[idx][0]
            idx += 1

            mejor_pretendiente = -1
            max_racha_global = 0 # Empezamos en 0

            for p in range(1, n_pretendientes + 1):
                racha_actual = 0
                max_racha_p = 0
                
                numeros_p = datos_limpios[idx]
                idx += 1
                
                for num in numeros_p:
                    if es_primo(num):
                        racha_actual += 1
                        if racha_actual > max_racha_p:
                            max_racha_p = racha_actual
                    else:
                        racha_actual = 0
                
                if max_racha_p > max_racha_global:
                    max_racha_global = max_racha_p
                    mejor_pretendiente = p

            if mejor_pretendiente != -1:
                print(f"p{mejor_pretendiente}")
            else:
                print("pipipi")
            
        except (IndexError, ValueError):
            break

if __name__ == "__main__":
    resolver()