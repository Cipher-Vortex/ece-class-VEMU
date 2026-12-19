# Plain Text (.txt) File Handling (Read, Write & Append)

import os

txt_path = os.path.join(os.path.dirname(__file__), "students.txt")

# 1. Read plain text file line by line
print("Reading students.txt:")
with open(txt_path, "r", encoding="utf-8") as f:
    for line_num, line in enumerate(f, start=1):
        print(f"  Line {line_num}: {line.strip()}")

# 2. Write a new summary file using 'w' mode (overwrites if exists)
summary_path = os.path.join(os.path.dirname(__file__), "students_summary.txt")
with open(summary_path, "w", encoding="utf-8") as f:
    f.write("ECE Department - Day 6 Summary\n")
    f.write("Topic: Plain Text File Handling\n")

# 3. Append a line using 'a' mode (adds to end without erasing)
with open(summary_path, "a", encoding="utf-8") as f:
    f.write("Status: Completed\n")

print("\nCreated & appended to students_summary.txt:")
with open(summary_path, "r", encoding="utf-8") as f:
    print(f.read())
