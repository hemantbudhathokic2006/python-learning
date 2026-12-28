# Question 170: Count lines, words and characters in a file.

from pathlib import Path
p = Path("count.txt")
p.write_text("one two\nthree four five\n")
text = p.read_text()
print(len(text.splitlines()), len(text.split()), len(text))
