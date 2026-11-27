"""First test of choosing a good cutoff from exact record-event intervals.

Retains every starting integer, so no prescribed source is substituted.
The event (old_peak, new_peak, time) represents the first-exit time on
all integer cutoffs in (old_peak,new_peak]. Cycles terminate the event list.
"""
import heapq
import json
from pathlib import Path
HERE = Path(__file__).resolve().parents[1] / 'output'

def run(N, a, c):

    def T(x):
        return (a * x + c) // 2 if x & 1 else x // 2
    records = [[] for _ in range(N)]
    starts = [[] for _ in range(N + 1)]
    for x in range(1, N):
        v = x
        peak = x
        t = 0
        seen = {x}
        rs = []
        while True:
            v = T(v)
            t += 1
            if v > peak:
                rs.append((min(v, N), t))
                peak = v
            if v >= N or v in seen:
                break
            if v < x:
                for p, s in records[v]:
                    if p > peak:
                        rs.append((p, t + s))
                        peak = p
                break
            seen.add(v)
        records[x] = rs
        old = x
        for new, t in rs:
            starts[old + 1].append((-t, new))
            old = new
    H = [0] * (N + 1)
    heap = []
    for Y in range(2, N + 1):
        for entry in starts[Y]:
            heapq.heappush(heap, entry)
        while heap and heap[0][1] < Y:
            heapq.heappop(heap)
        H[Y] = -heap[0][0] if heap else 0
    for Y in range(2, min(N, 256) + 1):
        best = 0
        for x in range(1, Y):
            v = x
            seen = set()
            t = 0
            while v < Y and v not in seen:
                seen.add(v)
                v = T(v)
                t += 1
            if v >= Y:
                best = max(best, t)
        if not H[Y] == best:
            raise ValueError((a, c, Y, H[Y], best))
    out = []
    for q in range(10, N.bit_length()):
        low, high = (1 << q - 1, 1 << q)
        ymin = min(range(low + 1, high + 1), key=lambda Y: (H[Y], Y))
        row = dict(q=q, min_H=H[ymin], min_cut=ymin, max_H=max(H[low + 1:high + 1]), dyadic_H=H[high], budgets={})
        for C in (4, 6, 8):
            bad = sum((H[Y] > C * q for Y in range(low + 1, high + 1)))
            components = []
            left = None
            for Y in range(low + 1, high + 2):
                is_bad = Y <= high and H[Y] > C * q
                if is_bad and left is None:
                    left = Y
                if not is_bad and left is not None:
                    components.append([left, Y - 1])
                    left = None
            intervals = set()
            raw = 0
            for x, rs in enumerate(records[1:high], 1):
                old = x
                for new, t in rs:
                    l, r = (max(old, low), min(new, high))
                    if t > C * q and r > l:
                        raw += r - l
                        intervals.add((l, r))
                    old = new
            row['budgets'][C] = dict(bad_cut_count=bad, dyadic_width=high - low, raw_interval_mass=raw, dedup_interval_mass=sum((r - l for l, r in intervals)), interval_count=len(intervals), bad_components=components)
        out.append(row)
    return out
if __name__ == '__main__':
    out = {f'{a},{c}': run(1 << 18, a, c) for a, c in ((3, 1), (3, -1), (5, 1))}
    (HERE / 'cutoff_envelope.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))
