# Question 112: Reverse the digits of a number.

n, rev = 12345, 0
while n:
    rev = rev * 10 + n % 10
    n //= 10
print(rev)
