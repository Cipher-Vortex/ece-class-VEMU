
arr = list(map(int, input("Enter array elements: ").split()))

largest = arr[0]
second = -999999

for x in arr:
    if x > largest:
        second = largest
        largest = x
    elif x > second and x != largest:
        second = x

# print("Second Largest:", second)
