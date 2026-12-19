# Searching in Sorted Arrays (Check if Target Exists & Insert Position)

arr = list(map(int, input("Enter sorted array elements: ").split()))
target = int(input("Enter target: "))

low = 0
high = len(arr) - 1
pos = len(arr)

while low <= high:
    mid = (low + high) // 2
    if arr[mid] >= target:
        pos = mid
        high = mid - 1
    else:
        low = mid + 1

print("Target position / Insert index:", pos)
