# Question 130: Remove punctuation from a string.

import string
print("Hello, World!".translate(str.maketrans("", "", string.punctuation)))
