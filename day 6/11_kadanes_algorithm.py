# Maximum Subarray Sum (Kadane's Algorithm - O(n))

arr = list(map(int, input("Enter array elements: ").split()))

cur_sum = arr[0]
max_sum = arr[0]
temp_start = 0
best_start = 0
best_end = 0

for i in range(1, len(arr)):
    if arr[i] > cur_sum + arr[i]:
        cur_sum = arr[i]
        temp_start = i  # Start a fresh subarray at i
    else:
        cur_sum += arr[i]  # Extend the current subarray

    if cur_sum > max_sum:
        max_sum = cur_sum
        best_start = temp_start
        best_end = i

print("Max subarray sum:", max_sum)
print("Best subarray:", arr[best_start:best_end + 1])
