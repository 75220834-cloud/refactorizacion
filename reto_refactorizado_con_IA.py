import json
import math
from datetime import datetime

# =========================
# Constantes del negocio
# =========================
DESCUENTO_PREMIUM = 0.15
DESCUENTO_ESTANDAR = 0.05
UMBRAL_TOTAL_PREMIUM = 500
UMBRAL_DISTANCIA_PREMIUM = 100


def calcular_descuento(precio, cantidad, distancia):
    subtotal = precio * cantidad

    es_envio_premium = (
        subtotal > UMBRAL_TOTAL_PREMIUM
        and distancia > UMBRAL_DISTANCIA_PREMIUM
    )

    if es_envio_premium:
        return subtotal * DESCUENTO_PREMIUM, "PREMIUM"

    return subtotal * DESCUENTO_ESTANDAR, "ESTÁNDAR"


def generar_recibo(tipo_envio, subtotal, descuento, total):
    print(f"--- Generando Recibo {tipo_envio} ---")
    print(f"Subtotal: {subtotal}")
    print(f"Descuento: {descuento}")
    print(f"Total a pagar: {total}")

    with open("recibo.txt", "w") as archivo:
        archivo.write(f"Fecha: {datetime.now()}\n")
        archivo.write(f"Total: {total}\n")

    print("Recibo guardado con éxito.")


def procesar_venta(precio, cantidad, distancia):
    subtotal = precio * cantidad
    descuento, tipo_envio = calcular_descuento(precio, cantidad, distancia)
    total = subtotal - descuento

    generar_recibo(tipo_envio, subtotal, descuento, total)

    return total


if __name__ == "__main__":
    lista_precios = [10.5, 20.0, 100.5]

    resultado = procesar_venta(150.0, 4, 120)
    print("Proceso finalizado con valor:", resultado)
