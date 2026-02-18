def calcular_area_perimetro_cuadrado(): 
    lado = int(input("Ingrese el valor del lado del cuadrado: "))
    if lado < 0:
        raise ValueError("El lado del cuadrado no puede ser negativo.")
    area = lado ** 2
    perimetro = 4 * lado
    return area, perimetro

def calcular_area_perimetro_rectangulo():
    base = int(input("Ingrese el valor de la base del rectangulo: "))
    if base < 0:
        raise ValueError("La base del rectangulo no puede ser negativa.")
    altura = int(input("Ingrese el valor de la altura del rectangulo: "))
    if altura < 0:
        raise ValueError("La altura del rectangulo no puede ser negativa.")
    area = base * altura
    perimetro = 2 * (base + altura)
    return area, perimetro

if __name__ == "__main__":
    area = calcular_area_triangulo()
    print(f"El área del triángulo es: {area}")
