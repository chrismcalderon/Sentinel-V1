import csv
import datetime
import json
import os
import time
from pathlib import Path

import psutil

BASE_DIR = Path(__file__).resolve().parent
CONFIG_PATH = BASE_DIR / "config.json"
LOG_PATH = BASE_DIR / "system_log.csv"


def load_config():
    try:
        with open(CONFIG_PATH, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        print("Error: config.json was not found.")
        raise SystemExit(1)
    except json.JSONDecodeError:
        print("Error: config.json contains invalid JSON.")
        raise SystemExit(1)


def validate_config(config):
    if not isinstance(config, dict):
        print("Error: Configuration must be a dictionary.")
        raise SystemExit(1)
    required_keys = [
        "monitor_interval",
        "cpu_threshold",
        "ram_threshold",
        "disk_threshold"
    ]
    for key in required_keys:
        if key not in config:
            print(f"Error: Missing required configuration key:{key}")
            raise SystemExit(1)
        if isinstance(config[key], bool) or not isinstance(config[key], (int, float)):
            print(f"Error: {key} must be a number.")
            raise SystemExit(1)
    threshold_keys = [
        "cpu_threshold",
        "ram_threshold",
        "disk_threshold"
    ]
    for key in threshold_keys:
        if not 0 <= config[key] <= 100:
            print(f"Error: {key} must be within 0 and 100.")
            raise SystemExit(1)
    if config["monitor_interval"] <= 0:
        print("Error Invalid monitor_interval. Value must be above 0.")
        raise SystemExit(1)


def collect_metrics():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent
    return cpu, memory, disk


def check_thresholds(cpu, memory, disk, config):
    warning = False
    if cpu >= config["cpu_threshold"]:
         print("WARNING: High CPU usage!")
         warning = True
    else: 
        print("CPU status: Normal")
    if memory >= config["ram_threshold"]:
        print("WARNING: High RAM usage!")
        warning = True
    else:
        print("RAM status: Normal")
    if disk >= config["disk_threshold"]:
         print("WARNING: High disk usage!")
         warning = True
    else:
        print("Disk usage status: Normal")
    return warning


def log_metrics(timestamp, cpu, memory, disk, status):
    with open(LOG_PATH, "a", newline="") as file:
            writer = csv.writer(file)
            if os.path.getsize(LOG_PATH) == 0:
                writer.writerow(["Timestamp", "CPU", "RAM", "Disk", "Status"])
            writer.writerow([timestamp, cpu, memory, disk, status])


def main():
    config = load_config()
    validate_config(config)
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
            has_warning = check_thresholds(cpu, memory, disk, config)
            if has_warning:
                status = "WARNING"
            else:
                status = "HEALTHY"
            print(f"System Status: {status}")
            log_metrics(timestamp, cpu, memory, disk, status)
            time.sleep(config["monitor_interval"])
    except KeyboardInterrupt:
        print("Sentinel monitoring stopped.")
if __name__ == "__main__":
    main()