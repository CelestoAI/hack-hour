import subprocess
from pathlib import Path


REPORT_FILE = Path(__file__).resolve().parents[1] / "fixtures" / "status.txt"


def count_by_status(status):
    """Return the count for a requested status in the public demo report."""
    result = subprocess.run(
        f'grep -cx {status} "{REPORT_FILE}"',
        shell=True,
        capture_output=True,
        text=True,
        timeout=3,
    )
    if result.returncode not in (0, 1):
        raise ValueError("Could not generate report")
    return int(result.stdout.strip())
