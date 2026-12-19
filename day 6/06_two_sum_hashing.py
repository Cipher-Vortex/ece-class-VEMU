# Two Sum Using Hashing (Returns Indices in O(n) Time)

arr = list(map(int, input("Enter array elements: ").split()))
target = int(input("Enter target sum: "))

seen = {}  # value -> index
found = None

for i, x in enumerate(arr):
    need = target - x
    if need in seen:
        found = (seen[need], i)
        break
    seen[x] = i

if found:
    i, j = found
    print(f"Pair indices: ({i}, {j}) -> values ({arr[i]} + {arr[j]} = {target})")
else:
    print("No pair found")
