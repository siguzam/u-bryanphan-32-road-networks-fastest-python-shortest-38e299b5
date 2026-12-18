import os
from heapq import heappop, heappush

# Multi-source Dijkstra over each directed road network.
# Input: the only .in file in MAKEFUN_INPUT_DIR (fallback /input).
# Output: the matching .out file in MAKEFUN_OUTPUT_DIR (fallback /output),
# one "reachable sum_of_distances" line per map.


def solve(data):
    nums = iter(map(int, data.split()))
    t = next(nums, 0)
    out_lines = []
    for _ in range(t):
        n = next(nums)
        m = next(nums)
        s = next(nums)
        hubs = [next(nums) for _ in range(s)]
        adj = [[] for _ in range(n)]
        for _ in range(m):
            u = next(nums)
            v = next(nums)
            w = next(nums)
            if u != v:
                adj[u].append((v, w))
        inf = 1 << 62
        dist = [inf] * n
        heap = []
        for h in hubs:
            if dist[h]:
                dist[h] = 0
                heap.append((0, h))
        push = heappush
        pop = heappop
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        reachable = 0
        total = 0
        for d in dist:
            if d < inf:
                reachable += 1
                total += d
        out_lines.append(f"{reachable} {total}")
    return "\n".join(out_lines) + ("\n" if out_lines else "")


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for entry in sorted(os.listdir(in_dir)):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        raise SystemExit("no .in file in input dir")
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w", encoding="utf-8", newline="\n") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()
