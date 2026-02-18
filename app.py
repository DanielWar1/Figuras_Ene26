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
