"""Exact path census and explicitly numerical Fourier first tests.

Writes disposable products only under ignored output/. No convergence or asymptotic rate is tested.
The complete forward paths are integer paths; all displayed path weights are
rational. Fourier magnitudes and entropy are exploratory binary64 diagnostics.
"""

from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import json
import math

import numpy as np


HERE = Path(__file__).resolve().parent / "output"
HERE.mkdir(exist_ok=True)


def exact_law(base, depth):
    law = [Fraction(1)]
    for _ in range(depth):
        q = len(law) * 3
        period = 2 * (q // 3)
        nxt = [Fraction(0) for _ in range(q)]
        for a in range(1, period + 1):
            pa = Fraction((base - 1) * base ** (period - a), base ** period - 1)
            inv = pow(2, -a, q)
            for y, value in enumerate(law):
                nxt[((3 * y + 1) * inv) % q] += pa * value
        if sum(nxt) != 1:
            raise AssertionError("probability normalization")
        law = nxt
    return law


def fourier_diagnostic(prob):
    q = len(prob)
    ft = np.abs(np.fft.fft(prob))
    primitive = ft.copy()
    primitive[::3] = 0
    k = int(primitive.argmax())
    return {"primitive_max": float(primitive[k]), "argmax": k,
            "at_one": float(ft[1]),
            "largest_atom": float(prob.max()),
            "collision": float(np.dot(prob, prob))}


def affine_law(base, depth=10):
    law = np.ones(1)
    rows = []
    for n in range(1, depth + 1):
        q = 3 ** n
        nxt = np.zeros(q)
        shifted = 3 * np.arange(q // 3, dtype=np.int64) + 1
        inv = 1
        for a in range(1, 81):
            inv = (inv * pow(2, -1, q)) % q
            nxt[(shifted * inv) % q] += law * (base - 1) * base ** (-a)
        if abs(float(nxt.sum()) - 1) > 1e-12:
            raise AssertionError("float probability normalization")
        coarse = nxt.reshape(3, q // 3).sum(axis=0)
        if np.max(np.abs(coarse - law)) > 1e-12:
            raise AssertionError("projective consistency")
        osc = float(np.abs(nxt - np.tile(coarse / 3, 3)).sum())
        pos = nxt[nxt > 0]
        ent = float(-np.dot(pos, np.log(pos)))
        row = {"depth": n, "fine_digit_l1": osc, "entropy": ent,
               "entropy_per_step": ent / n, **fourier_diagnostic(nxt)}
        if base == 4.0:
            # All positive odd representatives in one period of length 2q.
            residues = np.arange(q, dtype=np.int64)
            positive = residues + (residues % 2 == 0) * q
            neg_residues = (-residues) % q
            negative = neg_residues + (neg_residues % 2 == 0) * q
            pos_trace, neg_trace = 0.0, 0.0
            periods = 64
            for j in range(periods):
                pos_trace += q * float(np.dot(nxt, (positive + 2 * q * j).astype(float) ** -2))
                neg_trace += q * float(np.dot(nxt, (negative + 2 * q * j).astype(float) ** -2))
            row["positive_trace_lower_float"] = pos_trace
            row["negative_trace_lower_float"] = neg_trace
            row["exact_period_tail_upper"] = str(Fraction(1, 4 * q * (periods - 1)))
            cutoff = math.isqrt(q * n)
            cutoff += cutoff * cutoff < q * n
            small = positive <= cutoff
            row["positive_cutoff"] = cutoff
            row["positive_weighted_head_float"] = q * float(
                np.dot(nxt[small], positive[small].astype(float) ** -2))
            row["exact_head_to_trace_upper"] = str(Fraction(1, n) + Fraction(1, 2 * q))
            if neg_trace < (9 / 4) ** n:
                raise AssertionError("negative fixed source lost")
        rows.append(row)
        law = nxt
    return {"base": base, "exponent_tail_per_step": base ** (-80),
            "input_entropy": math.log(base) * base / (base - 1) - math.log(base - 1),
            "rows": rows}


def path_record(y, target, steps):
    z, A, B, Q, peak, word = y, 1, 0, 1, y, []
    for _ in range(steps):
        bit = z % 2
        word.append(bit)
        if bit:
            A, B = 3 * A, 3 * B + Q
            z = (3 * z + 1) // 2
        else:
            z //= 2
        Q *= 2
        peak = max(peak, z)
        if A * y + B != Q * z:
            raise AssertionError("affine coordinate")
    if z != target:
        raise AssertionError("wrong endpoint")
    return {"source": y, "endpoint": z, "depth": steps, "A": A,
            "B": B, "Q": Q, "peak": peak, "word": "".join(map(str, word))}


def weighted_stats(records, max_digit=10):
    if not records:
        return {"count": 0}
    top_t = max(r[1] for r in records)
    weights = [9 ** r[2] * 4 ** (top_t - r[1]) for r in records]
    total = sum(weights)
    probs = [float(Fraction(w, total)) for w in weights]
    j = max(range(len(weights)), key=weights.__getitem__)
    first = min(records)
    row = {"count": len(records), "min_source": first[0],
           "total_clock_square": str(Fraction(total, 4 ** top_t)),
           "largest_source_atom": {"source": records[j][0],
                                    "probability": str(Fraction(weights[j], total))},
           "max_depth": top_t, "max_peak": max(r[3] for r in records),
           "fourier": {}}
    for digit in range(1, max_digit + 1):
        q = 3 ** digit
        hist = np.bincount([r[0] % q for r in records], weights=probs, minlength=q)
        row["fourier"][digit] = fourier_diagnostic(hist)
    return row


def stopped_paths(N, roots):
    # Each entry retains source, depth, odd count and exact maximum, so
    # the confined mask is a complete physical guard, not a source cut.
    data = defaultdict(list)
    roots = set(roots)
    completed = 0
    for y in range(1, N + 1):
        z, t, m, peak = y, 0, 0, y
        seen = set()
        while z not in seen:
            if z in roots:
                data[z].append((y, t, m, peak))
            seen.add(z)
            if z == 1:
                completed += 1
                break
            if z % 2:
                z = (3 * z + 1) // 2
                m += 1
            else:
                z //= 2
            t += 1
            peak = max(peak, z)
            if t > 10000:
                raise RuntimeError("unfinished finite census")
    if completed != N:
        raise AssertionError("finite orbits not all closed")
    out = {"N": N, "completed_sources": completed, "roots": {}}
    exact_rows = {}
    for root in sorted(roots):
        records = data[root]
        anchor = min(records)
        anchor_t = anchor[1]
        rr = {"smallest_source_path": path_record(anchor[0], root, anchor_t),
              "source_only_all_depths": weighted_stats(records),
              "confined_all_depths": weighted_stats([r for r in records if r[3] <= N]),
              "fixed_depths": {}}
        for t in sorted({4, 8, 12, 16, 24, 32, 48, 64, anchor_t}):
            same_depth = [r for r in records if r[1] == t]
            if same_depth:
                rr["fixed_depths"][t] = {
                    "source_only": weighted_stats(same_depth),
                    "confined": weighted_stats([r for r in same_depth if r[3] <= N])}
        # Fixed-root affine offset degeneracy, with exact full conductor.
        checks = 0
        for y, t, m, _ in records:
            A, Q = 3 ** m, 2 ** t
            B = Q * root - A * y
            if B < 0:
                raise AssertionError("positive carry")
            for digit in range(1, min(m, 10) + 1):
                q = 3 ** digit
                if B * pow(Q, -1, q) % q != root % q:
                    raise AssertionError("fixed endpoint offset")
                checks += 1
        rr["exact_offset_congruences"] = checks
        out["roots"][root] = rr
        exact_rows[root] = records
    (HERE / f"stopped_paths_{N}_records.json").write_text(json.dumps(exact_rows) + "\n")
    return out


def main():
    pair_rows = [path_record(y, 26, 6) for y in (19, 56, 18)]
    for row in pair_rows:
        # Each complete word has exactly one original source in [1,64].
        A, B, Q = (row[k] for k in ("A", "B", "Q"))
        residue = -B * pow(A, -1, Q) % Q
        if residue != row["source"]:
            raise AssertionError("singleton source phase")
        row["source_residue"] = residue
    laws = {"tao_geometric": affine_law(2.0),
            "critical_square": affine_law(4.0),
            "tempered_p_5_4": affine_law(2 ** 1.25)}
    exact = {"tao_mod9": list(map(str, exact_law(2, 2))),
             "square_mod9": list(map(str, exact_law(4, 2)))}
    if exact_law(2, 2) != [Fraction(x, 63) for x in (0, 8, 16, 0, 11, 4, 0, 2, 22)]:
        raise AssertionError("Tao reference law")
    # Haar density = 3^k times the p_a law, at every full ternary residue.
    # k=1: original shortcut odd-run weights sum to 3/5 or 12/5.
    if [3 * x for x in exact_law(4, 1)] != [0, Fraction(3, 5), Fraction(12, 5)]:
        raise AssertionError("square accelerated transfer")
    # Independent source-side census verifies the positive trace identity.
    # Positive carry bounds every omitted original odd source by y^(-2).
    source_cut = 65536
    source_trace = [0.0] * 10
    for y in range(1, source_cut + 1, 2):
        z, exponent = y, 0
        for k in range(1, 11):
            z = 3 * z + 1
            a = (z & -z).bit_length() - 1
            z >>= a
            exponent += a
            source_trace[k - 1] += float(Fraction(9 ** k, 4 ** exponent * z * z))
    for row, subtotal in zip(laws["critical_square"]["rows"], source_trace):
        lo = row["positive_trace_lower_float"]
        tail = float(Fraction(row["exact_period_tail_upper"]))
        if lo > subtotal + 1 / source_cut + 1e-10 or lo + tail < subtotal - 1e-10:
            raise AssertionError("positive trace source/period mismatch")
        row["source_trace_through_65536_float"] = subtotal
        row["exact_omitted_source_upper"] = str(Fraction(1, source_cut))
    results = {"singleton_pairs": pair_rows, "exact_laws": exact,
               "affine_laws": laws,
               "stopped": [stopped_paths(4096, [3077, 4095]),
                           stopped_paths(65536, [55667, 50165, 63665, 52487, 65535, 65533])]}
    (HERE / "stopped_law.json").write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps({"pair_rows": pair_rows, "exact_laws": exact,
                      "law_depth_10": {k: v["rows"][-1] for k, v in laws.items()},
                      "roots": [{"N": s["N"], "e": int(e),
                                 "ymin": r["smallest_source_path"]["source"],
                                 "anchor_depth": r["smallest_source_path"]["depth"],
                                 "anchor_peak": r["smallest_source_path"]["peak"],
                                 "all_count": r["source_only_all_depths"]["count"],
                                 "confined_count": r["confined_all_depths"]["count"],
                                 "source_phi_59049": r["source_only_all_depths"]["fourier"][10],
                                 "confined_phi_59049": r["confined_all_depths"]["fourier"][10]}
                                for s in results["stopped"] for e, r in s["roots"].items()]}, indent=2))


if __name__ == "__main__":
    main()
