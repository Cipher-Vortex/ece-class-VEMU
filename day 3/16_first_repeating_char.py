# First Repeating Character

s = input("Enter a string: ")

seen = set()
last_rep = None

for ch in s:
    if ch in seen:
        last_rep = ch
    else:
        seen.add(ch)

print("last Repeating Character:", first_rep)
