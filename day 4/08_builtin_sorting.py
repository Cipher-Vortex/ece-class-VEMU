# Built-in Sorting (sort & sorted)

arr = list(map(int, input("Enter array elements: ").split()))

asc = sorted(arr)
desc = sorted(arr, reverse=True)

print("Ascending:", asc)
print("Descending:", desc)
