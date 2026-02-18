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
