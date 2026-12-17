import os
from _heapq import heappush, heappop

# Fastest-path entry: bulk int parse, int-encoded edges (v<<20 | w, since
# w <= 1e6 < 2^20) and int-encoded heap entries (dist<<13 | node, since
# node < 5000 < 2^13), so the hot loops avoid tuple creation/unpacking.
# Small dense maps (many parallel roads) use a min-weight matrix with an
# O(N^2) Dijkstra, collapsing parallel roads during the build.

def main():
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as f:
        data = list(map(int, f.read().split()))
    out = []
    p = 1
    for _ in range(data[0]):
        n, m, s = data[p], data[p + 1], data[p + 2]
        p += 3
        hubs = data[p:p + s]
        p += s
        end = p + 3 * m
        us = data[p:end:3]
        vs = data[p + 1:end:3]
        ws = data[p + 2:end:3]
        p = end
        cnt = 0
        total = 0
        if n <= 96 and m > n * n:
            inf = 1 << 62
            rows = [[inf] * n for _ in range(n)]
            for u, v, w in zip(us, vs, ws):
                r = rows[u]
                if w < r[v]:
                    r[v] = w
            dist = [inf] * n
            done = bytearray(n)
            for h in hubs:
                dist[h] = 0
            for _ in range(n):
                u = -1
                best = inf
                for i, di in enumerate(dist):
                    if not done[i] and di < best:
                        best = di
                        u = i
                if u < 0:
                    break
                done[u] = 1
                cnt += 1
                total += best
                for v, w in enumerate(rows[u]):
                    nd = best + w
                    if nd < dist[v]:
                        dist[v] = nd
        else:
            adj = [[] for _ in range(n)]
            for u, v, w in zip(us, vs, ws):
                adj[u].append((v << 20) | w)
            dist = [1 << 62] * n
            heap = []
            for h in hubs:
                dist[h] = 0
                heap.append(h)  # all-zero distances: already a valid heap
            while heap:
                e = heappop(heap)
                d = e >> 13
                u = e & 8191
                if d != dist[u]:
                    continue
                cnt += 1
                total += d
                if cnt == n:
                    break
                for e2 in adj[u]:
                    v = e2 >> 20
                    nd = d + (e2 & 1048575)
                    if nd < dist[v]:
                        dist[v] = nd
                        heappush(heap, (nd << 13) | v)
        out.append(f"{cnt} {total}")
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + name[:-3] + '.out', 'w') as f:
        f.write('\n'.join(out) + '\n')

main()
