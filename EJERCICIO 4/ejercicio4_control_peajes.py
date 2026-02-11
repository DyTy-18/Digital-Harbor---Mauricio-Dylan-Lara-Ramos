import sys
import os

def resolver():
    ruta_archivo = os.path.join("EJERCICIO 4", "entradas.txt")
    if os.path.exists(ruta_archivo):
        with open(ruta_archivo, "r") as f:
            datos = f.read().split()
    else:
        datos = sys.stdin.read().split()
    
    if not datos:
        return

    n = int(datos[0])
    
    total_recaudado = 0
    recaudacion_rutas = {}
    pagos_vehiculos = {}
    rutas_por_vehiculo = {}

    idx = 1
    for _ in range(n):
        ruta = datos[idx]
        placa = datos[idx + 1]
        monto = int(datos[idx + 2])
        idx += 3
        
        total_recaudado += monto
        
        recaudacion_rutas[ruta] = recaudacion_rutas.get(ruta, 0) + monto
        
        pagos_vehiculos[placa] = pagos_vehiculos.get(placa, 0) + monto
        
        if placa not in rutas_por_vehiculo:
            rutas_por_vehiculo[placa] = {ruta}
        else:
            rutas_por_vehiculo[placa].add(ruta)

    
    mejor_ruta = max(recaudacion_rutas, key=recaudacion_rutas.get)
    
    multi_ruta = 0
    for placa in rutas_por_vehiculo:
        if len(rutas_por_vehiculo[placa]) > 1:
            multi_ruta += 1
            
    top_vehiculo = max(pagos_vehiculos, key=pagos_vehiculos.get)

    # --- Salida ---
    print(total_recaudado)
    print(mejor_ruta)
    print(multi_ruta)
    print(top_vehiculo)

if __name__ == "__main__":
    resolver()