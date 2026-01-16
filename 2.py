import keyboard
import threading
import time

# Variável de controle
executando = False

def apertar_enter():
    while True:
        if executando:
            keyboard.press_and_release('enter')
            time.sleep(0.1)  # Intervalo entre os ENTERs (ajuste conforme necessário)
        else:
            time.sleep(0.1)

def monitorar_esc():
    global executando
    while True:
        keyboard.wait('esc')  # Espera até pressionar ESC
        executando = not executando  # Alterna o estado
        print("Apertando ENTER..." if executando else "Parado.")

# Inicia a thread que aperta ENTER
threading.Thread(target=apertar_enter, daemon=True).start()

# Inicia o monitoramento da tecla ESC
monitorar_esc()
