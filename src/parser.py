import csv

def read_logs(file_path):
    logs = []

    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            logs.append(row)

    return logs
