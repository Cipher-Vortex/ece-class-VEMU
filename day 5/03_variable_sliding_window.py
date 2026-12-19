# Variable-Size Sliding Window (Expansion & Contraction)
# Problem: Smallest subarray length with sum >= target

arr = list(map(int, input("Enter positive array elements: ").split()))
target = int(input("Enter target sum: "))

left = 0
window_sum = 0
min_len = float("inf")

for right in range(len(arr)):
    window_sum += arr[right]  # Expand window to the right

    while window_sum >= target:  # Contract window from the left
        min_len = min(min_len, right - left + 1)
        window_sum -= arr[left]
        left += 1

print("Smallest subarray length:", 0 if min_len == float("inf") else min_len)
