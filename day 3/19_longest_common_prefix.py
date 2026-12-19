# Longest Common Prefix

words = input("Enter words separated by space: ").split()

prefix = words[0]
for w in words[1:]:
    while not w.startswith(prefix):
        prefix = prefix[:-1]
        if not prefix:
            break

print("Longest Common Prefix:", prefix)
