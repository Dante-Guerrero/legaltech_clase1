import pyautogui
import math
import time

# Radio del círculo en píxeles
radio = 100
# Centro del círculo (puedes poner la posición actual del mouse)
centro_x, centro_y = pyautogui.position()

# Número de pasos para dibujar el círculo
pasos = 120  

while True:
    for i in range(pasos):
        angulo = 2 * math.pi * i / pasos
        x = centro_x + radio * math.cos(angulo)
        y = centro_y + radio * math.sin(angulo)
        pyautogui.moveTo(x, y, duration=0.01)  # duration suaviza el movimiento
    # Pausa de un segundo entre círculos
    time.sleep(1)