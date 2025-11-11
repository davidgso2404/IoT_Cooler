from datetime import datetime

def log_evento(mensagem):
    """Registra eventos com timestamp"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] {mensagem}")
