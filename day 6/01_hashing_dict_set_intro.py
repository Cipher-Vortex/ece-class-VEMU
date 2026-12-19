


# Introduction to Hashing, Dictionary & Set (Key-Value Storage)

# 1. Dictionary: Key -> Value mapping with O(1) average lookup
student = {"name": "Aarav", "age": 20, "course": "DSA"}
print("Name:", student["name"])
print("Grade (safe get):", student.get("grade", "Not Assigned"))

# Add / Update key-value pair
student["grade"] = "A"
print("Updated dict:", student)

# 2. Set: Stores unique keys only (O(1) membership check)
nums = [10, 20, 10, 30, 20, 40]
unique_nums = set(nums)
print("Unique set:", unique_nums)
print("Is 30 in set?", 30 in unique_nums)

# 3. How hashing works under the hood
print("Hash of 'apple':", hash("apple"))
print("Hash of 'student':", hash(student["name"][0]))
