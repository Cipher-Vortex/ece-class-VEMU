# Introduction to Sliding Window (Fixed Window vs Brute Force Idea)

arr = list(map(int, input("Enter non-negative array elements: ").split()))
k = int(input("Enter window size k: "))

# if any(x < 0 for x in arr):
#     print("Negative numbers are not allowed")
if k > len(arr) or k <= 0:
    print("Invalid window size")
else:
    # 1. Brute Force Method: O(n * k)
    print("\n--- Brute Force O(n * k) ---")
    for start in range(len(arr) - k + 1):
        bf_sum = 0
        for j in range(start, start + k):
            bf_sum += arr[j]
        print(f"Window [{start}..{start+k-1}] = {arr[start:start+k]} -> sum = {bf_sum}")

    # 2. Sliding Window Method: O(n)
    print("\n--- Sliding Window O(n) ---")
    window_sum = sum(arr[:k])
    print(f"Initial window [0..{k-1}] = {arr[:k]} -> sum = {window_sum}")

    for i in range(k, len(arr)):
        leaving = arr[i - k]
        entering = arr[i]
        window_sum = window_sum - leaving + entering
        print(f"Slide [{i-k+1}..{i}] (-{leaving}, +{entering}) -> sum = {window_sum}")
