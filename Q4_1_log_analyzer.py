# Name: Priyanshu Kumar
# ERP/Roll No.: RU-25-11046
# Unit: 4 | Question: 4.1

from collections import Counter
from datetime import datetime
import re
from pathlib import Path

folder = Path(__file__).resolve().parent
log_file = folder / "server.log"
report_file = folder / "report.txt"
audit_file = folder / "audit.txt"

sample_lines = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:02:00 INFO User login completed",
    "2026-12-01 09:03:00 WARNING High memory usage detected",
    "2026-12-01 09:04:00 ERROR Database connection failed",
    "2026-12-01 09:05:00 INFO Retrying database connection",
    "2026-12-01 09:06:00 INFO Database connection restored",
    "2026-12-01 09:07:00 WARNING Disk space is low",
    "2026-12-01 09:08:00 INFO Backup process started",
    "2026-12-01 09:09:00 INFO Backup process completed",
    "2026-12-01 09:10:00 ERROR File permission denied",
    "2026-12-01 09:11:00 INFO User logout completed",
    "2026-12-01 09:12:00 WARNING CPU usage is high",
    "2026-12-01 09:13:00 INFO Monitoring service active",
    "2026-12-01 09:14:00 INFO New request received",
    "2026-12-01 09:15:00 ERROR Request processing failed",
    "2026-12-01 09:16:00 INFO Request processing restarted",
    "2026-12-01 09:17:00 WARNING Network latency detected",
    "2026-12-01 09:18:00 INFO Network connection stable",
    "2026-12-01 09:19:00 INFO Server health check passed",
    "2026-12-01 09:20:00 ERROR Service unavailable"
]

with open(log_file, "w", encoding="utf-8") as file:
    file.write("\n".join(sample_lines) + "\n")

with open(log_file, "r", encoding="utf-8") as file:
    lines = file.readlines()

text = "".join(lines)
levels = Counter()
for line in lines:
    match = re.search(r"\b(INFO|WARNING|ERROR)\b", line)
    if match:
        levels[match.group(1)] += 1

words = re.findall(r"\b[a-zA-Z]+\b", text.lower())
top_words = Counter(words).most_common(5)
report = [
    "SERVER LOG ANALYSIS REPORT",
    f"Total lines: {len(lines)}",
    f"Total words: {len(words)}",
    f"Total characters: {len(text)}",
    f"INFO: {levels['INFO']}",
    f"WARNING: {levels['WARNING']}",
    f"ERROR: {levels['ERROR']}",
    "Top 5 frequent words: " + ", ".join(f"{w} ({c})" for w, c in top_words)
]
with open(report_file, "w", encoding="utf-8") as file:
    file.write("\n".join(report) + "\n")

with open(audit_file, "a", encoding="utf-8") as file:
    file.write(f"Executed at: {datetime.now().isoformat(timespec='seconds')}\n")

print("\n".join(report))
print("Created:", log_file.name, report_file.name, audit_file.name)
