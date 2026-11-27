"""Author replay of the prescribed even-flow inputs; writes ignored output only.

The rank-one decision enumerates divisors of a nonzero determinant and
intersects exact open coefficient intervals. There is no coefficient cap.
The rank-two leg retains and replays an actual positive witness; it is not
a decision algorithm for negative instances.
"""
from __future__ import annotations

from evidence_support import OUT, ASSETS, require

import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import even_image as old

sys.set_int_max_str_digits(0)


def context(name, left, right, h, t):
    data = json.loads(old.ASSET.read_text())
    words = {name: w for name, w, mu, c in data["sources"]}
    words.update({"long trial " + str(r["trial"]): r["word"] for r in data["long"]})
    w = words[name]
    D, nums = old.source(w)
    cut = min(range(len(w)), key=nums.__getitem__)
    w = w[cut:] + w[:cut]
    D, nums = old.source(w)
    bits = old.shortcut(w)
    lo, hi = old.mass_bins(w, 16)
    indices = list(range(left, right + 1))
    rows = old.affine_rows(bits, list(range(left, right + 2)))
    residues = {i: old.context_residues(bits, i, h, t) for i in indices}
    weights = {i: a * (lo + hi) + 2 * b for i, (a, b) in rows.items()}
    paths, even = old.parity_basis(indices, bits, residues, weights)
    L = min([0] + [residues[i][2][0] for i in indices])
    R = max([0] + [residues[i][2][1] for i in indices])
    r, Q = old.root_class(bits, L, R)
    m0 = r + Q * math.floor((lo - r) / Q)
    require((m0 < lo <= hi < m0 + Q), 'exact obligation at line 43')
    tl, th = (lo - m0) / Q, (hi - m0) / Q

    def vec(c):
        a, b = old.form(c, rows)
        v = (a * m0 + b, a * (m0 + Q) + b)
        require((all(x.denominator == 1 for x in v)), 'exact obligation at line 49')
        return tuple(int(x) for x in v)

    return locals()


def val(v, t):
    return v[0] * (1 - t) + v[1] * t


