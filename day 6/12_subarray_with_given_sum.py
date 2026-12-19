arr = list(map(int, input("Enter array elements: ").split()))
target = int(input("Enter target sum: "))

prefix_index = {0: -1}  # prefix_sum -> earliest index
cur_sum = 0
found = None

for i, x in enumerate(arr):
    cur_sum += x
    need = cur_sum - target
    if need in prefix_index:
        found = (prefix_index[need] + 1, i)
        break
    if cur_sum not in prefix_index:
        prefix_index[cur_sum] = i

if found:
    s, e = found
    print(f"Subarray found at indices [{s}..{e}]:", arr[s:e + 1])
else:
    print("No subarray with given sum")
