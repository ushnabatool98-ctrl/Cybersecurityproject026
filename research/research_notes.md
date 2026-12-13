
# Security Log Analyzer - Research Notes

## 1. Project Overview

The Security Log Analyzer is a Python-based project that analyzes security logs and identifies suspicious activities. It uses predefined rules to detect possible security threats and generates alerts.

## 2. Technologies Used

- **Python:** Main programming language used to develop the project.
- **CSV:** Used to read security logs and save generated alerts.
- **Python Counter:** Used to count failed login attempts and activities from IP addresses.
- **Pathlib:** Used to manage project file paths.
- **OS Module:** Used to create the results directory if it does not exist.
- **VS Code:** Used as the development environment.

## 3. Detection Rules

The system uses four rules to identify suspicious activities:

1. **Multiple Failed Login Attempts:** Detects three or more failed login attempts from the same username and IP address.
2. **Successful Login After Repeated Failures:** Detects a successful login after three or more failed attempts.
3. **Unauthorized Access Attempt:** Detects access events with a denied status.
4. **Unusual Activity Volume:** Detects five or more events from the same IP address.

## 4. Data Source

The project uses synthetic sample security logs created for educational and testing purposes. No real user or confidential data is used.

## 5. Testing

The project includes separate test files:

- `test_parser.py` checks whether security logs are read correctly.
- `test_detection.py` checks whether the detection rules identify suspicious activities.

## 6. Limitations

- Detection is based on predefined rules.
- Unusual activity is identified using a basic event-count threshold.
- The system does not use machine learning.
- The system does not monitor logs in real time.
- Generated alerts require human review.

## 7. Future Improvements

- Develop a graphical dashboard.
- Add real-time log monitoring.
- Improve detection using time-based rules.
- Generate detailed security reports.
- Add more security detection rules.
