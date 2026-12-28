# Question 157: Traverse a graph using breadth-first search.

from collections import deque
g = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
q, seen = deque("A"), {"A"}
while q:
    node = q.popleft()
    print(node)
    for n in g[node]:
        if n not in seen:
            seen.add(n)
            q.append(n)
