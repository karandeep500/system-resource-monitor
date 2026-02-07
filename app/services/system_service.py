import psutil
from app.core.config import settings
from app.core.logger import logger

def get_system_stats():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    alert = {}

    if cpu > settings.CPU_THRESHOLD:
        alert["cpu_alert"] = f"High CPU usage: {cpu}%"
        logger.warning(alert["cpu_alert"])

    if memory > settings.MEMORY_THRESHOLD:
        alert["memory_alert"] = f"High Memory usage: {memory}%"
        logger.warning(alert["memory_alert"])

    return {
        "cpu_usage": cpu,
        "memory_usage": memory,
        "disk_usage": disk,
        "alerts": alert
    }