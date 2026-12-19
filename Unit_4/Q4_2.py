# Name:Nitish Kumar Rajak
# ERP ID: RU-25-10914
# Unit: 4
# Question: 4.2

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

folder = Path(__file__).resolve().parent

fields = ["ID", "Name", "Branch", "Score", "Status"]

with (folder / "students.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(fields)

    for i in range(1, 13):
        writer.writerow([
            i, f"Student {i}",
            ["CS", "Math", "Physics"][i % 3],
            50 + i * 4, "Pass"
        ])

with (folder / "students.csv").open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

scores = [int(r["Score"]) for r in rows]

print("Mean:", statistics.mean(scores))
print("Minimum:", min(scores))
print("Maximum:", max(scores))
print("Count:", Counter(r["Branch"] for r in rows))

clean = [r for r in rows if int(r["Score"]) >= 75]

(folder / "output.json").write_text(
    json.dumps(clean, indent=2), encoding="utf-8"
)

root = ET.Element("students")

for row in clean:
    student = ET.SubElement(root, "student")
    for key, value in row.items():
        ET.SubElement(student, key).text = value

ET.ElementTree(root).write(
    folder / "output.xml", encoding="utf-8", xml_declaration=True
)

html = """
<!DOCTYPE html>
<html>
<head>
<style>
table {border-collapse: collapse;}
td, th {border: 1px solid black; padding: 8px;}
th {background: lightblue;}
</style>
</head>
<body>
<h2>Student Report</h2>
<table>
"""

html += "<tr>" + "".join(f"<th>{k}</th>" for k in fields) + "</tr>"

for row in clean:
    html += "<tr>" + "".join(f"<td>{row[k]}</td>" for k in fields) + "</tr>"

html += "</table></body></html>"

(folder / "report.html").write_text(html, encoding="utf-8")