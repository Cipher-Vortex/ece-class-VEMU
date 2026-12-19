# Maximum Consecutive Ones (Basic + At Most K Flips with Variable Window)

arr = list(map(int, input("Enter binary array (0s and 1s): ").split()))
k = int(input("Enter max flips allowed (0 for basic): "))

left = 0
zeros = 0
max_ones = 0

for right in range(len(arr)):
    if arr[right] == 0:
        zeros += 1

    while zeros > k:
        if arr[left] == 0:
            zeros -= 1
        left += 1

    max_ones = max(max_ones, right - left + 1)

print("Max consecutive ones:", max_ones)
