# Binary Search (on Sorted Array)

arr = list(map(int, input("Enter sorted array elements: ").split()))
target = int(input("Enter target: "))

found = -1
low = 0
high = len(arr) - 1

while low <= high:
    mid = (low + high) // 2
    if arr[mid] == target:
        found = mid
        break
    elif arr[mid] < target:
        low = mid + 1
    else:
        high = mid - 1

print("Index:", found)
