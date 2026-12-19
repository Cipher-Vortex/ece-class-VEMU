# Subarray Sum Calculation (Count Subarrays with Sum == Target using Prefix Sum)

arr = list(map(int, input("Enter array elements: ").split()))
target = int(input("Enter target sum: "))

prefix_count = {0: 1}
cur_sum = 0
count = 0

for x in arr:
    cur_sum += x
    need = cur_sum - target
    if need in prefix_count:
        count += prefix_count[need]
    prefix_count[cur_sum] = prefix_count.get(cur_sum, 0) + 1

print("Subarrays with target sum:", count)
