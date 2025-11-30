import random


numero_secreto = random.randint(1,101)
adivinando = False
intentos = 0
cant_max = 5

print("Hola mi amor")

print("Bienvenida al juego de adivinar el núm secreto")

while not adivinando and intentos < cant_max:
    if not intentos < cant_max: #si no es menor a la cantidad max de intentos
        print("GAME OVER, TENIAS 5 INTENTOS")
        break

    numero = int(input("Introducí un número del 1 al 100: "))
    if numero == numero_secreto:
        print("Felicitaciones! Adivinaste perra")
        adivinando=True

    elif numero < numero_secreto:
        print("El número es mayor al ingresado")
        
    else:
        print("El número es menor al ingresado")
    intentos +=1

    
