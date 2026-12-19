# Grouping Anagrams Using a Dictionary

words = input("Enter words (space-separated): ").split()

groups = {}
for w in words:
    key = "".join(sorted(w))  # Canonical sorted signature
    if key not in groups:
        groups[key] = []
    groups[key].append(w)

print("Anagram groups:", list(groups.values()))
