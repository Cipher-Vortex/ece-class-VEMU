# Right Rotation by 1 Position

arr = list(map(int, input("Enter array elements: ").split()))

last = arr[-1]
for i in range(len(arr) - 1, 0, -1):
    arr[i] = arr[i - 1]
arr[0] = last

print("Right Rotated:", arr)
