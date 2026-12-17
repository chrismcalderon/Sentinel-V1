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


@pytest.mark.parametrize(
    "cpu, ram, disk, expected",
    [
        (40, 50, 60, False),
        (95, 50, 60, True),
        (40, 95, 60, True),
        (40, 50, 95, True),
        (79, 50, 60, False),
        (80, 50, 60, True),
        (81, 50, 60, True),
        (40, 79, 60, False),
        (40, 80, 60, True),
        (40, 81, 60, True),
        (40, 50, 89, False),
        (40, 50, 90, True),
        (40, 50, 91, True),
        (95, 95, 60, True),
        (40, 95, 95, True),
        (95, 95, 95, True),
        (79, 79, 89, False),
    ]
)
def test_thresholds(cpu, ram, disk, expected):
    config = {
        "monitor_interval": 5,
        "cpu_threshold": 80,
        "ram_threshold": 80,
        "disk_threshold": 90
    }

    result = check_thresholds(cpu, ram, disk, config)
    assert result is expected