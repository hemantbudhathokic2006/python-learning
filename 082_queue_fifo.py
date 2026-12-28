# Question 082: Implement a queue.

from collections import deque
queue = deque()
queue.append("Ram")
queue.append("Sita")
print(queue.popleft())
print(list(queue))
