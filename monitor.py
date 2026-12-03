import psutil
import time
import datetime
import csv
import os
while True:
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"Timestamp: {timestamp}")
    cpu = psutil.cpu_percent(interval=1)
    print(f"CPU Usage: {cpu}")
    memory = psutil.virtual_memory().percent
    print(f"RAM Usage: {memory}")
    disk = psutil.disk_usage("/").percent
    print(f"Disk Usage: {disk}")
    if cpu >= 80:
        print("WARNING: High CPU usage!")
    else: 
        print("CPU status: Normal")
    if memory >= 80:
        print("WARNING: High RAM usage!")
    else:
        print("RAM status: Normal")
    if disk >= 90:
        print("WARNING: High disk usage!")
    else:
        print("Disk usage status: Normal)")
    with open("system_log.csv", "a") as file:
        if os.path.getsize("system_log.csv") == 0:
            file.write("Timestamp, CPU, RAM, Disk\n")
        file.write(f"{timestamp}, {cpu}, {memory}, {disk}\n")
    time.sleep(4)