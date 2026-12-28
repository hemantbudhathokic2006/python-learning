# Question 148: Group words by their first letter.

groups = {}
for w in ["apple", "banana", "avocado", "cherry"]:
    groups.setdefault(w[0], []).append(w)
print(groups)
