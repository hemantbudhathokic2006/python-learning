# Question 176: Protect shared data using a thread lock.

import threading
count, lock = 0, threading.Lock()

def add():
    global count
    for _ in range(10000):
        with lock:
            count += 1

threads = [threading.Thread(target=add) for _ in range(4)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print(count)
