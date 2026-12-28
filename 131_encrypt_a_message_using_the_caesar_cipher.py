# Question 131: Encrypt a message using the Caesar cipher.

def caesar(text, k):
    out = ""
    for c in text:
        if c.isalpha():
            base = ord("A") if c.isupper() else ord("a")
            c = chr((ord(c) - base + k) % 26 + base)
        out += c
    return out

print(caesar("Hello", 3))
