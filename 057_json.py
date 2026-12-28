# Question 057: Save and load data using JSON.

import json
data = {"name": "Hemant", "skills": ["Python", "Video"]}
with open("data.json", "w") as f:
    json.dump(data, f, indent=2)
with open("data.json") as f:
    print(json.load(f))
