from collections import deque


def findPath(n, edges, u, v):
    if u == v:
        return True

    adj = [[] for _ in range(n + 1)]
    for a, b in edges:
        adj[a].append(b)

    visited = [False] * (n + 1)
    visited[u] = True
    queue = deque([u])

    while queue:
        curr = queue.popleft()
        if curr == v:
            return True

        for nxt in adj[curr]:
            if not visited[nxt]:
                visited[nxt] = True
                queue.append(nxt)

    return False