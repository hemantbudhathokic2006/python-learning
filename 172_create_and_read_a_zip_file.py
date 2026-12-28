# Question 172: Create and read a ZIP file.

import zipfile
with zipfile.ZipFile("demo.zip", "w") as z:
    z.writestr("a.txt", "Hello")
with zipfile.ZipFile("demo.zip") as z:
    print(z.namelist(), z.read("a.txt").decode())
