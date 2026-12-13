# Security Log Analyzer and Automated Alert System

## 1. Project Description

The Security Log Analyzer is a Python-based cybersecurity project that analyzes security log files and identifies potentially suspicious activities using predefined detection rules.

The system reads log data from a CSV file, checks for possible security threats, generates alerts, and saves the results in another CSV file.

## 2. Project Objectives

- Analyze security log files.
- Identify suspicious login activities.
- Detect unauthorized access attempts.
- Identify unusual activity from IP addresses.
- Generate and save security alerts.

## 3. Technologies Used

- **Python:** Main programming language.
- **CSV:** Reads log files and stores generated alerts.
- **Counter:** Counts login attempts and IP activity.
- **Pathlib:** Manages project file paths.
- **OS Module:** Creates directories for storing results.
- **Visual Studio Code:** Development environment.

## 4. Detection Rules

The system uses four detection rules:

1. **Multiple Failed Login Attempts:** Detects three or more failed login attempts from the same username and IP address.
2. **Successful Login After Repeated Failures:** Detects a successful login after three or more failed attempts.
3. **Unauthorized Access Attempt:** Detects access events with a denied status.
4. **Unusual Activity Volume:** Detects five or more events from the same IP address.

## 5. Project Structure

```text
Security-Log-Analyzer/
│
├── src/
│   ├── main.py
│   ├── parser.py
│   ├── detection.py
│   └── alert_manager.py
│
├── data/
│   └── sample_logs.csv
│
├── results/
│   └── alerts.csv
│
├── tests/
│   ├── test_parser.py
│   └── test_detection.py
│
├── research/
│   ├── research_notes.md
│   └── references.md
│
├── screenshots/
│
├── .gitignore
├── README.md
└── requirements.txt
```

## 6. How to Run the Project

### Step 1: Install Python

Make sure Python 3.14 or a compatible version is installed.

### Step 2: Open the Project

Open the project folder in Visual Studio Code.

### Step 3: Run the Analyzer

Open the terminal and execute:

```powershell
py -3.14 src/main.py
```

### Step 4: View the Results

Generated security alerts are saved in:

```text
results/alerts.csv
```

## 7. How to Run Tests

Run the parser test:

```powershell
py -3.14 tests/test_parser.py
```

Run the detection test:

```powershell
py -3.14 tests/test_detection.py
```

## 8. Sample Data

The project uses synthetic CSV security logs for testing. The sample data contains login and access events with usernames, IP addresses, timestamps, and statuses.

## 9. Limitations

- Uses predefined detection rules.
- Does not use machine learning.
- Does not monitor logs in real time.
- Detects unusual activity using a basic event-count threshold.
- Generated alerts require human review.

## 10. Future Improvements

- Add a graphical user interface.
- Implement real-time log monitoring.
- Improve detection with time-based analysis.
- Generate detailed security reports.
- Add more detection rules.

## 11. Author

Developed as an academic cybersecurity project.

## 12. Disclaimer

This project is developed for educational purposes. It uses synthetic sample logs and should only be tested with authorized data.