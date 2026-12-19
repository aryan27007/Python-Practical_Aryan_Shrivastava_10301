# Aryan Shrivastava
# RU-25-10301
# aryan.shrivastava@rungta.org

import csv
import json
import xml.etree.ElementTree as ET

rows = [
    ("ID", "Name", "Branch", "Score", "Status"),
    (1, "Aarav", "CSE", 88, "Pass"),
    (2, "Diya", "ECE", 72, "Pass"),
    (3, "Kabir", "CSE", 45, "Pass"),
    (4, "Meera", "ME", 91, "Pass"),
    (5, "Rohan", "ECE", 33, "Fail"),
    (6, "Isha", "CSE", 67, "Pass"),
    (7, "Yash", "ME", 58, "Pass"),
    (8, "Nisha", "ECE", 79, "Pass"),
    (9, "Tanvi", "CSE", 29, "Fail"),
    (10, "Arjun", "ME", 84, "Pass"),
    (11, "Sana", "CSE", 95, "Pass"),
]

with open("students.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)

with open("students.csv", "r", newline="") as f:
    records = list(csv.DictReader(f))

for r in records:
    r["ID"] = int(r["ID"])
    r["Score"] = float(r["Score"])

scores = [r["Score"] for r in records]
print("Count:", len(scores))
print("Mean :", round(sum(scores) / len(scores), 2))
print("Min  :", min(scores))
print("Max  :", max(scores))

groups = {}
for r in records:
    groups.setdefault(r["Branch"], []).append(r["Score"])
summary = {}
for branch, vals in groups.items():
    summary[branch] = {"count": len(vals), "mean": round(sum(vals) / len(vals), 2), "min": min(vals), "max": max(vals)}
    print(branch, summary[branch])

threshold = 50
filtered = [r for r in records if r["Score"] >= threshold]
print(f"Records with score >= {threshold}: {len(filtered)}")

with open("students_clean.json", "w") as f:
    json.dump({"threshold": threshold, "summary": summary, "records": filtered}, f, indent=4)

root = ET.Element("students")
for r in filtered:
    node = ET.SubElement(root, "student", id=str(r["ID"]))
    for key in ("Name", "Branch", "Score", "Status"):
        ET.SubElement(node, key.lower()).text = str(r[key])
ET.indent(root)
ET.ElementTree(root).write("students_clean.xml", encoding="utf-8", xml_declaration=True)

headers = ["ID", "Name", "Branch", "Score", "Status"]
html = ["<!DOCTYPE html>", "<html>", "<head>", "<meta charset='utf-8'>", "<title>Student Report</title>", "<style>",
        "table { border-collapse: collapse; font-family: Arial, sans-serif; }",
        "th { background: #2c3e50; color: white; padding: 8px 14px; }",
        "td { border: 1px solid #ccc; padding: 8px 14px; text-align: center; }",
        "tr:nth-child(even) { background: #f2f2f2; }", "</style>", "</head>", "<body>",
        f"<h2>Students scoring {threshold} or above</h2>", "<table>",
        "<tr>" + "".join(f"<th>{h}</th>" for h in headers) + "</tr>"]
for r in filtered:
    html.append("<tr>" + "".join(f"<td>{r[h]:g}</td>" if h == "Score" else f"<td>{r[h]}</td>" for h in headers) + "</tr>")
html += ["</table>", "</body>", "</html>"]

with open("students_report.html", "w") as f:
    f.write("\n".join(html))

print("Files written: students.csv, students_clean.json, students_clean.xml, students_report.html")
