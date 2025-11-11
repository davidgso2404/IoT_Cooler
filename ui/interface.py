import tkinter as tk
from tkinter import ttk

class CoolerInterface:
    def __init__(self, root):
        self.root = root
        self.root.title("Monitor de Temperatura - IoT Cooler")
        self.root.geometry("320x180")

        ttk.Label(root, text="Monitor de Temperatura", font=("Segoe UI", 14, "bold")).pack(pady=10)

        frame_temp = ttk.Frame(root)
        frame_temp.pack(pady=5)
        ttk.Label(frame_temp, text="Temperatura da CPU: ").grid(row=0, column=0)
        self.temp_label = ttk.Label(frame_temp, text="-- °C", font=("Segoe UI", 11))
        self.temp_label.grid(row=0, column=1)

        frame_status = ttk.Frame(root)
        frame_status.pack(pady=5)
        ttk.Label(frame_status, text="Status do Cooler: ").grid(row=0, column=0)
        self.cooler_status_label = ttk.Label(frame_status, text="Desligado", foreground="red")
        self.cooler_status_label.grid(row=0, column=1)

    def atualizar_temperatura(self, temperatura):
        self.temp_label.config(text=f"{temperatura:.1f} °C")

    def atualizar_status_cooler(self, ligado):
        if ligado:
            self.cooler_status_label.config(text="Ligado", foreground="green")
        else:
            self.cooler_status_label.config(text="Desligado", foreground="red")
