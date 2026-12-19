# First and Last Occurrence in a Sorted Array

arr = list(map(int, input("Enter sorted array elements: ").split()))
target = int(input("Enter target: "))

first = -1
low, high = 0, len(arr) - 1
while low <= high:
    mid = (low + high) // 2
    if arr[mid] == target:
        first = mid
        high = mid - 1
    elif arr[mid] < target:
        low = mid + 1
    else:
        high = mid - 1

last = -1
low, high = 0, len(arr) - 1
while low <= high:
    mid = (low + high) // 2
    if arr[mid] == target:
        last = mid
        low = mid + 1
    elif arr[mid] < target:
        low = mid + 1
    else:
        high = mid - 1

print("First Occurrence:", first)
print("Last Occurrence:", last)
