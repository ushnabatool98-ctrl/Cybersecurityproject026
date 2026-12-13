import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from parser import read_logs

def test_read_logs():
    file_path = Path(__file__).resolve().parents[1] / "data" / "sample_logs.csv"

    logs = read_logs(file_path)

    assert len(logs) > 0
    assert "username" in logs[0]
    assert "ip_address" in logs[0]

    print("Parser test passed!")

if __name__ == "__main__":
    test_read_logs()
