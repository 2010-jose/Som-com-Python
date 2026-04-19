from pynput import keyboard
from pynput.keyboard import Key, Controller

# Inicializa o controlador para simular comandos de teclado
kb = Controller()

def on_press(key):
    try:
        # Se a seta para CIMA for pressionada, aumenta o volume
        if key == Key.up:
            kb.press(Key.media_volume_up)
            kb.release(Key.media_volume_up)
            
        # Se a seta para BAIXO for pressionada, diminui o volume
        elif key == Key.down:
            kb.press(Key.media_volume_down)
            kb.release(Key.media_volume_down)
            
    except Exception as e:
        print(f"Erro: {e}")

# Define a tecla 'Esc' para encerrar o programa
def on_release(key):
    if key == Key.esc:
        print("Saindo...")
        return False

print("Script rodando! Use as setas ↑ e ↓ para volume. Pressione 'Esc' para sair.")

# Inicia o monitoramento das teclas
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
