import os
from heapq import heapify, heappop, heappush

# Exact single-source shortest paths, grouped by distinct query source.
# Edges are packed into one int (v << 41 | w; w <= 10^12 < 2^41) so the
# adjacency lists hold plain ints instead of tuples.  Small integer
# weights use Dial's circular buckets; everything else uses a binary
# heap.  Both stop as soon as every target of the source is settled.


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]
    e = 3 + 3 * m
    ss = nums[e::2]
    ts = nums[e + 1::2]
    if m == 0:
        lines = ["0" if s == t else "-1" for s, t in zip(ss, ts)]
    else:
        adj = [[] for _ in range(n)]
        for u, v, w in zip(nums[3:e:3], nums[4:e:3], nums[5:e:3]):
            adj[u].append((v << 41) | w)
        maxw = max(nums[5:e:3])
        # Group queries by source.  With very many queries, first drop
        # repeated (s, t) pairs and answer each distinct pair once.
        pairs = None
        if q >= 20000:
            pairs = list(zip(ss, ts))
            uniq = dict.fromkeys(pairs)
            if len(uniq) * 2 >= q:
                pairs = None
        groups = {}
        if pairs is None:
            ans = [""] * q
            for i in range(q):
                s = ss[i]
                lst = groups.get(s)
                if lst is None:
                    groups[s] = [(ts[i], i)]
                else:
                    lst.append((ts[i], i))
        else:
            ans = {}
            for s, t in uniq:
                lst = groups.get(s)
                if lst is None:
                    groups[s] = [(t, (s, t))]
                else:
                    lst.append((t, (s, t)))
        inf = 1 << 62
        wmask = (1 << 41) - 1
        dist = [inf] * n
        dial = maxw <= 256
        size = 1
        while size <= maxw:
            size <<= 1
        mask = size - 1
        for s, lst in groups.items():
            targets = {t for t, _ in lst}
            remaining = len(targets)
            touched = [s]
            dist[s] = 0
            heap = None
            if dial:
                buckets = [[] for _ in range(size)]
                buckets[0].append(s)
                cur = 0
                idx = 0
                pending = 1
                while pending:
                    b = buckets[idx]
                    if not b:
                        cur += 1
                        idx = (idx + 1) & mask
                        if cur > 30000:
                            # Distances are spread too far for bucket
                            # scanning; hand the frontier to a heap.
                            heap = [
                                (cur + ((j - idx) & mask), v)
                                for j in range(size)
                                for v in buckets[j]
                            ]
                            heapify(heap)
                            break
                        continue
                    u = b.pop()
                    pending -= 1
                    if dist[u] != cur:
                        continue
                    if u in targets:
                        remaining -= 1
                        if remaining == 0:
                            break
                    for p in adj[u]:
                        nd = cur + (p & wmask)
                        v = p >> 41
                        if nd < dist[v]:
                            if dist[v] == inf:
                                touched.append(v)
                            dist[v] = nd
                            buckets[(idx + (p & wmask)) & mask].append(v)
                            pending += 1
            else:
                heap = [(0, s)]
            if heap is not None and remaining:
                while heap:
                    d, u = heappop(heap)
                    if d != dist[u]:
                        continue
                    if u in targets:
                        remaining -= 1
                        if remaining == 0:
                            break
                    for p in adj[u]:
                        nd = d + (p & wmask)
                        v = p >> 41
                        if nd < dist[v]:
                            if dist[v] == inf:
                                touched.append(v)
                            dist[v] = nd
                            heappush(heap, (nd, v))
            for t, k in lst:
                d = dist[t]
                ans[k] = str(d) if d < inf else "-1"
            for v in touched:
                dist[v] = inf
        if pairs is None:
            lines = ans
        else:
            lines = [ans[p] for p in pairs]
    out = ("\n".join(lines) + "\n").encode()
    path = "/output/" + name[:-3] + ".out"
    with open(path, "wb") as f:
        f.write(out)
    os.chmod(path, 0o644)


main()
