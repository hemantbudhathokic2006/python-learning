# Question 094: Generate a random secure password.

import secrets
import string
chars = string.ascii_letters + string.digits + "!@#$%"
print("".join(secrets.choice(chars) for _ in range(12)))
