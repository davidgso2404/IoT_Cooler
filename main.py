import tkinter as tk
import threading
import time
from Iot_Cooler.ui.interface import CoolerInterface
from Iot_Cooler.sensors.cpu_temp import ler_temperatura_cpu

LIMIAR_TEMPERATURA = 60  # °C
atualizando = True
cooler_ligado = False  # Estado lógico do cooler

def enviar_sinal_arduino(estado):
    """Simula o envio de um sinal ao Arduino."""
    if estado:
        print("[Arduino] Cooler LIGADO (porta COM3 simulada)")
    else:
        print("[Arduino] Cooler DESLIGADO (porta COM3 simulada)")

def monitorar(interface):
    """Loop que lê a temperatura e atualiza interface + simulação."""
    global atualizando, cooler_ligado

    while atualizando:
        temp = ler_temperatura_cpu()
        interface.atualizar_temperatura(temp)

        if temp >= LIMIAR_TEMPERATURA and not cooler_ligado:
            cooler_ligado = True
            interface.atualizar_status_cooler(True)
            enviar_sinal_arduino(True)
        elif temp < LIMIAR_TEMPERATURA and cooler_ligado:
            cooler_ligado = False
            interface.atualizar_status_cooler(False)
            enviar_sinal_arduino(False)

        time.sleep(2)

def iniciar(interface):
    """Inicia o monitoramento em uma thread separada."""
    global atualizando
    if not atualizando:
        atualizando = True
    threading.Thread(target=monitorar, args=(interface,), daemon=True).start()

def parar(interface):
    """Para o monitoramento."""
    global atualizando
    atualizando = False
    interface.atualizar_status_cooler(False)
    enviar_sinal_arduino(False)

def main():
    root = tk.Tk()
    interface = CoolerInterface(root)

    # Inicia automaticamente
    threading.Thread(target=monitorar, args=(interface,), daemon=True).start()

    root.mainloop()
    parar(interface)

if __name__ == "__main__":
    main()
