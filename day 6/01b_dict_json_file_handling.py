import json
import os

json_path = os.path.join(os.path.dirname(__file__), "students.json")

# 1. Read JSON file into a Python dictionary
with open(json_path, "r", encoding="utf-8") as f:
    data = json.load(f)

# print("Department:", data["department"])
# print("Course:", data["course"])
print("Students:")
for s in data["students"]:
    print(f"  {s['roll_no']} | {s['name']} (Grade: {s['grade']})")

# 2. Collect unique completed topics using a Set
all_topics = set()
for s in data["students"]:
    all_topics.update(s["topics_completed"])
print("\nUnique topics completed:", all_topics)

# 3. Update dictionary and write back to JSON file
data["total_students"] = len(data["students"])
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)

print("Updated students.json successfully!")
