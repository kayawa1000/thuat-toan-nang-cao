def organizeParty(p):
    n = len(p)
    if n == 0:
        return 0

    adj = [[] for _ in range(n + 1)]
    roots = []

    for emp in range(1, n + 1):
        mgr = p[emp - 1]
        if mgr == -1:
            roots.append(emp)
        else:
            adj[mgr].append(emp)

    def dfs(u, depth):
        best = depth
        for nxt in adj[u]:
            d = dfs(nxt, depth + 1)
            if d > best:
                best = d
        return best

    ans = 0
    for r in roots:
        d = dfs(r, 1)
        if d > ans:
            ans = d

    return ans

