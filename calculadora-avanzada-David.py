import math

print("=== CALCULADORA AVANZADA ===")
print("Operaciones disponibles:")
print("""
  +   Suma
  -   Resta
  *   Multiplicación
  /   División
  ^   Potencia
  sqrt Raíz cuadrada
  !   Factorial
  %   Porcentaje
  sin Seno
  cos Coseno
  tan Tangente
  log Logaritmo natural
  salir Finalizar programa
""")

while True:
    oper = input("Ingresa la operación que deseas realizar: ").lower()

    if oper == "salir":
        print("Programa terminado.")
        break

    # Operaciones que solo necesitan un número
    if oper in ["sqrt", "!", "sin", "cos", "tan", "log"]:
        n = input("Ingresa el número: ")
        try:
            n = float(n)
        except ValueError:
            print("Por favor, ingresa un número válido.")
            continue

        if oper == "sqrt":
            if n < 0:
                print("Error: no se puede calcular la raíz de un número negativo.")
                continue
            resultado = math.sqrt(n)

        elif oper == "!":
            if n < 0 or not n.is_integer():
                print("Error: el factorial solo se aplica a enteros positivos.")
                continue
            resultado = math.factorial(int(n))

        elif oper == "sin":
            resultado = math.sin(math.radians(n))

        elif oper == "cos":
            resultado = math.cos(math.radians(n))

        elif oper == "tan":
            resultado = math.tan(math.radians(n))

        elif oper == "log":
            if n <= 0:
                print("Error: el logaritmo solo está definido para números positivos.")
                continue
            resultado = math.log(n)

        print(f"Resultado de {oper}({n}) = {resultado}")

    # Operaciones que necesitan dos números
    else:
        n1 = input("Ingresa el número 1: ")
        n2 = input("Ingresa el número 2: ")

        try:
            n1 = float(n1)
            n2 = float(n2)
        except ValueError:
            print("Por favor, ingresa números válidos.")
            continue

        if oper == "+":
            resultado = n1 + n2
        elif oper == "-":
            resultado = n1 - n2
        elif oper == "*":
            resultado = n1 * n2
        elif oper == "/":
            if n2 == 0:
                print("Error: no se puede dividir entre cero.")
                continue
            resultado = n1 / n2
        elif oper == "^":
            resultado = n1 ** n2
        elif oper == "%":
            resultado = (n1 * n2) / 100
        else:
            print("Operación no válida. Intenta con una de las operaciones listadas.")
            continue

        print(f"El resultado de {n1} {oper} {n2} es: {resultado}")
