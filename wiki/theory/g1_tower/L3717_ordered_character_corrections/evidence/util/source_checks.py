"""Exact ordinary reset, complete return, and word-scope witnesses."""

from collections import defaultdict
from fractions import Fraction as Q
from polynomials import orbit, require


def ratio_test():
    xs = orbit((1 << 200) - 1)
    ys = [x + 1 for x in xs]
    out = []
    for p in range(1, 13):
        groups = defaultdict(list)
        for t in range(len(xs) - p):
            word = xs[t : t + p]
            if all((x % 2 for x in word)):
                continue
            o, C = (0, 0)
            for j, x in enumerate(word):
                if x % 2:
                    o += 1
                    C *= 3
                else:
                    C += 1 << j
            if (1 << p) * ys[t + p] != 3**o * ys[t] + C or C <= 0:
                raise ArithmeticError("word affine relation failed")
            groups[Q(ys[t + p], ys[t])].append((t, o, C))
        raw, cross_chain, diff_o, max_height = (0, 0, 0, 1)
        witnesses = []
        for ratio, entries in groups.items():
            raw += len(entries) * (len(entries) - 1) // 2
            chains = []
            for entry in entries:
                if (
                    chains
                    and entry[0] == chains[-1][-1][0] + 1
                    and xs[entry[0] - 1] % 2
                    and xs[entry[0] - 1 + p] % 2
                ):
                    chains[-1].append(entry)
                else:
                    chains.append([entry])
            cross_chain += sum(
                (
                    len(chains[i]) * len(chains[j])
                    for i in range(len(chains))
                    for j in range(i)
                )
            )
            for i in range(len(entries)):
                t, o, C = entries[i]
                for u, oo, CC in entries[:i]:
                    if o != oo:
                        diff_o += 1
                    else:
                        if Q(ys[t], ys[u]) != Q(C, CC):
                            raise ArithmeticError("bounded-height relation failed")
                        height = max(Q(C, CC).numerator, Q(C, CC).denominator)
                        max_height = max(max_height, height)
                        if height > 6**p:
                            raise ArithmeticError("stated height bound failed")
            if len(chains) > 1 and len(witnesses) < 2:
                witnesses.append({"ratio": str(ratio), "chains": chains})
        out.append(
            {
                "p": p,
                "unordered_mixed_pairs": raw,
                "pairs_after_odd_endpoint_chains": cross_chain,
                "different_odd_counts": diff_o,
                "max_coefficient_height": max_height,
                "witnesses": witnesses,
            }
        )
    return {"N": len(xs), "by_lag": out}


def word_tests():
    word = []
    for m in range(1, 100):
        word.extend([1] * m + [0])
    out = []
    for N in [2, 5, 9, 20, 64, 128, 256, 512, 1024, 2048, 4096]:
        modulus = 1 << N
        count, numerator = (0, 0)
        for t, epsilon in enumerate(word[:N]):
            if epsilon:
                count += 1
                numerator -= (1 << t) * pow(3, -count, modulus)
                numerator %= modulus
        r = numerator % modulus
        x = r
        for epsilon in word[:N]:
            if x % 2 != epsilon:
                raise ArithmeticError("source residue has wrong parity")
            x = (3 * x + 1) // 2 if epsilon else x // 2
        out.append(
            {
                "N": N,
                "seed_bitlength": r.bit_length(),
                "seed": str(r) if N <= 128 else None,
                "low_64_bits": r % (1 << 64),
            }
        )
    ds = [7]
    for _ in range(2):
        ds.append(ds[-1] ** 3)
    elapsed, deep = (0, 0)
    sparse = []
    for i in range(2):
        d, nextd = (ds[i], ds[i + 1])
        G = (3 * nextd - d) // 2
        if G % 3 != 1:
            raise ArithmeticError("110 gap not integral")
        elapsed += d + G
        deep += d
        sparse.append(
            {
                "depth": d,
                "next_depth": nextd,
                "next_anchor": elapsed,
                "max_depth_gt_2_fraction": str(Q(deep, elapsed)),
                "clearance_at_exit": d,
            }
        )
    checks = []
    for i in range(9):
        for p in range(1, 4):
            k = 0
            while word[i + k] == word[i + k + p]:
                k += 1
            ell = p + k
            if ell > i + 3 * p:
                raise ArithmeticError("WB(0) small exception failed")
            checks.append([i, p, ell])
    return {
        "staircase_residues": out,
        "density_countercuts": sparse,
        "staircase_small_windows": checks,
    }
