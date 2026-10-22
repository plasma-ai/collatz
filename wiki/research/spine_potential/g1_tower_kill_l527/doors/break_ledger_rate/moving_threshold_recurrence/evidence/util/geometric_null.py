"""Exact Haar-cell reconstruction, independent direct and affine counts."""

from collections import Counter
from fractions import Fraction
import json


def v2(n):
    if not n:
        raise ValueError("zero valuation")
    return (n & -n).bit_length() - 1


def run():
    cells = 0
    pd_barrier_cells = 0
    mutations = Counter()
    for d in range(1, 25):
        c = 3**d
        for g in range(1, 9):
            for K in (2, 3, 6, 10):
                mod = 1 << (g + K)
                step = 1 << (g + 1)
                base = ((1 + (1 << g)) * pow(c, -1, step)) % step
                ms = list(range(base, mod, step))
                ds = [v2(((c * m - 1) >> g) + 1) for m in ms]
                if len(ms) != 1 << (K - 1):
                    raise RuntimeError("class size")
                if any(v2(c * m - 1) != g for m in ms):
                    raise RuntimeError("wrong conditioning")
                for k in range(1, K + 1):
                    count = sum(z >= k for z in ds)
                    expected = 1 << (K - k)
                    if count != expected:
                        raise RuntimeError((d, g, K, k, count, expected))
                    mutations["threshold_shift"] += sum(z >= k + 1 for z in ds) != expected
                    mutations["conditioning_dropped"] += Fraction(count, mod // 2) != Fraction(1, 1 << (k - 1))
                # Necessary next-anchor part of the source-pd event only.
                # Full suffix-pd conditioning is stricter and is not modeled.
                cap = (5 * d + 2 * g) // 3
                if cap < K:
                    allowed = [z for z in ds if z <= cap]
                    for k in range(1, cap + 2):
                        probability = Fraction(sum(z >= k for z in allowed), len(allowed))
                        expected = Fraction((1 << (cap + 1 - k)) - 1, (1 << cap) - 1)
                        if probability != expected:
                            raise RuntimeError("source-pd necessary barrier")
                        mutations["source_pd_barrier_ignored"] += probability != Fraction(1, 1 << (k - 1))
                    pd_barrier_cells += 1
                wrong_base = pow(c, -1, step)
                mutations["wrong_gap_class"] += v2(c * wrong_base - 1) != g
                # Refine the final tail by one bit. Half of it is genuinely deeper.
                lifted = ms + [m + mod for m in ms]
                exact = sum(v2(((c * m - 1) >> g) + 1) == K for m in lifted)
                tail = sum(v2(((c * m - 1) >> g) + 1) >= K for m in lifted)
                if (exact, tail) != (1, 2):
                    raise RuntimeError("tail refinement")
                mutations["censored_tail_as_exact"] += exact != tail
                cells += 1
    direct = 0
    for d in range(1, 8):
        c = 3**d
        K = 8
        for g in range(1, 5):
            ds = []
            for m in range(1, 1 << (g + K), 2):
                if v2(c * m - 1) == g:
                    ds.append(v2((c * m - 1) // (1 << g) + 1))
            if any(sum(z >= k for z in ds) != 1 << (K - k) for k in range(1, K + 1)):
                raise RuntimeError("independent direct count")
            direct += 1
    gaps = 0
    for d in range(1, 25):
        J = 10
        counts = Counter(v2(3**d * m - 1) for m in range(1, 1 << (J + 1), 2))
        total = sum(counts.values())
        entry = total - counts[1]
        for t in range(1, J + 1):
            if Fraction(counts[t], total) != Fraction(1, 1 << t):
                raise RuntimeError("unconditioned gap")
            if t >= 2 and Fraction(counts[t], entry) != Fraction(1, 1 << (t - 1)):
                raise RuntimeError("entry gap")
            mutations["entry_null_on_unconditioned_domain"] += Fraction(counts[t], total) != Fraction(1, 1 << (t - 1))
        if sum(n for g, n in counts.items() if g > J) != 1:
            raise RuntimeError("gap tail")
        gaps += 1
    bank_cells = 0
    for d in range(2, 9):
        h = (3**d).bit_length() - 2
        payments = []
        for m in range(1, 1 << (h + 2), 2):
            if v2(3**d * m - 1) != 1:
                continue
            dp = v2(3**d * m + 1) - 1
            mp = (3**d * m + 1) >> (dp + 1)
            if mp > m:
                payments.append((mp // m).bit_length() - 1)
        if len(payments) != (1 << h) - 1:
            raise RuntimeError("exit-conditioned cell size")
        for j in range(1, h + 1):
            probability = Fraction(sum(b >= j for b in payments), len(payments))
            expected = Fraction((1 << h) - (1 << j), (1 << h) - 1)
            if probability != expected:
                raise RuntimeError("bank-payment pushforward")
            mutations["exit_conditioning_dropped"] += probability != 1 - Fraction(1, 1 << (h - j))
        bank_cells += 1
    # On a bank-rise g=1 exit the next-anchor pd barrier adds nothing.
    # The next-next anchor already biases the conditional bank distribution.
    # Fix d=2, first and second gaps 1; test the necessary source-pd
    # inequality against the next two anchor scores, not the full suffix.
    before = Counter()
    after = Counter()
    for m in range(1, 1 << 14, 2):
        if v2(9 * m - 1) != 1:
            continue
        dp = v2(9 * m + 1) - 1
        mp = (9 * m + 1) >> (dp + 1)
        if mp <= m or v2(3**dp * mp - 1) != 1:
            continue
        dpp = v2(3**dp * mp + 1) - 1
        before[dp] += 1
        if 3 * dpp <= 14 + 2 * dp:
            after[dp] += 1
    if dict(before) != {1: 1024, 2: 512} or dict(after) != {1: 992, 2: 504}:
        raise RuntimeError(("two-hop source-pd filter", before, after))
    probability = Fraction(after[1], sum(after.values()))
    if probability != Fraction(124, 187):
        raise RuntimeError("two-hop conditional bank tail")
    mutations["two_hop_source_pd_filter_ignored"] += probability != Fraction(2, 3)
    if not all(mutations.values()) or len(mutations) != 8:
        raise RuntimeError("inactive control")
    return {"affine_cells": cells, "direct_cells": direct, "gap_trees": gaps,
            "source_pd_necessary_barrier_cells": pd_barrier_cells,
            "bank_exit_cells": bank_cells,
            "two_hop_pd_filter": {"before": dict(before), "after": dict(after),
                                  "bank_tail_numerator": 124, "bank_tail_denominator": 187},
            "mutations": dict(mutations)}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
