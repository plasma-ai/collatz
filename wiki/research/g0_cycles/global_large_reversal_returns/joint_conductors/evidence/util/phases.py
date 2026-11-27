"""Exact checks of the minimum-anchored return and its possible locations."""

from fractions import Fraction as F
from math import gcd
import json
import random
from word import pair


def phases(f, R, H):
    q, d, D, M, rho, rr = pair(f, R)
    B = 1 << H
    x, v = (F(rho, D), F(rr, M))
    start = (x, v)
    out = []
    for i, e in enumerate(f):
        Y = ((B + 1) * x - (B - 1) * v) / (2 * B)
        X = ((B + 1) * x + (B - 1) * v) / 2
        if not 0 < Y < X < B * B * Y:
            raise AssertionError("Failed obligation: 0 < Y < X < B*B*Y")
        out.append(dict(i=i, x=x, v=v, Y=Y, X=X))
        x, v = ((3 * x + 1) / (1 << e), (3 * v - 1) / (1 << e))
        if i in R:
            v = -v
    if not (x, v) == start:
        raise AssertionError("Failed obligation: (x,v) == start")
    return (q, d, out)


def scan():
    rng = random.Random(910)
    seen = set()
    for trial in range(20000):
        t = rng.randint(3, 25)
        H = rng.randint(1, 4)
        R = set(rng.sample(range(t), rng.choice([k for k in (1, 3, 5, 7) if k <= t])))
        f = [rng.choice((1, 1, 1, 2, 3)) for _ in range(t)]
        for i in R:
            f[i] = rng.randint(H + 1, H + 3)
        if 1 << sum(f) <= 3**t:
            continue
        q, d, rows = phases(f, R, H)
        outputs = [rows[(i + 1) % t] for i in R]
        mrow = min(outputs, key=lambda r: r["Y"])
        kind = (
            "negative" if mrow["v"] < 0 else "seed" if mrow["v"] < F(1, 3) else "large"
        )
        if kind not in seen:
            seen.add(kind)
            witness = dict(
                kind=kind,
                f=f,
                R=sorted(R),
                H=H,
                q=q,
                d=d,
                outputs=[{k: str(v) for k, v in r.items()} for r in outputs],
            )
            print(json.dumps(witness), flush=True)
        if seen == {"negative", "seed", "large"}:
            break
    print("minimum regions", sorted(seen), flush=True)


if __name__ == "__main__":
    scan()
