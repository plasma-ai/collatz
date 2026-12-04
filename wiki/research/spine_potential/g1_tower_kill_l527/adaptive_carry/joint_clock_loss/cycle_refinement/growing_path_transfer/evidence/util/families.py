"""Exact first tests of closure transfer and two smooth-binomial families.

All searches are finite. Logarithmic floors use integer comparisons.
Inputs resolve relative to this file; this module writes no output.
"""

import json
import sys
from math import gcd, log2
from pathlib import Path

sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parents[1]
CYCLES = HERE.parents[1] / "evidence/assets/finite_cycles.json"


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def val(n, p):
    require(n > 0, "Failed exact check: n > 0")
    a = 0
    while n % p == 0:
        n //= p
        a += 1
    return a


def small(C, K):
    if C <= 0:
        return False
    bits = C.bit_length()
    if 1000 * (bits - 1) > 951 * K:
        return False
    if 1000 * bits <= 951 * K:
        return True
    return C**1000 <= 1 << 951 * K


def unit_edge(m, n, D, K, C, q=3, s=1):
    require(min(m, n, C, D, K) > 0, "Failed exact check: min(m, n, C, D, K) > 0")
    require(
        gcd(m * n * C, 2 * q) == 1, "Failed exact check: gcd(m * n * C, 2 * q) == 1"
    )
    require(
        n << K == q**D * m + s * C, "Failed exact check: n << K == q ** D * m + s * C"
    )


def saved_path():
    data = json.loads((HERE / "assets/slow_clock_path.json").read_text())
    m = int(data["source"])
    N = E = 0
    out = []
    for j, edge in enumerate(data["sequence"]):
        D, K, C = (int(edge["D"]), int(edge["K"]), int(edge["C"]))
        require(min(D, K) >= 2, "Failed exact check: min(D, K) >= 2")
        n, rem = divmod(3**D * m + C, 1 << K)
        require(rem == 0, "Failed exact check: rem == 0")
        unit_edge(m, n, D, K, C)
        require(small(C, K), "Failed exact check: small(C, K)")
        N += K
        E += D
        require(
            n * (1 << N) <= (1 << data["growth_constant"]) * 3**N,
            "Failed exact check: n * (1 << N) <= (1 << data['growth_constant']) * 3 ** N",
        )
        ck = (9 * n).bit_length()
        cc = (1 << ck) - 9 * n
        unit_edge(n, 1, 2, ck, cc)
        out.append(
            {
                "prefix": j + 1,
                "bank_bits": n.bit_length(),
                "N": N,
                "E": E,
                "closing_K": ck,
                "closing_C": str(cc),
                "closing_passes_floor": small(cc, ck),
            }
        )
        m = n
    require(
        N == 10769 and E == 10715 and (m.bit_length() == 6214),
        "Failed exact check: N == 10769 and E == 10715 and (m.bit_length() == 6214)",
    )
    return out


def cycle_replay():
    asset = CYCLES
    rows = json.loads(asset.read_text())
    results = []
    for row in rows:
        q, s = (row["q"], row["sign"])
        edges = row["edges"]
        for i, e in enumerate(edges):
            unit_edge(e["m"], e["n"], e["D"], e["K"], e["C"], q, s)
            require(
                e["n"] == edges[(i + 1) % len(edges)]["m"],
                "Failed exact check: e['n'] == edges[(i + 1) % len(edges)]['m']",
            )
        N, D = (sum(e["K"] for e in edges), sum(e["D"] for e in edges))
        b = D
        a = S = 0
        for e in edges:
            b -= e["D"]
            S += (1 << a) * q**b * e["C"]
            a += e["K"]
        Delta = (1 << N) - q**D
        require(
            Delta * edges[0]["m"] == s * S,
            "Failed exact check: Delta * edges[0]['m'] == s * S",
        )
        a = 0
        b = D
        P = q**D * edges[0]["m"]
        for e in edges:
            b -= e["D"]
            P += s * (1 << a) * q**b * e["C"]
            a += e["K"]
            require(
                P == (1 << a) * q**b * e["n"],
                "Failed exact check: P == (1 << a) * q ** b * e['n']",
            )
        results.append(
            {
                "name": row["name"],
                "q": q,
                "sign": s,
                "t": len(edges),
                "N": N,
                "D": D,
                "all_pointwise": all(small(e["C"], e["K"]) for e in edges),
                "fails": sum(not small(e["C"], e["K"]) for e in edges),
                "mean": (0.99 * N - sum(log2(e["C"]) for e in edges)) / len(edges),
            }
        )
    return results


