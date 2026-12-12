import os
from heapq import heappop, heappush

INF = 1 << 62
FRESH_DIST_LIMIT = 400000


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as f:
        nums = list(map(int, f.read().split()))
    n, m, q = nums[0], nums[1], nums[2]
    answers = ["-1"] * q
    if m == 0:
        base = 3
        for i in range(q):
            if nums[base] == nums[base + 1]:
                answers[i] = "0"
            base += 2
    else:
        adj = [[] for _ in range(n)]
        p = 3
        for _ in range(m):
            u = nums[p]
            v = nums[p + 1]
            if u != v:
                adj[u].append((v, nums[p + 2]))
            p += 3
        by_source = {}
        for i in range(q):
            s = nums[p]
            t = nums[p + 1]
            p += 2
            if s == t:
                answers[i] = "0"
            else:
                lst = by_source.get(s)
                if lst is None:
                    by_source[s] = [(t, i)]
                else:
                    lst.append((t, i))
        fresh = len(by_source) * n < FRESH_DIST_LIMIT
        dist = [INF] * n
        for s, queries in by_source.items():
            if fresh:
                dist = [INF] * n
            targets = bytearray(n)
            remaining = 0
            for t, _ in queries:
                if not targets[t]:
                    targets[t] = 1
                    remaining += 1
            touched = [s]
            dist[s] = 0
            heap = [(0, s)]
            push = heappush
            pop = heappop
            while heap:
                d, u = pop(heap)
                if d != dist[u]:
                    continue
                if targets[u]:
                    targets[u] = 0
                    remaining -= 1
                    if remaining == 0:
                        break
                for v, w in adj[u]:
                    nd = d + w
                    if nd < dist[v]:
                        if dist[v] == INF:
                            touched.append(v)
                        dist[v] = nd
                        push(heap, (nd, v))
            for t, i in queries:
                dt = dist[t]
                if dt != INF:
                    answers[i] = str(dt)
            if not fresh:
                for v in touched:
                    dist[v] = INF
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(answers))
        f.write("\n")


if __name__ == "__main__":
    main()
