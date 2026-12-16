import pytest
from monitor import validate_config, check_thresholds

def test_valid_config():
    config = {
        "monitor_interval": 5,
        "cpu_threshold": 80,
        "ram_threshold": 80,
        "disk_threshold": 90
    }

    validate_config(config)


def test_invalid_threshold():
    config = {
        "monitor_interval": 5,
        "cpu_threshold": 105,
        "ram_threshold": 80,
        "disk_threshold": 90
    }
    with pytest.raises(SystemExit):
        validate_config(config)


def test_missing_key():
    config = {
        "monitor_interval": 5,
        "cpu_threshold": 80,
        "disk_threshold": 90
    }
    with pytest.raises(SystemExit):
        validate_config(config)


def test_invalid_type():
    config = {
        "monitor_interval": 5,
        "cpu_threshold": "80",
        "ram_threshold": 80,
        "disk_threshold": 90
    }
    with pytest.raises(SystemExit):
        validate_config(config)


def test_invalid_interval():
    config = {
        "monitor_interval": 0,
        "cpu_threshold": 80,
        "ram_threshold": 80,
        "disk_threshold": 90
    }
    with pytest.raises(SystemExit):
        validate_config(config)


def test_boolean_rejection():
    config = {
        "monitor_interval": 5,
        "cpu_threshold": True,
        "ram_threshold": 80,
        "disk_threshold": 90
    }
    with pytest.raises(SystemExit):
        validate_config(config)


def test_invalid_config_structure():
    config = []
    with pytest.raises(SystemExit):
        validate_config(config)


def test_healthy_system():
    config = {
        "monitor_interval": 5,
        "cpu_threshold": 80,
        "ram_threshold": 80,
        "disk_threshold": 90
    }

    result = check_thresholds(40, 50, 60, config)
    assert result is False


def test_high_cpu():
    config = {
        "monitor_interval": 5,
        "cpu_threshold": 80,
        "ram_threshold": 80,
        "disk_threshold": 90
    }
    result = check_thresholds(95, 50, 60, config)
    assert result is True


def test_high_ram():
    config = {
        "monitor_interval": 5,
        "cpu_threshold": 80,
        "ram_threshold": 80,
        "disk_threshold": 90
    }
    result = check_thresholds(40, 95, 60, config)
    assert result is True


def test_high_disk():
    config = {
        "monitor_interval": 5,
        "cpu_threshold": 80,
        "ram_threshold": 80,
        "disk_threshold": 90
    }
    result = check_thresholds(40, 50, 95, config)
    assert result is True