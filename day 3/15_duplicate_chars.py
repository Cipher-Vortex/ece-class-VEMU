# Duplicate Character Identification

s = input("Enter a string: ")

seen = []
duplicates = []

for ch in s:
    if ch in seen and ch not in duplicates:
        duplicates.append(ch)
    else:
        seen.append(ch)

unique = []
for ch in seen:
    
    if ch not in duplicates:
        unique.append(ch)

print("Unique Characters:", unique)
print("Duplicate Characters:", duplicates)
