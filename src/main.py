from pathlib import Path
from parser import read_logs
from detection import detect_threats
from alert_manager import save_alerts

BASE_DIR = Path(__file__).resolve().parent.parent

log_file = BASE_DIR / "data" / "sample_logs.csv"
result_file = BASE_DIR / "results" / "alerts.csv"

print("================================")
print("     SECURITY LOG ANALYZER")
print("================================")

logs = read_logs(log_file)

print("Total logs:", len(logs))

alerts = detect_threats(logs)

print("Total alerts:", len(alerts))

for alert in alerts:
    print(alert)

save_alerts(alerts, result_file)

print("Analysis completed!")
