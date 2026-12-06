def shortestPath(n, edges):
    if n <= 0:
        return []

    adj = [[] for _ in range(n + 1)]
    for a, b in edges:
        if 1 <= a <= n and 1 <= b <= n:
            adj[a].append(b)
            adj[b].append(a)

    dist = [-1] * (n + 1)
    if 1 <= n:
        dist[1] = 0

    queue = [1]
    head = 0

    while head < len(queue):
        curr = queue[head]
        head += 1
        nxt_dist = dist[curr] + 1
        for nxt in adj[curr]:
            if dist[nxt] == -1:
                dist[nxt] = nxt_dist
                queue.append(nxt)

    return dist[1:]