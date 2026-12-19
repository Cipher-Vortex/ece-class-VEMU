# Average of All Subarrays of Size K

arr = list(map(int, input("Enter array elements: ").split()))
k = int(input("Enter window size k: "))

if k > len(arr) or k <= 0:
    print("Invalid window size")
else:
    window_sum = sum(arr[:k])
    averages = [round(window_sum / k, 2)]

    for i in range(k, len(arr)):
        window_sum += arr[i] - arr[i - k]
        averages.append(round(window_sum / k, 2))

    print("Averages:", averages)
