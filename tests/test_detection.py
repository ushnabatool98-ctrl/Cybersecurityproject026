import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from detection import detect_threats


def test_detection():
    logs = [
        {"username": "admin", "ip_address": "192.168.1.10", "event_type": "login", "status": "failed"},
        {"username": "admin", "ip_address": "192.168.1.10", "event_type": "login", "status": "failed"},
        {"username": "admin", "ip_address": "192.168.1.10", "event_type": "login", "status": "failed"},
        {"username": "admin", "ip_address": "192.168.1.10", "event_type": "login", "status": "success"},
        {"username": "user1", "ip_address": "192.168.1.20", "event_type": "access", "status": "denied"},
        {"username": "user2", "ip_address": "10.0.0.5", "event_type": "login", "status": "success"},
        {"username": "user3", "ip_address": "10.0.0.5", "event_type": "login", "status": "success"},
        {"username": "user4", "ip_address": "10.0.0.5", "event_type": "login", "status": "success"},
        {"username": "user5", "ip_address": "10.0.0.5", "event_type": "login", "status": "success"},
        {"username": "user6", "ip_address": "10.0.0.5", "event_type": "login", "status": "success"}
    ]

    alerts = detect_threats(logs)

    alert_names = [alert["alert"] for alert in alerts]

    assert "Multiple Failed Login Attempts" in alert_names
    assert "Successful Login After Repeated Failures" in alert_names
    assert "Unauthorized Access Attempt" in alert_names
    assert "Unusual Activity Volume" in alert_names

    print("All four detection rules passed!")


if __name__ == "__main__":
    test_detection()
