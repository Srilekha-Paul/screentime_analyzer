import psutil
import time
from collections import defaultdict

def track_apps(duration=60):
    usage_time = defaultdict(int)

    start_time = time.time()

    while time.time() - start_time < duration:
        for proc in psutil.process_iter(['name']):
            try:
                app = proc.info['name']
                usage_time[app] += 1
            except:
                pass
        
        time.sleep(1)

    return usage_time