def combine_congruence(x, m, y, n):
    g = math.gcd(m, n)
    if (y - x) % g:
        return None
    n0 = n // g
    k = ((y - x) // g) * pow(m // g, -1, n0) % n0 if n0 > 1 else 0
    mod = m * n0
    return (x + m * k) % mod, mod


def linear_congruence(a, b, n):
    g = math.gcd(a, n)
    if b % g:
        return None
    q = n // g
    return ((b // g) * pow(a // g, -1, q) % q, q) if q > 1 else (0, 1)


def rank_one():
    c = context("modified 306", -208, 59, 6, 8)
    require((len(c["even"]) == 1), 'exact obligation at line 79')
    e = c["vec"](c["even"][0])
    out = {"name": c["name"], "full_window": [c["L"], c["R"]],
           "Q_bits": c["Q"].bit_length(), "even_image_generator": list(map(str, e)),
           "pairs": []}
    for p, q, base in c["paths"]:
        f = c["vec"](base)
        o = c["vec"]({p: 1, q: -1})
        cross = f[0] * e[1] - f[1] * e[0]
        require((cross != 0), "The finite-divisor reduction needs this hypothesis.")
        native = old.native_part(cross)
        a2 = (native & -native).bit_length() - 1
        a3 = 0
        while native % (3 ** (a3 + 1)) == 0:
            a3 += 1
        candidates = set()
        max_per_interval = 0
        witness_intervals = []
        for u in range(a2 + 1):
            for v in range(a3 + 1):
                a = 2 ** u * 3 ** v
                cc = (0, 1)
                for f_i, e_i in zip(f, e):
                    next_c = linear_congruence(e_i, -f_i, a)
                    cc = combine_congruence(*cc, *next_c) if next_c is not None else None
                    if cc is None:
                        break
                if cc is None:
                    continue
                low = high = None
                possible = True
                for t in (c["tl"], c["th"]):
                    f_t, e_t = val(f, t), val(e, t)
                    if not e_t:
                        if abs(f_t) >= a:
                            possible = False
                        continue
                    x, y = sorted(((-a - f_t) / e_t, (a - f_t) / e_t))
                    low = x if low is None else max(low, x)
                    high = y if high is None else min(high, y)
                if not possible or low is None or low >= high:
                    continue
                k0, step = cc
                first_n = math.floor((low - k0) / step) + 1
                last_n = math.ceil((high - k0) / step) - 1
                count = max(0, last_n - first_n + 1)
                max_per_interval = max(max_per_interval, count)
                if count:
                    witness_intervals.append([u, v, str(low), str(high), str(k0), str(step), count])
                for n in range(first_n, last_n + 1):
                    candidates.add(k0 + step * n)
        records = []
        for k in sorted(candidates):
            fv = tuple(f_i + k * e_i for f_i, e_i in zip(f, e))
            gv = tuple((f_i + 2 * o_i) // 2 for f_i, o_i in zip(fv, o))
            require((all((f_i + 2 * o_i) % 2 == 0 for f_i, o_i in zip(fv, o))), 'exact obligation at line 134')
            divisors = [old.native_part(math.gcd(*v)) for v in (fv, gv)]
            require((all(divisors)), 'exact obligation at line 136')
            bounds = [max(abs(val(v, t)) for t in (c["tl"], c["th"])) / a
                      for v, a in zip((fv, gv), divisors)]
            coeff = old.add(base, c["even"][0], k)
            replay = old.replay(coeff, c["rows"], c["r"], c["Q"], c["lo"], c["hi"],
                                F(c["nums"][0], c["D"]))
            require(([r[0] for r in replay[2]] == divisors), 'exact obligation at line 142')
            require((all(b == r[1] / r[0] for b, r in zip(bounds, replay[2]))), 'exact obligation at line 143')
            require((not all(b < 1 for b in bounds)), 'exact obligation at line 144')
            records.append({"k": str(k), "divisors": divisors,
                            "bounds": list(map(str, bounds)), "strict": [b < 1 for b in bounds]})
        out["pairs"].append({"pair": [p, q], "cross": str(cross),
                              "native_cross_valuations": [a2, a3],
                              "base": list(map(str, f)), "odd": list(map(str, o)),
                              "largest_progression_length": max_per_interval,
                              "candidate_count": len(candidates), "candidates": records,
                              "nonempty_divisor_intervals": witness_intervals})
    require(([x["candidate_count"] for x in out["pairs"]] == [0, 1, 1, 2, 0, 0, 0, 0]), 'exact obligation at line 153')
    (OUT / "rank_one.json").write_text(json.dumps(out, indent=2) + "\n")
    print("rank-one: all eight pairs fail, no cap; candidate counts",
          [x["candidate_count"] for x in out["pairs"]], flush=True)


def rank_two():
    witnesses = []
    original = old.replay

    def save_replay(coeff, rows, r, Q, lo, hi, z, mu=3):
        result = original(coeff, rows, r, Q, lo, hi, z, mu)
        require((result[0] and result[1]), 'exact obligation at line 165')
        witnesses.append({"coefficients": [[i, str(k)] for i, k in sorted(coeff.items())],
                          "class": [str(r), str(Q)], "paid_interval": [str(lo), str(hi)],
                          "rows": [[i, str(a), str(b)] for i, (a, b) in sorted(rows.items())],
                          "source": str(z),
                          "divisors_bounds_values": [[str(x) for x in row] for row in result[2]]})
        return result

    old.replay = save_replay
    data = json.loads(old.ASSET.read_text())
    w = next(r["word"] for r in data["long"] if r["trial"] == 1)
    result = old.run("long trial 1", w, -610, 20, 4, 8, pair_limit=2)
    require((len(witnesses) >= 1), 'exact obligation at line 177')
    old.replay = original
    (OUT / "rank_two_witness.json").write_text(json.dumps(witnesses, indent=1) + "\n")
    (OUT / "rank_two_summary.json").write_text(json.dumps(result, indent=1) + "\n")
    print("rank-two: replayed actual joint-strict witness, divisors",
          witnesses[0]["divisors_bounds_values"][0][0],
          witnesses[0]["divisors_bounds_values"][1][0], flush=True)


def cr_checks():
    # A valid primitive seam pair can be strict while the interval is inhabited.
    D, nums = old.source([1, 2, 2, 2, 2, 2])
    require((D == 1319 and nums[0] == 1805), 'exact obligation at line 189')
    lo, hi = F(729, D), F(4096, D)
    bits = old.shortcut([1, 2, 2, 2, 2, 2])
    r, Q = old.root_class(bits, -2, 1)
    require(((r, Q) == (1, 6)), 'exact obligation at line 193')
    row = (-F(1, 3), F(1, 3))
    shift = (-F(1, 2), F(1, 2))
    bounds = [max(abs(a * lo + b), abs(a * hi + b)) / M
              for (a, b), M in ((row, 2), (shift, 3))]
    require((bounds[0] == bounds[1] == F(2777, 7914) < 1), 'exact obligation at line 198')
    require(([x for x in range(math.ceil(lo), math.floor(hi) + 1) if (x - r) % Q == 0] == [1]), 'exact obligation at line 199')
    # Literal clearing does not scale the COMPLETE ordinary class by q.
    bits = old.shortcut([1, 1, 3])
    require((old.root_class(bits, 0, 2) == (3, 4)), 'exact obligation at line 202')
    require((old.root_class(bits, 0, 2, forcing=5) == (3, 4)), 'exact obligation at line 203')
    require((math.gcd(3 - 3, 4) == math.gcd(3 - 15, 4) == 4), 'exact obligation at line 204')
    require((math.gcd(15 - 15, 20) == 20), 'exact obligation at line 205')  # Only the sublattice 5C scales.
    out = {"seam_pair": {"D": D, "S": nums[0], "class": [r, Q], "root_set": [1],
                         "bound": str(bounds[0]), "source_values": ["-162/1319", "-243/1319"]},
           "clearing": {"q": 5, "unit_class": [3, 4], "cleared_class": [3, 4],
                        "scaled_sublattice": [15, 20], "unit_and_cleared_complete_divisor": 4}}
    (OUT / "cr_checks.json").write_text(json.dumps(out, indent=2) + "\n")
    print("CR: seam-pair and literal-class-clearing corrections replayed", flush=True)


if __name__ == "__main__":
    cr_checks()
    rank_one()
    rank_two()
