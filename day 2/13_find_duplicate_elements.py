# Finding Duplicate Elements

arr = list(map(int, input("Enter array elements: ").split()))

seen = []
duplicates = []

for x in arr:
    if x in seen and x not in duplicates:
        duplicates.append(x)
    else:
        seen.append(x)

print("Duplicates:", duplicates)
