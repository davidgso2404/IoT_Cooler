import serial
import time

class ArduinoController:
    def __init__(self, porta="COM3", baudrate=9600):
        """
        Inicializa a comunicação com o Arduino.
        Ajuste 'porta' conforme o seu sistema (ex: COM3, COM4, /dev/ttyUSB0).
        """
        try:
            self.serial_conn = serial.Serial(porta, baudrate, timeout=1)
            time.sleep(2)  # tempo para estabilizar a comunicação
            print(f"[OK] Conectado ao Arduino na porta {porta}")
        except serial.SerialException:
            self.serial_conn = None
            print("[ERRO] Não foi possível conectar ao Arduino.")

    def enviar_comando(self, comando: str):
        """Envia comando de texto simples para o Arduino."""
        if self.serial_conn and self.serial_conn.is_open:
            self.serial_conn.write((comando + "\n").encode('utf-8'))
        else:
            print("[AVISO] Sem conexão com o Arduino.")

    def fechar(self):
        """Fecha a conexão serial."""
        if self.serial_conn and self.serial_conn.is_open:
            self.serial_conn.close()
