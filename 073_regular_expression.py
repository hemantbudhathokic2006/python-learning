# Question 073: Find email addresses and validate a phone number using regex.

import re
text = "Contact: test@example.com, support@demo.org"
print(re.findall(r"[\w.+-]+@[\w-]+\.\w+", text))
print(bool(re.fullmatch(r"\d{10}", "9800000000")))
