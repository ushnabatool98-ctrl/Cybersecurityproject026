from collections import Counter

def detect_threats(logs):
    alerts = []

    failed_attempts = Counter()
    ip_activity = Counter()
    successful_after_failures = set()

    for log in logs:
        username = log["username"]
        ip = log["ip_address"]
        event = log["event_type"]
        status = log["status"]

        ip_activity[ip] += 1

        if event == "login" and status == "failed":
            failed_attempts[(username, ip)] += 1

        if event == "login" and status == "success":
            if failed_attempts[(username, ip)] >= 3:
                successful_after_failures.add((username, ip))

        if event == "access" and status == "denied":
            alerts.append({
                "username": username,
                "ip_address": ip,
                "alert": "Unauthorized Access Attempt",
                "severity": "Medium"
            })

    for (username, ip), count in failed_attempts.items():
        if count >= 3:
            alerts.append({
                "username": username,
                "ip_address": ip,
                "alert": "Multiple Failed Login Attempts",
                "severity": "High"
            })

    for username, ip in successful_after_failures:
        alerts.append({
            "username": username,
            "ip_address": ip,
            "alert": "Successful Login After Repeated Failures",
            "severity": "Critical"
        })

    for ip, count in ip_activity.items():
        if count >= 5:
            alerts.append({
                "username": "Multiple Users",
                "ip_address": ip,
                "alert": "Unusual Activity Volume",
                "severity": "Medium"
            })

    return alerts
