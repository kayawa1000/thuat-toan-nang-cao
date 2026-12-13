def cutTheTree(n, edges):
    if n <= 1 or n % 2 == 1:
        return -1

    adj = [[] for _ in range(n + 1)]
    for a, b in edges:
        if 1 <= a <= n and 1 <= b <= n:
            adj[a].append(b)
            adj[b].append(a)

    visited = [False] * (n + 1)
    cuts = 0

    def dfs(u):
        nonlocal cuts
        visited[u] = True
        size = 1

        for nxt in adj[u]:
            if not visited[nxt]:
                sub = dfs(nxt)
                if sub % 2 == 0:
                    cuts += 1
                size += sub

        return size

    dfs(1)
    return cuts