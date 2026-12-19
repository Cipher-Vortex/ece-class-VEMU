# First Non-Repeating Character

s = input("Enter a string: ")

freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

first_non_rep = None
for ch in s:
    if freq[ch] == 1:
        first_non_rep = ch
        break

print("First Non-Repeating Character:", first_non_rep)
