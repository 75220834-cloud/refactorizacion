"""
RETO DE REFACTORIZACIÓN: "El Sistema de Ventas Espagueti"
Objetivo: Limpiar este código usando SOLO atajos de teclado de VS Code.
1. Formatear con Black (Guardar archivo).
2. Organizar imports (Shift + Alt + O).
3. Renombrar variables (F2).
4. Extraer variables (Ctrl + .).
5. Extraer métodos (Ctrl + .).
"""

import os
import math
import json
import os # Import duplicado (Organize Imports lo eliminará)
from datetime import datetime

# Caso 3: Números mágicos (Deberían ser constantes)
def procesar(p, q, dist):
    # Caso 1: Nombres crípticos (Usar F2 para p -> precio, q -> cantidad)
    
    # Caso 2: Lógica compleja (Seleccionar esto y usar "Extract Variable")
    # Es un envío premium si el total es alto y la distancia es larga
    if (p * q) > 500 and dist > 100:
        desc = (p * q) * 0.15 # 15% descuento
        tipo = "PREMIUM"
    else:
        desc = (p * q) * 0.05 # 5% descuento
        tipo = "ESTÁNDAR"

    t = (p * q) - desc
    
    # Caso 4: Bloque monolítico (Seleccionar el bloque de guardado y "Extract Method")
    print(f"--- Generando Recibo {tipo} ---")
    print(f"Subtotal: {p * q}")
    print(f"Descuento: {desc}")
    print(f"Total a pagar: {t}")
    
    # Simulación de guardado en archivo
    with open("recibo.txt", "w") as f:
        f.write(f"Fecha: {datetime.now()}\n")
        f.write(f"Total: {t}\n")
    print("Recibo guardado con éxito.")

    return t

# Código de ejecución con mal formato (Black lo arreglará al guardar)
lista_precios=[10.5,20.0,100.5]
if __name__=="__main__":
    # El alumno debe notar que el código funciona, pero es "feo"
    resultado = procesar( 150.0 , 4 , 120 )
    print(   "Proceso finalizado con valor:" , resultado   )