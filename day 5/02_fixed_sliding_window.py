# Fixed-Size Sliding Window (Print All Window Sums of Size K)

arr = list(map(int, input("Enter array elements: ").split()))
k = int(input("Enter window size k: "))

if k > len(arr) or k <= 0:
    print("Invalid window size")
else:
    window_sum = sum(arr[:k])
    results = [window_sum]

    for right in range(k, len(arr)):
        window_sum += arr[right] - arr[right - k]
        results.append(window_sum)

    print("All window sums:", results)
