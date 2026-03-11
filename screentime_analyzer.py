import psutil
import time

def get_active_apps():
    apps = []
    for proc in psutil.process_iter(['name']):
        try:
            apps.append(proc.info['name'])
        except:
            pass
    return set(apps)

while True:
    active_apps = get_active_apps()
    print("Running Apps:", active_apps)
    time.sleep(10)