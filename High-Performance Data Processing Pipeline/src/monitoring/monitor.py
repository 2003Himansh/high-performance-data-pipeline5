import psutil
import time


class SystemMonitor:

    def get_system_metrics(self):

        return {
            "cpu_percent": psutil.cpu_percent(),
            "memory_percent": psutil.virtual_memory().percent,
            "process_count": len(psutil.pids()),
            "timestamp": time.time()
        }