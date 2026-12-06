def rotAllApple(n, m, positions):
    total = n * m
    if total == 0:
        return 0

    dist = [[-1] * m for _ in range(n)]
    queue = []
    rotten_count = 0

    for pos in positions:
        r = pos[0] - 1
        c = pos[1] - 1
        if 0 <= r < n and 0 <= c < m and dist[r][c] == -1:
            dist[r][c] = 0
            queue.append((r, c))
            rotten_count += 1

    if rotten_count == total:
        return 0

    head = 0
    ans = 0
    dirs = ((1, 0), (-1, 0), (0, 1), (0, -1))

    while head < len(queue):
        r, c = queue[head]
        head += 1
        nxt_day = dist[r][c] + 1

        for dr, dc in dirs:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < n and 0 <= nc < m and dist[nr][nc] == -1:
                dist[nr][nc] = nxt_day
                rotten_count += 1
                queue.append((nr, nc))
                if nxt_day > ans:
                    ans = nxt_day

    return ans if rotten_count == total else -1