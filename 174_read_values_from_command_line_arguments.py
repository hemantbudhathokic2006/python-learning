# Question 174: Read values from command-line arguments using argparse.

import argparse
parser = argparse.ArgumentParser()
parser.add_argument("--name", default="Student")
args = parser.parse_args()
print("Hello", args.name)
