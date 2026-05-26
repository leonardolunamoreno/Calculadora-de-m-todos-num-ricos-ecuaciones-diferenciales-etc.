def suma_binaria(binario1, binario2):
    # Asegurémonos de que todos los números binarios tengan 4 dígitos
    if len(binario1) != 4 or len(binario2) != 4:
        return "Los números binarios deben tener exactamente 4 dígitos cada uno."

    # Convierte los números binarios en enteros
    num1 = int(binario1, 2)
    num2 = int(binario2, 2)
#    num3 = int(binario3, 2)
#    num4 = int(binario4, 2)
    #num5 = int(binario5, 2)
    #num6 = int(binario6, 2)

    # Realiza la suma
    suma = num1 + num2 

    # Convierte la suma nuevamente a binario y elimina el prefijo '0b'
    resultado_binario = bin(suma)[2:]

    # Asegurémonos de que el resultado tenga 4 dígitos
    while len(resultado_binario) < 4:
        resultado_binario = '0' + resultado_binario

    return resultado_binario

# Ingresa los números binarios que deseas sumar
binario1 = input("Ingresa el primer número binario de 4 dígitos: ")
binario2 = input("Ingresa el segundo número binario de 4 dígitos: ")
#binario3 = input("Ingresa el tercer número binario de 4 dígitos: ")
#binario4 = input("Ingresa el cuarto número binario de 4 dígitos: ")
#binario5 = input("Ingresa el quinto número binario de 4 dígitos: ")
#binario6 = input("Ingresa el sexto número binario de 4 dígitos: ")

# Llama a la función y muestra el resultado
resultado = suma_binaria(binario1, binario2)
print(f"La suma de {binario1} + {binario2}  es igual a {resultado} en binario.")




