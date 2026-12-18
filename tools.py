import platform
import shutil

def get_system_info():
    return {
        "operating_system": platform.system(),
        "hostname": platform.node(),
        "release": platform.release(),
        "architecture": platform.machine()
    }

def check_disk_space():
    usage = shutil.disk_usage("/")
    gib = 1024 ** 3
    return {
        "total_gb": round(usage.total / gib, 2),
        "used_gb": round(usage.used / gib, 2),
        "free_gb": round(usage.free / gib, 2)
    }
