def calcular_promedio(nota1, nota2, nota3):
    if not all(0 <= nota <= 20 for nota in (nota1, nota2, nota3)):
        raise ValueError("Las notas deben estar entre 0 y 20")

    promedio = (nota1 + nota2 + nota3) / 3
    return promedio


def determinar_estado(promedio):
    if promedio >= 11:
        return "APROBADO"
    else:
        return "DESAPROBADO"


def main():
    print("================================")
    print(" SISTEMA DE PROMEDIO DE NOTAS")
    print("================================")

    try:
        nota1 = float(input("Ingrese la primera nota: "))
        nota2 = float(input("Ingrese la segunda nota: "))
        nota3 = float(input("Ingrese la tercera nota: "))

        promedio = calcular_promedio(nota1, nota2, nota3)
        estado = determinar_estado(promedio)

        print("--------------------------------")
        print("Promedio:", round(promedio, 2))
        print("Estado:", estado)
        print("--------------------------------")

    except ValueError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
