# # Minimum Sum Subarray of Size K

# arr = list(map(int, input("Enter array elements: ").split()))
# k = int(input("Enter window size k: "))

# if k > len(arr) or k <= 0:
#     print("Invalid window size")
# else:
#     window_sum = sum(arr[:k])
#     min_sum = window_sum
#     best_start = 0

#     for i in range(k, len(arr)):
#         window_sum += arr[i] - arr[i - k]
#         if window_sum
#         min_sum:
#             min_sum = window_sum
#             best_start = i - k + 1

    # print("Min sum:", min_sum)
    # print("Subarray:", arr[best_start:best_start + k])
import random
num = random.randint(1,10)
print("random",num)