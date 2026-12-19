arr = list(map(int, input("Enter array elements: ").split()))
n = len(arr)

max_sum = float("-inf")
best_range = (0, 0)

for start in range(n):
    cur_sum = 0
    for end in range(start, n):
        cur_sum += arr[end]
        if cur_sum > max_sum:
            max_sum = cur_sum
            best_range = (start, end)

s, e = best_range
print("Max subarray sum:", max_sum)
print("Subarray:", arr[s:e + 1])
