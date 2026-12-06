

def countOccurrencePairs(arr):
    n = len(arr)
    if n < 2:
        return 0

    left = [0] * n
    cnt_l = {}
    for i in range(n):
        cnt_l[arr[i]] = cnt_l.get(arr[i], 0) + 1
        left[i] = cnt_l[arr[i]]

    right = [0] * n
    cnt_r = {}
    for j in range(n - 1, -1, -1):
        cnt_r[arr[j]] = cnt_r.get(arr[j], 0) + 1
        right[j] = cnt_r[arr[j]]

    def divide_conquer(l, r):
        if l >= r:
            return 0

        mid = (l + r) // 2
        ans = divide_conquer(l, mid) + divide_conquer(mid + 1, r)

        r_sorted = sorted(right[mid + 1 : r + 1])
        idx_l = l
        for rv in r_sorted:
            while idx_l <= mid and left[idx_l] <= rv:
                idx_l += 1
            ans += mid - idx_l + 1

        merged = []
        i, j = l, mid + 1
        while i <= mid and j <= r:
            if left[i] <= left[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(left[j])
                j += 1
        merged.extend(left[i : mid + 1])
        merged.extend(left[j : r + 1])
        left[l : r + 1] = merged

        return ans

    return divide_conquer(0, n - 1)