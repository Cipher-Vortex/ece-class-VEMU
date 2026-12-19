# Frequency Counting

arr = list(map(int, input("Enter array elements: ").split()))

freq = {}
for x in arr:
    if x in freq:
        freq[x] += 1
    else:
        freq[x] = 1

print("Frequencies:", freq)
