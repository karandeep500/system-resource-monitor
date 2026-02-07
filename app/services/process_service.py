import psutil
from app.core.logger import logger


def get_top_processes(limit: int = 5):
    processes = []

    # Initialize CPU percent calculation
    for proc in psutil.process_iter():
        try:
            proc.cpu_percent(interval=None)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent']):
        try:
            info = proc.info

            cpu = info.get("cpu_percent", 0.0)
            if cpu is None:
                cpu = 0.0

            processes.append({
                "pid": info.get("pid"),
                "name": info.get("name"),
                "cpu_percent": float(cpu)
            })

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
        except Exception as e:
            logger.error(f"Process read error: {e}")
            continue

    processes = sorted(
        processes,
        key=lambda x: x["cpu_percent"],
        reverse=True
    )

    return processes[:limit]


def kill_process(pid: int):
    try:
        process = psutil.Process(pid)
        process.terminate()
        logger.warning(f"Terminated process PID: {pid}")
        return {"message": f"Process {pid} terminated successfully"}
    except psutil.NoSuchProcess:
        return {"message": f"Process {pid} does not exist"}
    except psutil.AccessDenied:
        return {"message": f"Permission denied to terminate process {pid}"}
    except Exception as e:
        logger.error(f"Kill error: {e}")
        return {"message": f"Error terminating process: {str(e)}"}