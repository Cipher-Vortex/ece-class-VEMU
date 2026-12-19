# Two Sum in Sorted Array (Sort First + Left & Right Pointers)

arr = sorted(map(int, input("Enter array elements: ").split()))
target = int(input("Enter target sum: "))
print("Sorted array:", arr)

left = 0
right = len(arr) - 1
found = False

while left < right:
    current_sum = arr[left] + arr[right]
    if current_sum == target:
        print("Pair found:", arr[left], arr[right])
        found = True
        break
    elif current_sum < target:
        left += 1
    else:
        right -= 1

if not found:
    print("No pair found")
