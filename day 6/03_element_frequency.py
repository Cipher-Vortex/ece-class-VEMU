
# Element Frequency in an Array

arr = list(map(int, input("Enter array elements: ").split()))

freq = {}
for x in arr:
    freq[x] = freq.get(x, 0) + 1

print("Element frequencies:")
for num, count in freq.items():
    print(f"  {num} -> {count} time(s)")
