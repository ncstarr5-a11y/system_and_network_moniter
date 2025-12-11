import psutil
import platform

# System Module for System Information
def get_cpu_info():
    return {
        "cpu_percent": psutil.cpu_percent(interval=1),
        "per_core": psutil.cpu_percent(interval=1, percpu=True)
    }
def get_memory_info():
    mem = psutil.virtual_memory()
    return {
        "total": mem.total,
        "used": mem.used,
        "percent": mem.percent
    }
def get_system_info():
    return {
        "os": platform.system(),
        "version": platform.version(),
        "machine": platform.machine(),
        "uptime": psutil.boot_time()
    }
