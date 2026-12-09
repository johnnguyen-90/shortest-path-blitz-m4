import os
from heapq import heappush, heappop

INF = 1 << 62


def solve():
    fid = os.listdir('/input')[0]
    nums = list(map(int, open('/input/' + fid, 'rb').read().split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]
    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        adj[nums[i]].append((nums[i + 1], nums[i + 2]))
        i += 3
    by_src = {}
    for k in range(q):
        s = nums[i]
        t = nums[i + 1]
        i += 2
        if s in by_src:
            by_src[s].append((t, k))
        else:
            by_src[s] = [(t, k)]
    ans = [-1] * q
    push = heappush
    pop = heappop
    for s, lst in by_src.items():
        tgt = {}
        for t, k in lst:
            if t == s:
                ans[k] = 0
            elif t in tgt:
                tgt[t].append(k)
            else:
                tgt[t] = [k]
        left = len(tgt)
        if not left:
            continue
        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if u in tgt:
                for k in tgt[u]:
                    ans[k] = d
                left -= 1
                if not left:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
    out = '/output/' + fid[:-3] + '.out'
    with open(out, 'wb') as f:
        f.write(('\n'.join(map(str, ans)) + '\n').encode())
    os.chmod(out, 0o644)
    os._exit(0)


solve()
