def beautifulVertex(n, edges):
    if n <= 1:
        return 1 if n == 1 else -1

    adj = [[] for _ in range(n + 1)]
    for a, b in edges:
        if 1 <= a <= n and 1 <= b <= n:
            adj[a].append(b)

    for start in range(1, n + 1):
        visited = [False] * (n + 1)
        visited[start] = True
        queue = [start]
        head = 0
        count = 1

        while head < len(queue):
            curr = queue[head]
            head += 1
            for nxt in adj[curr]:
                if not visited[nxt]:
                    visited[nxt] = True
                    count += 1
                    queue.append(nxt)

        if count == n:
            return start

    return -1