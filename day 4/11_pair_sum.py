# Pair Sum Problem (All Pairs with Given Sum in Unsorted Array)

arr = list(map(int, input("Enter array elements: ").split()))
target = int(input("Enter target sum: "))
seen = set()
pairs = []
for x in arr:
    need = target - x
    if need in seen:
        pairs.append((need, x))
    seen.add(x)
print("Pairs:", pairs)