def aligned_families(Amax=256, Dmax=256):
    out = []
    for q, s in ((3, 1), (3, -1), (5, 1)):
        count = floor_count = 0
        max_floor = 0
        sample = []
        for a in range(1, Amax + 1):
            r = val(q**a - s, 2)
            m = q**a - s >> r
            for D in range(1, Dmax + 1):
                rn = val(q ** (a + D) - s, 2)
                K = rn - r
                if K <= 0:
                    continue
                C, rem = divmod(q**D - 1, 1 << r)
                require(
                    rem == 0 and C % 2 == 1,
                    "Failed exact check: rem == 0 and C % 2 == 1",
                )
                n = q ** (a + D) - s >> rn
                unit_edge(m, n, D, K, C, q, s)
                count += 1
                if small(C, K):
                    floor_count += 1
                    max_floor = max(max_floor, min(D, K))
                    sample.append(
                        {
                            "a": a,
                            "D": D,
                            "K": K,
                            "r": r,
                            "r_next": rn,
                            "m": str(m),
                            "n": str(n),
                            "C": str(C),
                        }
                    )
        out.append(
            {
                "q": q,
                "sign": s,
                "Amax": Amax,
                "Dmax": Dmax,
                "aligned_edges": count,
                "floor_edges": floor_count,
                "max_min_DK": max_floor,
                "sample": sample[:12],
            }
        )
    return out


def membership_and_unaligned(Amax=160, Dmax=100, Kmax=160):
    """Probe the missing closure assertion, not an asymptotic census."""
    out = []
    for q, s in ((3, 1), (3, -1), (5, 1)):
        banks = {}
        for a in range(1, Amax + 1):
            r = val(q**a - s, 2)
            m = q**a - s >> r
            banks.setdefault(m, []).append([a, r])
        powers = {D: q**D for D in range(2, Dmax + 1)}
        limits = {K: 1 << K for K in range(2, Kmax + 1)}
        unaligned = []
        aligned = []
        for m, pars in banks.items():
            for D, qd in powers.items():
                x = qd * m
                for K, b in limits.items():
                    n = x // b + 1 if s > 0 else x // b
                    C = s * (b * n - x)
                    if n not in banks or not small(C, K):
                        continue
                    if gcd(n * C, 2 * q) != 1:
                        continue
                    unit_edge(m, n, D, K, C, q, s)
                    same = any(
                        (
                            an == a + D and rn == r + K
                            for a, r in pars
                            for an, rn in banks[n]
                        )
                    )
                    row = {
                        "m": str(m),
                        "n": str(n),
                        "D": D,
                        "K": K,
                        "C": str(C),
                        "from_exponents": pars,
                        "to_exponents": banks[n],
                    }
                    (aligned if same else unaligned).append(row)
        shared = []
        for b in range(1, 2049):
            z = (1 << b) + s
            r = val(z, q)
            m = z // q**r
            if m in banks:
                shared.append(
                    {
                        "bank": str(m),
                        "q_parameters": banks[m],
                        "two_exponent": b,
                        "q_valuation": r,
                    }
                )
        out.append(
            {
                "q": q,
                "sign": s,
                "Amax": Amax,
                "Dmax": Dmax,
                "Kmax": Kmax,
                "unaligned_count": len(unaligned),
                "aligned_count": len(aligned),
                "unaligned": unaligned[:12],
                "shared": shared,
                "duplicates": {str(m): ps for m, ps in banks.items() if len(ps) > 1},
            }
        )
    return out
