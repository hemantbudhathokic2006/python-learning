# Question 028: Count the vowels in a text.

text = input("Text: ").lower()
count = sum(1 for ch in text if ch in "aeiou")
print("Vowels =", count)
