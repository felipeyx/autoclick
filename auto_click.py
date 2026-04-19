import pyautogui
import keyboard
import threading
import time

clicando = False

def auto_click():
    global clicando
    while True:
        if clicando:
            pyautogui.click()
            time.sleep(0.001)  # velocidade (menor = mais rápido)
        else:
            time.sleep(0.1)

def ativar():
    global clicando
    clicando = True
    print("Auto click ATIVADO")

def desativar():
    global clicando
    clicando = False
    print("Auto click DESATIVADO")

# Atalhos
keyboard.add_hotkey('shift+a', ativar)
keyboard.add_hotkey('shift+s', desativar)

# Thread para não travar o programa
threading.Thread(target=auto_click, daemon=True).start()

print("Rodando... Shift+A ativa | Shift+S desativa")

# Mantém o script ativo
keyboard.wait()