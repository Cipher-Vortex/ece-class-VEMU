# Duplicate Detection Using a Hash Set

arr = list(map(int, input("Enter array elements: ").split()))

seen = set()
duplicates = set()

for x in arr:
    if x in seen:
        duplicates.add(x)
    else:
        seen.add(x)

print("Contains duplicates?", len(duplicates) > 0)
print("Duplicate elements:", sorted(duplicates))
