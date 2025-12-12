# storage.py
# save student data to CSV

import csv
from typing import List

CSV_FILE = "grades.csv"

def save_student(name: str, scores: List[int], grade: str) -> None:
    """Append student record to CSV file."""
    with open(CSV_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        # pad scores so there are always 4 columns
        while len(scores) < 4:
            scores.append("")
        writer.writerow([name] + scores + [grade])
