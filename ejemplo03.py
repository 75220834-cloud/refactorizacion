import math

def main():
    # 1. Entrada de datos
    radio = float(input("Radio: "))
    
    # 2. Lógica compleja matemática
    area, perimetro, volumen_esfera = calcular_geometria(radio)
    
    # 3. Reporte
    print(f"Área: {area}")
    print(f"Perímetro: {perimetro}")
    print(f"Volumen: {volumen_esfera}")

def calcular_geometria(radio):
    area = math.pi * (radio ** 2)
    perimetro = 2 * math.pi * radio
    volumen_esfera = (4/3) * math.pi * (radio ** 3)
    return area,perimetro,volumen_esfera

if __name__ == "__main__":
    main()
