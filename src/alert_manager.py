import csv
import os

def save_alerts(alerts, file_path):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    fields = [
        "username",
        "ip_address",
        "alert",
        "severity"
    ]

    with open(file_path, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()
        writer.writerows(alerts)

    print("Alerts saved successfully!")
