# Question 096: Build a contact book that saves to a JSON file.

import json
import os
FILE = "contacts.json"
contacts = {}
if os.path.exists(FILE):
    with open(FILE) as f:
        contacts = json.load(f)
name = input("Name: ")
contacts[name] = input("Phone: ")
with open(FILE, "w") as f:
    json.dump(contacts, f, indent=2)
print(contacts)
