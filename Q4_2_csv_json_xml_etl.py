# Name: Priyanshu Kumar
# ERP/Roll No.: RU-25-11046
# Unit: 4 | Question: 4.2

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from collections import Counter
from html import escape
from pathlib import Path

folder = Path(__file__).resolve().parent
csv_path = folder / "students.csv"
json_path = folder / "students_cleaned.json"
xml_path = folder / "students_cleaned.xml"
html_path = folder / "students_report.html"

sample = [
    ["ID", "Name", "Branch", "Score", "Status"],
    ["1", "Aarav", "CSE", "88", "Active"],
    ["2", "Meera", "IT", "76", "Active"],
    ["3", "Kabir", "CSE", "91", "Active"],
    ["4", "Anaya", "ECE", "67", "Active"],
    ["5", "Rohan", "IT", "54", "Inactive"],
    ["6", "Isha", "CSE", "82", "Active"],
    ["7", "Dev", "ECE", "73", "Active"],
    ["8", "Sara", "IT", "95", "Active"],
    ["9", "Arjun", "CSE", "61", "Inactive"],
    ["10", "Diya", "ECE", "79", "Active"],
    ["11", "Neil", "IT", "86", "Active"],
    ["12", "Tara", "CSE", "48", "Inactive"]
]
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(sample)

with open(csv_path, newline="", encoding="utf-8") as f:
    records = list(csv.DictReader(f))

for row in records:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

scores = [r["Score"] for r in records]
groups = {}
for branch in sorted({r["Branch"] for r in records}):
    vals = [r["Score"] for r in records if r["Branch"] == branch]
    groups[branch] = {"count": len(vals), "mean": round(statistics.mean(vals), 2),
                      "min": min(vals), "max": max(vals)}
cleaned = [r for r in records if r["Score"] >= 60 and r["Status"] == "Active"]

summary = {"overall": {"count": len(scores), "mean": round(statistics.mean(scores), 2),
                       "min": min(scores), "max": max(scores)},
           "by_branch": groups, "filtered_records": cleaned}
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=4)

root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write(xml_path, encoding="utf-8", xml_declaration=True)

headers = ["ID", "Name", "Branch", "Score", "Status"]
html_rows = "".join("<tr>" + "".join(f"<td>{escape(str(r[h]))}</td>" for h in headers) + "</tr>" for r in cleaned)
html = """<!DOCTYPE html><html><head><meta charset="utf-8"><title>Student Report</title>
<style>body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:100%}
th,td{border:1px solid #aaa;padding:9px;text-align:left}th{background:#24476b;color:white}
tr:nth-child(even){background:#eef3f8}</style></head><body><h1>Cleaned Student Report</h1>
<table><tr>""" + "".join(f"<th>{h}</th>" for h in headers) + "</tr>" + html_rows + "</table></body></html>"
html_path.write_text(html, encoding="utf-8")

print("Overall summary:", summary["overall"])
print("Branch summary:", groups)
print(f"Records retained (Score >= 60 and Active): {len(cleaned)}")
print("Created:", csv_path.name, json_path.name, xml_path.name, html_path.name)
