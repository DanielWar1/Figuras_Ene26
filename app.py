def calcular_area_perimetro_cuadrado(): 
    lado = float(input("Ingrese el valor del lado del cuadrado: "))
    if lado < 0:
        raise ValueError("El lado del cuadrado no puede ser negativo.")
    area = lado ** 2
    perimetro = 4 * lado
    return area, perimetro

def calcular_area_perimetro_rectangulo():
    base = float(input("Ingrese el valor de la base del rectangulo: "))
    if base < 0:
        raise ValueError("La base del rectangulo no puede ser negativa.")
    altura = float(input("Ingrese el valor de la altura del rectangulo: "))
    if altura < 0:
        raise ValueError("La altura del rectangulo no puede ser negativa.")
    area = base * altura
    perimetro = 2 * (base + altura)
    return area, perimetro

if __name__ == "__main__":
    area, perimetro = calcular_area_perimetro_cuadrado()
    print(f"El área del cuadrado es: {area}")
    print(f"El perímetro del cuadrado es: {perimetro}")

    area_rect, perimetro_rect = calcular_area_perimetro_rectangulo()
    print(f"El área del rectángulo es: {area_rect}")
    print(f"El perímetro del rectángulo es: {perimetro_rect}")
