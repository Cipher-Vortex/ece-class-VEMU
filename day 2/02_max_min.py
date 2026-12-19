# Maximum and Minimum Elements

arr = list(map(int, input("Enter array elements: ").split()))

maximum = arr[0]
minimum = arr[0]

for x in arr:
    if x > maximum:
        maximum = x
    if x < minimum:
        minimum = x

print("Maximum:", maximum)
print("Minimum:", minimum)
