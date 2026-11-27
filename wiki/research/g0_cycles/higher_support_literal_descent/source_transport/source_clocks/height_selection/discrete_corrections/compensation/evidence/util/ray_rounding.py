"""Exact source-ray integer rounding; complete bounded parameter intervals."""

from checks import require
from output_paths import OUTPUT_DIR as OUT
from collections import Counter
from fractions import Fraction
import heapq, json
from pathlib import Path


def cycle(start, m, b):
    xs = []
    es = []
    x = start
    while x not in xs:
        require(len(xs) < 1000, "len(xs) < 1000")
        xs.append(x)
        a = m * x + b
        require(a != 0, "a != 0")
        e = (a & -a).bit_length() - 1
        require(e >= 1, "e >= 1")
        es.append(e)
        x = a // 2**e
    require(x == start, "x == start")
    return (xs, es)


def canonical(w):
    w = tuple(w)
    return min((w[i:] + w[:i] for i in range(len(w))))


def primitive(w):
    for n in range(1, len(w) + 1):
        if len(w) % n == 0 and w == w[:n] * (len(w) // n):
            return n


def ray(start, m, b, bound=3):
    x, e = cycle(start, m, b)
    K = len(x)
    sign = 1 if x[0] > 0 else -1
    require(all((sign * t > 0 for t in x)), "all((sign * t > 0 for t in x))")
    a = [sign * t for t in x]
    z = [0] * K
    r = list(x)
    q = [b] * K
    h = [0] * K
    bad = [False] * K
    nbad = 0

    def valid(i):
        if q[i] % b:
            return False
        power = q[i] // b
        if power <= 0 or power & power - 1:
            return False
        h[i] = power.bit_length() - 1
        return r[i] % power == 0 and r[i] // power % 2 == 1

    heap = [(Fraction(1, a[i]), i, 1) for i in range(K)]
    heapq.heapify(heap)
    seen = {canonical(e)}
    st = Counter()
    examples = []
    intervals = []
    while heap and heap[0][0] <= bound:
        theta = heap[0][0]
        changed = []
        while heap and heap[0][0] == theta:
            _, i, n = heapq.heappop(heap)
            changed.append(i)
            if n < bound * a[i]:
                heapq.heappush(heap, (Fraction(n + 1, a[i]), i, n + 1))
        affected = set()
        for i in changed:
            z[i] += sign
            r[i] += sign
            q[i] -= m * sign
            q[(i - 1) % K] += 2 ** e[(i - 1) % K] * sign
            affected.update((i, (i - 1) % K))
        for i in affected:
            was = bad[i]
            bad[i] = not valid(i)
            nbad += bad[i] - was
        st["parameter_events"] += 1
        if nbad:
            continue
        y = [r[i] // (q[i] // b) for i in range(K)]
        f = [e[i] + h[(i + 1) % K] - h[i] for i in range(K)]
        require(min(f) >= 1, "min(f) >= 1")
        for i in range(K):
            require(
                2 ** f[i] * y[(i + 1) % K] == m * y[i] + b,
                "2 ** f[i] * y[(i + 1) % K] == m * y[i] + b",
            )
            require(y[i] % 2, "y[i] % 2")
        st["valid_events"] += 1
        ct = canonical(f)
        if ct in seen:
            continue
        seen.add(ct)
        st["other_classes"] += 1
        rank = (primitive(f), max((sign * t for t in y)))
        oldrank = (primitive(e), max(a))
        if rank < oldrank:
            st["lower_classes"] += 1
            if len(examples) < 5:
                examples.append(
                    {
                        "theta_left": str(theta),
                        "theta_right": str(heap[0][0]) if heap else None,
                        "z": z.copy(),
                        "h": h.copy(),
                        "target_word": f,
                        "target_values": y,
                        "rank": rank,
                    }
                )
        else:
            st["rank_fail_classes"] += 1
    return {
        "start": start,
        "m": m,
        "b": b,
        "bound": bound,
        "source": x,
        "word": e,
        "counts": dict(st),
        "examples": examples,
    }


out = []
for start, m, b, bound in [
    (1, 3, 1, 3),
    (5, 3, -1, 3),
    (17, 3, -1, 3),
    (13, 5, 1, 3),
    (17, 5, 1, 3),
    (181, 3, 59, 3),
    (217, 3, 59, 3),
    (19, 3, 281, 3),
    (347, 3, 5, 7),
    (131, 3, 13, 3),
    (421, 3, 5467, 3),
    (2731, 3, 1909, 3),
    (-1, 3, 1, 3),
    (-5, 3, 1, 3),
    (-17, 3, 1, 3),
]:
    v = ray(start, m, b, bound)
    out.append(v)
    print(json.dumps(v), flush=True)
(OUT / "ray_rounding.json").write_text(json.dumps(out, indent=2) + "\n")
