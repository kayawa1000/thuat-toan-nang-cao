def lca(n, edges, u, v):
    if n <= 0:
        return -1

    adj = [[] for _ in range(n + 1)]
    for a, b in edges:
        if 1 <= a <= n and 1 <= b <= n:
            adj[a].append(b)
            adj[b].append(a)

    parent = [0] * (n + 1)
    depth = [0] * (n + 1)
    visited = [False] * (n + 1)

    root = 1 if 1 <= n else u
    visited[root] = True
    queue = [root]
    head = 0

    while head < len(queue):
        curr = queue[head]
        head += 1
        d = depth[curr] + 1
        for nxt in adj[curr]:
            if not visited[nxt]:
                visited[nxt] = True
                parent[nxt] = curr
                depth[nxt] = d
                queue.append(nxt)

    while depth[u] > depth[v]:
        u = parent[u]
    while depth[v] > depth[u]:
        v = parent[v]

    while u != v:
        u = parent[u]
        v = parent[v]

    return u