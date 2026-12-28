# Question 085: Run tasks using multiple threads.

import threading
import time

def task(name):
    time.sleep(1)
    print(name, "done")

threads = [threading.Thread(target=task, args=(f"Task {i}",)) for i in range(3)]
for t in threads:
    t.start()
for t in threads:
    t.join()
