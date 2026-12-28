# Question 090: Filter active users from JSON data.

import json
response = '{"users": [{"name": "Ram", "active": true}, {"name": "Hari", "active": false}]}'
users = json.loads(response)["users"]
print([u["name"] for u in users if u["active"]])
