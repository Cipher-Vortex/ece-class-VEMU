# Two-Pointer Technique (Left and Right Pointers Moving Inward)

arr = list(map(int, input("Enter array elements: ").split()))

left = 0
right = len(arr) - 1

while left <= right:
    print(f"Left[{left}]={arr[left]}, Right[{right}]={arr[right]}")
    left += 1
    right -= 1
