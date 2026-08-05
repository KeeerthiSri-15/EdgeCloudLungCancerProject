import psutil
import platform

def get_health():
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent

    return {
        "device": platform.node(),
        "cpu_usage": cpu,
        "ram_usage": ram
    }
