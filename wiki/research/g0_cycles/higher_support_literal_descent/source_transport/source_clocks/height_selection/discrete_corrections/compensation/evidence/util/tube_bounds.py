"""First test of a small forcing-scaled tube radius; exact complete slice."""

from checks import require
from output_paths import OUTPUT_DIR as OUT
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json


def v2(n):
    require(n > 0, "n > 0")
    return (n & -n).bit_length() - 1


def canon(w):
    w = tuple(w)
    return min((w[i:] + w[:i] for i in range(len(w))))


def period(w):
    for n in range(1, len(w) + 1):
        if len(w) % n == 0 and w == w[:n] * (len(w) // n):
            return n


def cycle(seed, m, b):
    x, e, z = ([], [], seed)
    while z not in x:
        require(len(x) < 1000, "len(x) < 1000")
        x.append(z)
        n = m * z + b
        a = v2(n)
        require(a > 0, "a > 0")
        e.append(a)
        z = n >> a
    require(z == seed, "z == seed")
    return (x, e)


def complete_slice(m, b, K, A):
    D = (1 << A) - m**K
    require(b * D > 0 and A >= K, "b * D > 0 and A >= K")
    Cmax = m ** (K - 1) + (1 << A - K + 1) * ((m ** (K - 1) - (1 << K - 1)) // (m - 2))
    cap = b * Cmax // D
    seen = {}
    for seed in range(1, cap + 1, 2):
        y, f, z, good = ([], [], seed, True)
        for _ in range(K):
            if z <= 0 or z > cap:
                good = False
                break
            y.append(z)
            n = m * z + b
            if n <= 0:
                good = False
                break
            a = v2(n)
            f.append(a)
            z = n >> a
        if good and z == seed and (sum(f) == A):
            cc = canon(f)
            if cc not in seen:
                seen[cc] = dict(values=y, word=f, rank=[period(f), max(y)])
    return dict(
        m=m,
        b=b,
        K=K,
        A=A,
        D=D,
        max_carry=Cmax,
        max_phase=cap,
        classes=list(seen.values()),
    )


def radius(x, r):
    loB, hiB = (0, max(r))

    def interval(B):
        return (
            max((F(r[i] - B, x[i]) for i in range(len(x)))),
            min((F(r[i] + B + 1, x[i]) for i in range(len(x)))),
        )

    while loB < hiB:
        mid = (loB + hiB) // 2
        lo, hi = interval(mid)
        if lo < hi:
            hiB = mid
        else:
            loB = mid + 1
    lo, hi = interval(loB)
    require(lo < hi, "lo < hi")
    if loB:
        a, b = interval(loB - 1)
        require(a >= b, "a >= b")
    return (loB, (str(lo), str(hi)))


source, e = cycle(131, 3, 13)
data = complete_slice(3, 13, 15, 24)
require(len(data["classes"]) == 8, "len(data['classes']) == 8")
require(
    sum((c["rank"][0] == 15 for c in data["classes"])) == 1,
    "sum((c['rank'][0] == 15 for c in data['classes'])) == 1",
)
require(
    sum((c["rank"][0] == 5 for c in data["classes"])) == 7,
    "sum((c['rank'][0] == 5 for c in data['classes'])) == 7",
)
lower = []
for rec in data["classes"]:
    if tuple(rec["rank"]) >= (15, max(source)):
        continue
    y, f = (rec["values"], rec["word"])
    rotations = []
    for j in range(rec["rank"][0]):
        yy, ff = (y[j:] + y[:j], f[j:] + f[:j])
        h = [0]
        for i in range(14):
            h.append(h[-1] + ff[i] - e[i])
        low = min(h)
        h = [a - low for a in h]
        r = [(1 << h[i]) * yy[i] for i in range(15)]
        for i in range(15):
            require(
                (1 << e[i]) * r[(i + 1) % 15] - 3 * r[i] == 13 * (1 << h[i]),
                "(1 << e[i]) * r[(i + 1) % 15] - 3 * r[i] == 13 * (1 << h[i])",
            )
        B, bounds = radius(source, r)
        rotations.append(
            dict(rotation=j, radius=B, interval=bounds, h=h, r=r, target=yy, word=ff)
        )
    rotations.sort(key=lambda z: z["radius"])
    lower.append(dict(rank=rec["rank"], rotations=rotations))
lower.sort(key=lambda z: z["rotations"][0]["radius"])
data["source"] = source
data["source_word"] = e
data["lower"] = lower
data["best_radius"] = lower[0]["rotations"][0]["radius"]
data["radius_2b_passes"] = data["best_radius"] <= 26
ordinary = []
for r in (8, 9):
    q = 1 << v2(r)
    n = 3 * r + q
    require(n % 4 == 0, "n % 4 == 0")
    ordinary.append(dict(input=r, power=q, output=n // 4))
require(
    ordinary == [dict(input=8, power=8, output=8), dict(input=9, power=1, output=7)],
    "ordinary == [dict(input=8, power=8, output=8), dict(input=9, power=1, output=7)]",
)
data["ordinary_nonmonotonicity"] = ordinary
unit_word = [1, 1, 1, 2, 3]
unit_source = [F(n, 13) for n in (227, 347, 527, 797, 601)]
unit_traces = []
for seed in (37, 38, 39):
    z, states, heights = (seed, [], [])
    for i, a in enumerate(unit_word):
        require(
            unit_source[i] <= z <= 8 * unit_source[i],
            "unit_source[i] <= z <= 8 * unit_source[i]",
        )
        states.append(z)
        h = v2(z)
        heights.append(h)
        n = 3 * z + (1 << h)
        require(n % (1 << a) == 0, "n % (1 << a) == 0")
        z = n >> a
    require(z != seed, "z != seed")
    unit_traces.append(
        dict(
            seed=seed,
            output=z,
            states=states,
            heights=heights,
            normalized=min(heights) == 0,
        )
    )
require(
    [t["output"] for t in unit_traces] == [40, 40, 38],
    "[t['output'] for t in unit_traces] == [40, 40, 38]",
)
require(
    [t["normalized"] for t in unit_traces] == [True, False, True],
    "[t['normalized'] for t in unit_traces] == [True, False, True]",
)
data["normalized_unit_sign_gap"] = dict(
    word=unit_word,
    rational_source=list(map(str, unit_source)),
    traces=unit_traces,
    ordinary_source=False,
)
print(
    json.dumps(
        dict(
            max_phase=data["max_phase"],
            classes=len(data["classes"]),
            best_radius=data["best_radius"],
            radius_2b_passes=data["radius_2b_passes"],
            best=lower[0]["rotations"][0],
            class_minima=[z["rotations"][0]["radius"] for z in lower],
            ordinary_nonmonotonicity=ordinary,
            normalized_unit_sign_gap=data["normalized_unit_sign_gap"],
        )
    ),
    flush=True,
)
(OUT / "tube_bounds.json").write_text(json.dumps(data, indent=2) + "\n")
