# Question 156: Use a priority queue with heapq.

import heapq
q = []
for item in [(3, "sleep"), (1, "study"), (2, "eat")]:
    heapq.heappush(q, item)
while q:
    print(heapq.heappop(q)[1])
