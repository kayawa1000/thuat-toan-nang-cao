def longestPath(n, edges, u, v):
    if n <= 0 or not (1 <= u <= n) or not (1 <= v <= n):
        return -1

    if u == v:
        return 0

    adj = [[] for _ in range(n + 1)]
    for a, b in edges:
        if 1 <= a <= n and 1 <= b <= n:
            adj[a].append(b)

    visited = [False] * (n + 1)
    best = -1

    def dfs(curr, dist):
        nonlocal best
        if curr == v:
            if dist > best:
                best = dist
            return

        for nxt in adj[curr]:
            if not visited[nxt]:
                visited[nxt] = True
                dfs(nxt, dist + 1)
                visited[nxt] = False

    visited[u] = True
    dfs(u, 0)

    return best