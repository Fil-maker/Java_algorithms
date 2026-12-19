from collections import deque

n, m = map(int, input().split())
graph = [[] for _ in range(n + 1)]
degree = [0] * (n + 1)
for _ in range(m):
    u, v = map(int, input().split())
    graph[u].append(v)
    degree[v] += 1

ready = deque(i for i in range(1, n + 1) if degree[i] == 0)
done = 0
while ready:
    u = ready.popleft()
    done += 1
    for v in graph[u]:
        degree[v] -= 1
        if degree[v] == 0:
            ready.append(v)
print("YES" if done == n else "NO")
