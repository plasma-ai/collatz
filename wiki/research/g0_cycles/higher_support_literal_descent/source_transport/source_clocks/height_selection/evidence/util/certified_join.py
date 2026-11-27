"""Join full-D forcing and signed source rank bounds before decoding.

Inputs are source words, original conductor guard, and radius only. Target
words and target values are not supplied. Literal iteration is the last
check, after the modular height join and source-value cover certificate.
"""

import json
from fractions import Fraction as F
from itertools import product
from math import gcd
from output_paths import OUTPUT_DIR

from rounding_graphs import bands, canon, cell, cycle, need, primitive, v2
from rotation_exchange import word
from signed_majorants import test as cover


def generate(e, center, m, b, q, width):
    k, a = len(e), sum(e)
    center = tuple(center) * (k // len(center))
    base = [0]
    for i in range(k - 1):
        base.append(base[-1] + center[i] - e[i])
    base = [h - min(base) for h in base]
    d = 2**a - m**k
    mod = abs(d) // gcd(abs(d), abs(b * q))
    s, weights = 0, []
    for i, t in enumerate(e):
        weights.append(m ** (k - 1 - i) * 2**s)
        s += t
    opts = [
        [base[i] + width + t for t in (range(-width, width + 1) if i else [0])]
        for i in range(k)
    ]
    cut = k // 2

    def half(lo, hi):
        for h in product(*opts[lo:hi]):
            if any(e[i] + h[i - lo + 1] - h[i - lo] < 1 for i in range(lo, hi - 1)):
                continue
            c = sum(weights[i] * 2 ** h[i - lo] for i in range(lo, hi))
            yield c % mod, h

    left = {}
    for res, h in half(0, cut):
        left.setdefault(res, []).append(h)
    for res, rh in half(cut, k):
        for lh in left.get(-res % mod, []):
            h = lh + rh
            if min(word(e, h)) < 1:
                continue
            ch = sum(w * 2**t for w, t in zip(weights, h))
            need(
                b * q * ch % abs(d) == 0, "full-D forcing before any target evaluation"
            )
            yield h, ch, d


def run(name, e, m, b, q, width):
    xs = cycle(e, m, b)
    seen = set()
    tried = 0
    for center in bands(e, m, b) or [e]:
        for h, ch, d in generate(e, center, m, b, q, width):
            v = word(e, h)
            pv = primitive(v)
            key = canon(v)
            if key == canon(e) or len(pv) == 1 or key in seen:
                continue
            seen.add(key)
            tried += 1
            cert = cover(
                {"name": name, "source": e, "height": h, "target": v, "m": m, "b": b}
            )
            if "stop" in cert:
                continue
            # Only now decode the target by actual numerator arithmetic.
            r0 = F(b * q * ch, d)
            need(r0.denominator == 1, "ordinary Q-scaled initial clock")
            rs = []
            r = r0
            ys = []
            for i in range(len(e)):
                rs.append(r)
                z = r / F(2) ** h[i]
                need(z.denominator == 1 and z.numerator % 2, "actual odd numerator")
                ys.append(z / q)
                numerator = m * z + b * q
                need(
                    numerator.denominator == 1 and v2(numerator.numerator) == v[i],
                    "actual valuation, not a frozen label",
                )
                r = (m * r + b * q * F(2) ** h[i]) / 2 ** e[i]
            need(r == r0, "literal cyclic seam")
            for i, y in enumerate(ys):
                need(
                    (m * y + b) / 2 ** v[i] == ys[(i + 1) % len(e)],
                    "both incident target rows",
                )
            need(
                min(ys) > 0 and max(ys) < max(xs), "independent original maximum check"
            )
            need(
                len(pv) <= len(e) and (len(pv), max(ys)) < (len(e), max(xs)),
                "original primitive rank",
            )
            return {
                "name": name,
                "source": e,
                "m": m,
                "b": b,
                "q": q,
                "width": width,
                "center": center,
                "admitted_classes_tried": tried,
                "height": h,
                "C_h": ch,
                "D": d,
                "clock_root": str(r0),
                "word": pv,
                "values": list(map(str, ys[: len(pv)])),
                "cover": cert,
            }
    return {
        "name": name,
        "source": e,
        "m": m,
        "b": b,
        "q": q,
        "width": width,
        "admitted_classes_tried": tried,
        "stop": "no_certified_return_in_scope",
    }


def main():
    hard = (1, 1, 1, 1, 3, 1, 1, 1, 1, 2, 2, 4, 1, 2, 1, 2, 2)
    retained = (1,) * 12 + (2, 3, 7)
    tests = [
        ("hard5_W1", hard, 3, 5, 1, 1),
        ("hard5_W2", hard, 3, 5, 1, 2),
        ("retainedQ13", retained, 3, 1, 13, 1),
        ("retainedQ1", retained, 3, 1, 1, 1),
        ("five13", (1, 1, 5), 5, 1, 1, 1),
        ("five17", (1, 3, 3), 5, 1, 1, 1),
        ("offset59nonleast", cell(3, 59, 6, 10)[0], 3, 59, 1, 1),
        ("offset59least", (1, 2, 1, 2, 1, 3), 3, 59, 1, 1),
        ("minus5", (1, 2), 3, -1, 1, 1),
        ("minus17", (1, 1, 1, 2, 1, 1, 4), 3, -1, 1, 1),
    ]
    out = []
    for args in tests:
        r = run(*args)
        out.append(r)
        print(args[0], r.get("word", r.get("stop")), flush=True)
    (OUTPUT_DIR / "certified_join.json").write_text(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
