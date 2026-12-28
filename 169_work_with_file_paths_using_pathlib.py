# Question 169: Work with file paths using pathlib.

from pathlib import Path
p = Path("sample.txt")
p.write_text("Hello")
print(p.read_text(), p.suffix, p.exists())
