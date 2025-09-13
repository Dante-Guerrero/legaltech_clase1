import random

n = random.randint(1, 10)
guess = int(input("Adivina un número entre el 1 y el 10: "))

if guess == n:
    print(f"Correcto, en la ruleta tocó {n}")
else:
    print(f"Incorrecto, en la ruleta tocó {n}")

