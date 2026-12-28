# Question 027: Check whether a word is a palindrome.

word = input("Word: ").lower()
print("Palindrome" if word == word[::-1] else "Not palindrome")
