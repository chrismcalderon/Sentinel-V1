import psutil
import time
import datetime
import csv
import os
MONITOR_INTERVAL = 4
CPU_THRESHOLD = 80
RAM_THRESHOLD = 85
DISK_THRESHOLD = 90
def collect_metrics():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent
    return cpu, memory, disk
def check_thresholds(cpu, memory, disk):
    if cpu >= CPU_THRESHOLD:
         print("WARNING: High CPU usage!")
    else: 
        print("CPU status: Normal")
    if memory >= RAM_THRESHOLD:
        print("WARNING: High RAM usage!")
    else:
        print("RAM status: Normal")
    if disk >= DISK_THRESHOLD:
         print("WARNING: High disk usage!")
    else:
        print("Disk usage status: Normal)")
def log_metrics(timestamp, cpu, memory, disk):
    with open("system_log.csv", "a") as file:
            if os.path.getsize("system_log.csv") == 0:
                file.write("Timestamp, CPU, RAM, Disk\n")
            file.write(f"{timestamp}, {cpu}, {memory}, {disk}\n")
def main():
    print("SENTINEL | SYSTEM MONITOR")
    try:
        while True:
            print("=" * 32)
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"Timestamp: {timestamp}")
            cpu, memory, disk = collect_metrics()
            print(f"CPU Usage: {cpu}%")
            print(f"RAM Usage: {memory}%")
            print(f"Disk Usage: {disk}%")
            check_thresholds(cpu, memory, disk)
            log_metrics(timestamp, cpu, memory, disk)
            time.sleep(MONITOR_INTERVAL)
    except KeyboardInterrupt:
        print("Sentinel monitoring stopped.")
if __name__ == "__main__":
    main()