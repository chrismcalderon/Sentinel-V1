import psutil
import time
import datetime
import csv
import os
def collect_metrics():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent
    return cpu, memory, disk
def check_thresholds(cpu, memory, disk):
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
def log_metrics(timestamp, cpu, memory, disk):
    with open("system_log.csv", "a") as file:
            if os.path.getsize("system_log.csv") == 0:
                file.write("Timestamp, CPU, RAM, Disk\n")
            file.write(f"{timestamp}, {cpu}, {memory}, {disk}\n")
while True:
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"Timestamp: {timestamp}")
    cpu, memory, disk = collect_metrics()
    print(f"CPU Usage: {cpu}")
    print(f"RAM Usage: {memory}")
    print(f"Disk Usage: {disk}")
    check_thresholds(cpu, memory, disk)
    log_metrics(timestamp, cpu, memory, disk)
    time.sleep(4)