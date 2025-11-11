import psutil
import random

def ler_temperatura_cpu():
    """
    Lê a temperatura real da CPU (se disponível).
    Caso o sistema não suporte, gera um valor simulado.
    """
    try:
        temps = psutil.sensors_temperatures()
        if not temps:
            # Simulação se o sistema não fornece sensores
            return round(random.uniform(35.0, 70.0), 1)

        # Tenta pegar da entrada 'coretemp' (Linux/Windows)
        for name, entries in temps.items():
            for entry in entries:
                if hasattr(entry, 'current'):
                    return round(entry.current, 1)
        return round(random.uniform(35.0, 70.0), 1)
    except Exception:
        return round(random.uniform(35.0, 70.0), 1)
