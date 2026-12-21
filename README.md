# Sentinel V1

A lightweight, configurable system monitoring tool built with Python.

## Overview

Sentinel monitors CPU, RAM, and disk usage in real time, detects resource usage that reaches or exceeds configurable thresholds, and records system metrics in a CSV log for historical analysis.

The project emphasizes modular design, configuration validation, error handling, and automated testing.

## Features

- Real-time CPU, RAM, and disk usage monitoring
- Configurable resource thresholds through JSON
- Automated threshold-based warnings
- Timestamped CSV logging for historical analysis
- Configurable monitoring intervals
- Configuration validation and error handling
- Graceful shutdown using Ctrl+C
- 31 passing automated tests using pytest
- Absolute file path resolution using pathlib

## Technology Stack

- **Python** - Core application logic
- **psutil** - System resource monitoring
- **pytest** - Automated testing
- **JSON** - Configuration management
- **CSV** - Persistent system metric logging
- **pathlib** - File path management
- **Git and GitHub** - Version control and repository management

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/chrismcalderon/Sentinel-V1.git
cd Sentinel-V1
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

macOS/Linux:

```bash
source .venv/bin/activate
```

Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

### Prerequisites

- Python 3 (developed and tested using Python 3.15.2)
- Git
- pip

```bash
pip install -r requirements.txt
```

## Usage

After installing the required dependencies, start Sentinel by running:

```bash
python monitor.py
```

Sentinel continuously monitors CPU, RAM, and disk usage, displays system health in the terminal, and records timestamped metrics in `system_log.csv`.

To stop monitoring, press `Ctrl+C`.

## Configuration

Sentinel uses `config.json` to manage monitoring intervals and resource usage thresholds.

Example configuration:

```json
{
    "monitor_interval": 4,
    "cpu_threshold": 80,
    "ram_threshold": 85,
    "disk_threshold": 90
}
```

- `monitor_interval` - Delay between monitoring cycles in seconds.
- `cpu_threshold` - CPU usage warning threshold.
- `ram_threshold` - RAM usage warning threshold.
- `disk_threshold` - Disk usage warning threshold.

Resource thresholds are expressed as percentages.
A warning is triggered when resource usage reaches or exceeds its configured threshold.

## Testing

Sentinel includes 31 automated tests using pytest to verify core application functionality.

To run the test suite:

```bash
pytest -q
```

The test suite covers areas including:

- Configuration validation
- Invalid configuration handling
- Resource threshold detection
- System metric collection
- CSV log creation and data persistence
- Prevention of duplicate CSV headers

## Project Structure

```text
Sentinel-V1/
├── monitor.py
├── config.json
├── test_monitor.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Example Output

```text
SENTINEL | SYSTEM MONITOR
================================
Timestamp: 2026-12-20 17:14:55
CPU Usage: 3.4%
RAM Usage: 82.5%
Disk Usage: 56.9%
CPU status: Normal
RAM status: Normal
Disk usage status: Normal
System Status: HEALTHY
```