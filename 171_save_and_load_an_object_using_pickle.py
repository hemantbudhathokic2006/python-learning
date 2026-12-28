# Question 171: Save and load an object using pickle.

import pickle
with open("data.pkl", "wb") as f:
    pickle.dump({"score": 90}, f)
with open("data.pkl", "rb") as f:
    print(pickle.load(f))  # only load pickle files you trust
