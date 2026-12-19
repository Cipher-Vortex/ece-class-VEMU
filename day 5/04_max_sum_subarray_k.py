# Maximum Sum Subarray of Size K

arr = list(map(int, input("Enter array elements: ").split()))
k = int(input("Enter window size k: "))

if k > len(arr) or k <= 0:
    print("Invalid window size")
else:
    window_sum = sum(arr[:k])
    max_sum = window_sum
    best_start = 0

    for i in range(k, len(arr)):
        window_sum += arr[i] - arr[i - k]
        if window_sum > max_sum:
            max_sum = window_sum
            best_start = i - k + 1

    print("Max sum:", max_sum)
    print("Subarray:", arr[best_start:best_start + k])
