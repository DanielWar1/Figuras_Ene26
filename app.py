import math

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

def calcular_perimetro_triangulo():
    lado1 = float(input("Ingrese el valor del primer lado: "))
    lado2 = float(input("Ingrese el valor del segundo lado: "))
    lado3 = float(input("Ingrese el valor del tercer lado: "))
    if lado1 < 0 or lado2 < 0 or lado3 < 0:
        raise ValueError("Los lados del triángulo no pueden ser negativos.")
    perimetro = lado1 + lado2 + lado3
    return perimetro

if __name__ == "__main__":
    perimetro = calcular_perimetro_triangulo()
    print(f"El perímetro del triángulo es: {perimetro}")

def calcular_area_triangulo(): 
    base = float(input("Ingrese la base del triángulo: "))
    altura = float(input("Ingrese la altura del triángulo: "))
    if base < 0 or altura < 0:
        raise ValueError("La base y la altura no pueden ser negativas.")
    area = (base * altura) / 2
    return area

if __name__ == "__main__":
    area = calcular_area_triangulo()
    print(f"El área del triángulo es: {area}")

def calcular_area_perimetro_circulo():
    radio = float(input("Ingrese el valor del radio del círculo: "))
    if radio < 0:
        raise ValueError("El radio del círculo no puede ser negativo.")
    area = math.pi * (radio ** 2)
    perimetro = 2 * math.pi * radio
    return area, perimetro

if __name__ == "__main__":
    area, perimetro = calcular_area_perimetro_circulo()
    print(f"El área del círculo es: {area}")
    print(f"El perímetro del círculo es: {perimetro}")
