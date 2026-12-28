# Question 109: Convert seconds into hours, minutes and seconds.

h, rem = divmod(7384, 3600)
m, s = divmod(rem, 60)
print(h, m, s)
