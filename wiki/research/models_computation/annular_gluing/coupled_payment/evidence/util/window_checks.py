"""Exact first tests of the proposed rational-multiplication window method.

Finite experiments, not a universal source-clock certificate. All interval
endpoints are rational and closed; finite scans retain their original band.
"""
from fractions import Fraction as F
from itertools import product
import json

Q = F(8, 9)
R = F(9, 8)


def need(ok, label):
    if not ok:
        raise AssertionError(label)


def merge(intervals):
    out = []
    for lo, hi in sorted(intervals):
        if out and lo <= out[-1][1]:
            out[-1] = (out[-1][0], max(hi, out[-1][1]))
        else:
            out.append((lo, hi))
    return out


def windows(k):
    """S_k for xi/8^k, with all nonadjacent length-k digit prefixes."""
    out = []
    for ds in product((0, 1), repeat=k):
        if any(a == b == 1 for a, b in zip(ds, ds[1:])):
            continue
        poly = sum((e * Q**j for j, e in enumerate(ds)), F(0))
        mod = 8**k
        residue = poly.numerator * pow(poly.denominator, -1, mod) % mod
        tail = F(72 if ds[-1] else 81, 17)
        lo = (residue - poly - Q**k * tail) / mod
        hi = (residue - poly) / mod
        # A representative on the circle, with 0 and 1 both kept as endpoints.
        for a in range(lo.numerator // lo.denominator, hi.numerator // hi.denominator + 1):
            out.append((max(F(0), lo-a), min(F(1), hi-a)))
        if hi == 0:
            out.append((F(1), F(1)))
    return merge(out)


def contains(x, intervals):
    u = x - x.numerator // x.denominator
    return any(lo <= u <= hi for lo, hi in intervals)


def clip_periodic(lo, hi, allowed):
    """Intersect one real interval with the integer translates of allowed."""
    out = []
    for a, b in allowed:
        first = -((b-lo).numerator // (b-lo).denominator)
        last = (hi-a).numerator // (hi-a).denominator
        for z in range(first, last+1):
            left, right = max(lo, z+a), min(hi, z+b)
            if left <= right:
                out.append((left, right))
    return merge(out)


def bounded_survivors(k, left, right, steps=300):
    allowed = windows(k)
    current = clip_periodic(F(left), F(right), allowed)
    counts = [len(current)]
    witness = None
    for t in range(1, steps+1):
        if not current:
            return {"k": k, "band": [left, right], "empty_at": t-1,
                    "max_intervals": max(counts), "counts": counts,
                    "last_witness": str(witness)}
        witness = (current[0][0]+current[0][1]) / (2*R**(t-1))
        # These are current images, never fresh independently chosen sources.
        current = merge([piece for lo, hi in current
                         for piece in clip_periodic(R*lo, R*hi, allowed)])
        counts.append(len(current))
    return {"k": k, "band": [left, right], "empty_at": None,
            "max_intervals": max(counts), "counts": counts,
            "last_witness": str(witness)}


def g(x, y, p=9, q=8):
    return p*(x % q)+y//q


def ca(a, b, c):
    return g(g(a, b), g(b, c))


def base72(x, imin, imax):
    # coordinate i has weight 72**(-i)
    out = {}
    for i in range(imin, imax+1):
        scaled = x*F(72)**i
        out[i] = (scaled.numerator // scaled.denominator) % 72
    return out


def local_rule_check():
    count = 0
    for x in (F(0), F(1), F(8**30), F(27*76, 256), F(501, 17), F(1, 9)):
        c = base72(x, -36, 36)
        nxt = base72(R*x, -35, 35)
        for i in range(-35, 36):
            need(ca(c[i-1], c[i], c[i+1]) == nxt[i], "base72 exact local rule")
            count += 1
    return count


def finite_patterns():
    rows = []
    for k in (1, 2, 3):
        allowed = windows(k)
        for horizon in (1, 2, 4, 8, 16, 32, 64, 128):
            zeta = F(8**horizon)
            need(all(contains(zeta*R**t, allowed) for t in range(horizon+1)),
                 "positive finite survivor family")
            # Native mixed word f^h is compatible at p=2*8^h-5.
            p = 2*8**(horizon+k)-5
            n = p
            for _ in range(horizon+k):
                for exponent in (1, 2):
                    raw = 3*n+1
                    need((raw & -raw).bit_length()-1 == exponent, "native f family")
                    n = raw >> exponent
            rows.append({"k": k, "horizon": horizon,
                         "zeta": str(zeta), "native_p_bits": p.bit_length()})
    return rows


def projection_correlation(max_weight=16):
    """Real windows derived from the same finite word add no new filter."""
    count = [0, 0, 0]
    word_count = 0
    stack = [()]
    while stack:
        eps = stack.pop()
        h = len(eps)
        if h:
            mod = 2*8**h
            poly = sum((e*Q**j for j,e in enumerate(eps)), F(0))
            shift = F(4,27)*poly
            y = shift.numerator*pow(shift.denominator,-1,mod)%mod
            if y <= 5:
                y += mod
            xi = F(27*y,4)-poly
            need(xi > 0, "positive truncated anchor")
            for k in (1,2,3):
                allowed = windows(k)
                for t in range(max(0,h-k)):
                    need(contains(xi*R**t/8**k, allowed), "correlated real projection")
                    count[k-1] += 1
            word_count += 1
        if h < max_weight:
            stack.append(eps+(0,))
        if h+2 <= max_weight:
            stack.append(eps+(1,0))
    return {"words": word_count, "checks_by_k": count,
            "new_real_window_exclusions": 0}


def main():
    need(windows(1) == [(F(0), F(0)), (F(8, 17), F(1))], "S1")
    need(windows(2) == [(F(0), F(0)), (F(1, 17), F(1, 9)), (F(16, 17), F(1))], "S2")
    rows = {"windows": {k: [[str(a), str(b)] for a,b in windows(k)] for k in (1,2,3)},
            "local_rule_checks": local_rule_check(), "finite_patterns": finite_patterns()}
    rows["bounded"] = [bounded_survivors(k, 1, upper) for k in (1,2,3)
                       for upper in (72, 5184)]
    for row in rows["bounded"]:
        w = F(row["last_witness"])
        need(row["empty_at"] is not None, "finite test exhaustion")
        need(all(contains(w*R**t, windows(row["k"])) for t in range(row["empty_at"])),
             "last witness persists from the same original")
        need(not contains(w*R**row["empty_at"], windows(row["k"])), "last witness exits")
    rows["projection_correlation"] = projection_correlation()
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
