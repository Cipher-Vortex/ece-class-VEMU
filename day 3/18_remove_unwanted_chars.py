# Removing Unwanted Characters (keep only letters and digits)

s = input("Enter a string: ")

cleaned = ""
for ch in s:
    if ch.isalnum():
        cleaned += ch

print("Cleaned String:", cleaned)
