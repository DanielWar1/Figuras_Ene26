def calcular_area_perimetro_cuadrado(): 
    lado = int(input("Ingrese el valor del lado del cuadrado: "))
    if lado < 0:
        raise ValueError("El lado del cuadrado no puede ser negativo.")
    area = lado ** 2
    perimetro = 4 * lado
    return area, perimetro

if __name__ == "__main__":
    area, perimetro = calcular_area_perimetro_cuadrado()
    print(f"El área del cuadrado es: {area}")
    print(f"El perímetro del cuadrado es: {perimetro}")
