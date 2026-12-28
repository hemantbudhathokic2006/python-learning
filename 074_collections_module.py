# Question 074: Use Counter, defaultdict, deque and namedtuple.

from collections import Counter, defaultdict, deque, namedtuple
print(Counter("banana").most_common(2))
d = defaultdict(list)
d["fruit"].append("mango")
q = deque([1, 2, 3])
q.appendleft(0)
Point = namedtuple("Point", "x y")
print(dict(d), q, Point(1, 2))
