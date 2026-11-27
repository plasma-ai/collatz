"""Source-selected rational bands, exact rounding, and closed rounding graphs.

Exploration only. Every retained target has literal rows, the seam, original
rank and conductor independently checked. Failed checks remain failures under Python optimization.
"""

import json
from fractions import Fraction as F
from itertools import combinations
from output_paths import OUTPUT_DIR

OUT = OUTPUT_DIR / "rounding_graphs.json"


def need(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def v2(n):
    need(n != 0, "zero has no finite valuation")
    n = abs(n)
    return (n & -n).bit_length() - 1


def primitive(w):
    w = tuple(w)
    for k in range(1, len(w) + 1):
        if len(w) % k == 0 and w == w[:k] * (len(w) // k):
            return w[:k]
    raise ArithmeticError("period")


def canon(w):
    w = primitive(w)
    return min(w[i:] + w[:i] for i in range(len(w)))


def carry(w, m=3):
    c, p = 0, 1
    for e in w:
        c = m * c + p
        p <<= e
    return c


def cycle(w, m=3, b=1):
    d = (1 << sum(w)) - m ** len(w)
    x = F(b * carry(w, m), d)
    xs = []
    for e in w:
        xs.append(x)
        x = (m * x + b) / (1 << e)
    need(x == xs[0], "cyclic seam")
    need(all(t.numerator % 2 and t.denominator % 2 for t in xs), "odd phases")
    return xs


def band(w, m, b):
    xs = cycle(w, m, b)
    top = max(xs)
    hs = []
    for x in xs:
        h = 0
        while x <= top * F(2) ** (h - 1):
            h -= 1
        hs.append(h)
    v = tuple(w[i] + hs[(i + 1) % len(w)] - hs[i] for i in range(len(w)))
    need(min(v) >= 1, "positive band exponents")
    return primitive(v)


def bands(w, m, b):
    out, seen = [], {canon(w)}
    for _ in range(50):
        v = band(w, m, b)
        if canon(v) in seen:
            return out
        seen.add(canon(v))
        out.append(v)
        w = v
    raise ArithmeticError("band cap")


def accepted(v, m, b, q, original):
    v = primitive(v)
    ys = cycle(v, m, b)
    if min(ys) <= 0 or len(v) == 1:
        return False
    if q % ys[0].denominator:
        return False
    return (len(v), max(ys)) < original


def oddnear(t, mode=0):
    if mode == 0:
        return 2 * (t // 2) + 1
    if mode == -1:
        return 2 * ((t - 1) // 2) + 1
    return -2 * (-(t - 1) // 2) + 1


def round_reclose(w, m, b, q, original, mode):
    seen, steps, hits = set(), [], []
    for _ in range(30):
        if canon(w) in seen:
            return {"stop": "repeat", "steps": steps, "hits": hits}
        seen.add(canon(w))
        ys = cycle(w, m, b)
        if min(ys) <= 0:
            return {"stop": "wrong_sign", "steps": steps, "hits": hits}
        zs = [oddnear(q * y, mode) for y in ys]
        if min(zs) <= 0 or min(m * z + b * q for z in zs) <= 0:
            return {"stop": "nonpositive_rounded_row", "steps": steps, "hits": hits}
        v = primitive(tuple(v2(m * z + b * q) for z in zs))
        yt = cycle(v, m, b)
        steps.append(
            {"word": w, "rounded": zs, "next": v, "conductor": yt[0].denominator}
        )
        if accepted(v, m, b, q, original):
            hits.append({"word": v, "values": list(map(str, yt))})
        w = v
    return {"stop": "cap", "steps": steps, "hits": hits}


def closed_graph(w, m, b, q, original, width, dyadic):
    """Both directed incident edges and the seam, no transient acceptance.

    At layer i admit odd integers within 2*width of the odd rounding of
    q*2^t*y_i, |t|<=dyadic. Original maximum is an optional stronger bound
    even when primitive period drops. A one-valued fixed point is rejected.
    """
    ys = cycle(w, m, b)
    K, M = original
    sets = []
    for y in ys:
        opts = set()
        for t in range(-dyadic, dyadic + 1):
            z = oddnear(q * y * F(2) ** t)
            opts.update(z + 2 * j for j in range(-width, width + 1))
        sets.append({z for z in opts if 0 < F(z, q) < M and m * z + b * q > 0})
    hits = {}
    for z0 in sorted(sets[0]):
        z, zs, es = z0, [], []
        for i in range(len(w)):
            if z not in sets[i]:
                break
            zs.append(z)
            e = v2(m * z + b * q)
            es.append(e)
            z = (m * z + b * q) >> e
        else:
            if z != z0:
                continue
            v = primitive(tuple(es))
            if not accepted(v, m, b, q, original):
                continue
            target = cycle(tuple(es), m, b)
            need(target == [F(z, q) for z in zs], "rounding graph full rows")
            hits[canon(v)] = {
                "word": v,
                "values": list(map(str, cycle(v, m, b))),
                "conductor": target[0].denominator,
            }
    return {"vertices": sum(map(len, sets)), "hits": list(hits.values())}


def comps(k, a):
    for cs in combinations(range(1, a), k - 1):
        b = (0,) + cs + (a,)
        yield tuple(b[i + 1] - b[i] for i in range(k))


def cell(m, b, k, a):
    out = []
    for w in comps(k, a):
        if len(primitive(w)) != k or canon(w) != w:
            continue
        xs = cycle(w, m, b)
        if min(xs) > 0 and xs[0].denominator == 1:
            # Native primitive forcing only: exclude multiples of b.
            if b > 1 and all(x % b == 0 for x in xs):
                continue
            out.append(w)
    return out


def run(name, w, m, b, qs):
    xs = cycle(w, m, b)
    original = (len(w), max(xs))
    bs = bands(w, m, b)
    out = {
        "name": name,
        "m": m,
        "b": b,
        "source": w,
        "source_values": list(map(str, xs)),
        "bands": bs,
        "tests": [],
    }
    for q in qs:
        for v in bs:
            row = {
                "q": q,
                "band": v,
                "band_conductor": cycle(v, m, b)[0].denominator,
                "reclose": [round_reclose(v, m, b, q, original, t) for t in (0, -1, 1)],
                "graphs": {},
            }
            for width, dyadic in ((0, 0), (1, 0), (4, 0), (1, 1), (4, 1), (4, 2)):
                row["graphs"][f"{width},{dyadic}"] = closed_graph(
                    v, m, b, q, original, width, dyadic
                )
            out["tests"].append(row)
    return out


def main():
    sources = [
        ("retained", (1,) * 12 + (2, 3, 7), 3, 1, (1, 13)),
        ("minus5", (1, 2), 3, -1, (1,)),
        ("minus17", (1, 1, 1, 2, 1, 1, 4), 3, -1, (1,)),
        ("five1", (1, 4), 5, 1, (1,)),
    ]
    for m, b, k, a in ((5, 1, 3, 7), (3, 59, 6, 10), (3, 281, 4, 11), (3, 233, 8, 13)):
        for j, w in enumerate(cell(m, b, k, a)):
            sources.append((f"cell{m}_{b}_{j}", w, m, b, (1,)))
    out = [run(*src) for src in sources]
    OUT.write_text(json.dumps(out, indent=2))
    for r in out:
        rc = sorted(
            {
                str(hit["word"])
                for t in r["tests"]
                for f in t["reclose"]
                for hit in f["hits"]
            }
        )
        gr = {
            key: sum(bool(t["graphs"][key]["hits"]) for t in r["tests"])
            for key in ("0,0", "1,0", "4,0", "1,1", "4,1", "4,2")
        }
        print(
            r["name"],
            r["source"],
            "bands",
            len(r["bands"]),
            "reclose",
            rc,
            "graph hits",
            gr,
        )


if __name__ == "__main__":
    main()
