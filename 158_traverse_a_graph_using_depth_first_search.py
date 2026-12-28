# Question 158: Traverse a graph using depth-first search.

g = {"A": ["B", "C"], "B": ["D"], "C": [], "D": []}

def dfs(node, seen):
    if node not in seen:
        seen.add(node)
        print(node)
        for n in g[node]:
            dfs(n, seen)

dfs("A", set())
