# Question 132: Compress a string using run-length encoding.

from itertools import groupby
print("".join(f"{k}{len(list(g))}" for k, g in groupby("aaabccdddd")))
