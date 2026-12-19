# Removing Duplicates from Sorted Array (Using Two Pointers)

arr = list(map(int, input("Enter sorted array elements: ").split()))

write = 1
for read in range(1, len(arr)):
    if arr[read] != arr[read - 1]:
        arr[write] = arr[read]
        write += 1

print("Unique elements:", arr[:write])
