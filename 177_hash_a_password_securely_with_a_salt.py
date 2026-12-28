# Question 177: Hash a password securely with a salt.

import hashlib
import os
salt = os.urandom(16)
print(hashlib.pbkdf2_hmac("sha256", b"my-password", salt, 600000).hex())
