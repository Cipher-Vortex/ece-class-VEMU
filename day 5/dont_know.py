arr = list(map(int, input("Enter array elements: ").split()))

total_sum = sum(arr)
left_sum = 0
eq_idx = -1

for i in range(len(arr)):
    right_sum = total_sum - left_sum - arr[i]
    if left_sum == right_sum:
        eq_idx = i
        break
    left_sum += arr[i]

print("Dont know:", eq_idx)
