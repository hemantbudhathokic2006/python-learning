# Question 184: Validate an email address using regex.

import re
print(bool(re.fullmatch(r"[\w.+-]+@[\w-]+\.\w+", "test@example.com")))
