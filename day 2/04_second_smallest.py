# Second-Smallest Element

arr = list(map(int, input("Enter array elements: ").split()))

smallest = arr[0]
second = 999999

for x in arr:
    if x < smallest:
        second = smallest
        smallest = x
    elif x < second and x != smallest:
        second = x

print("Second Smallest:", second)
