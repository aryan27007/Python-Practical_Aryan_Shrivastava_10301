# Aryan Shrivastava
# RU-25-10301
# aryan.shrivastava@rungta.org

import random
from datetime import datetime, timedelta

random.seed(7)

messages = {
    "INFO": ["User login successful", "Request processed", "Cache refreshed", "Service started", "Backup completed"],
    "WARNING": ["High memory usage detected", "Slow response from database", "Disk space running low"],
    "ERROR": ["Database connection failed", "Request timeout occurred", "Null reference in handler"],
}

start = datetime(2026, 12, 1, 8, 0, 0)
with open("server.log", "w") as log_file:
    for i in range(24):
        stamp = (start + timedelta(minutes=7 * i)).strftime("%Y-%m-%d %H:%M:%S")
        level = random.choices(["INFO", "WARNING", "ERROR"], weights=[5, 3, 2])[0]
        log_file.write(f"{stamp} {level} {random.choice(messages[level])}\n")

total_lines = 0
total_words = 0
total_chars = 0
levels = {"INFO": 0, "WARNING": 0, "ERROR": 0}
word_freq = {}

with open("server.log", "r") as log_file:
    for line in log_file:
        total_lines += 1
        total_chars += len(line)
        parts = line.split()
        total_words += len(parts)
        for level in levels:
            if level in parts:
                levels[level] += 1
        for word in parts[3:]:
            key = word.lower()
            word_freq[key] = word_freq.get(key, 0) + 1

top_words = sorted(word_freq.items(), key=lambda item: (-item[1], item[0]))[:5]

with open("report.txt", "w") as report:
    report.write("SERVER LOG REPORT\n")
    report.write("=" * 30 + "\n")
    report.write(f"Total lines      : {total_lines}\n")
    report.write(f"Total words      : {total_words}\n")
    report.write(f"Total characters : {total_chars}\n\n")
    for level, count in levels.items():
        report.write(f"{level:<8}: {count}\n")
    report.write("\nTop 5 message words:\n")
    for word, count in top_words:
        report.write(f"  {word:<12}{count}\n")

with open("audit.txt", "a") as audit:
    audit.write(f"Report generated at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

with open("report.txt", "r") as report:
    print(report.read())
