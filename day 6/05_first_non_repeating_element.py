# First Non-Repeating Element in an Array (Using Hashing)

arr = list(map(int, input("Enter array elements: ").split()))

freq = {}
for x in arr:
    freq[x] = freq.get(x, 0) + 1

ans = None
for x in arr:
    if freq[x] == 1:
        ans = x
        break

print("First non-repeating element:", ans if ans is not None else "None")
