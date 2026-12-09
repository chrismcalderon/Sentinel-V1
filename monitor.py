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
    warning = False
    if cpu >= CPU_THRESHOLD:
         print("WARNING: High CPU usage!")
         warning = True
    else: 
        print("CPU status: Normal")
    if memory >= RAM_THRESHOLD:
        print("WARNING: High RAM usage!")
        warning = True
    else:
        print("RAM status: Normal")
    if disk >= DISK_THRESHOLD:
         print("WARNING: High disk usage!")
         warning = True
    else:
        print("Disk usage status: Normal)")
    return warning
def log_metrics(timestamp, cpu, memory, disk, status):
    with open("system_log.csv", "a") as file:
            if os.path.getsize("system_log.csv") == 0:
                file.write("Timestamp, CPU, RAM, Disk, Status\n")
            file.write(f"{timestamp}, {cpu}, {memory}, {disk}, {status}\n")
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
            has_warning = check_thresholds(cpu, memory, disk)
            if has_warning:
                status = "WARNING"
            else:
                status = "HEALTHY"
            print(f"System Status: {status}")
            log_metrics(timestamp, cpu, memory, disk, status)
            time.sleep(MONITOR_INTERVAL)
    except KeyboardInterrupt:
        print("Sentinel monitoring stopped.")
if __name__ == "__main__":
    main()