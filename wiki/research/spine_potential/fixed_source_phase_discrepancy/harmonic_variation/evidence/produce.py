"""First tests of positional strengthening and adjacent exchanges.

Integer endpoints; floating harmonic evaluation with a paid analytic tail.
This is diagnostic, not a rational certificate or an all-depth claim.
"""

import argparse
import json
from pathlib import Path
from math import comb
import numpy as np


def run(max_depth):
    r = np.array([2], dtype=np.int64)
    q = np.array([3], dtype=np.int64)
    o = np.array([0], dtype=np.int16)
    words = np.array([0], dtype=np.int64)
    result = []
    for n in range(max_depth + 1):
        if n >= 1:
            t = r / q
            u = np.zeros(len(r))
            for j in range(1, 33):
                u += t / (j * (j + t))
            hi = q / r - np.log(q) - u
            lo = hi - t / 32
            # k other marks, i unmarked then forced; compare its two bits.
            positive = []
            allpos = []
            wp_lower = wp_upper = 0.0
            tails = [
                sum(comb(n, j) * 6 ** (n - j) for j in range(k + 1, n + 1)) / 7**n
                for k in range(n)
            ]
            for i in range(n):
                bit = ((words >> i) & 1).astype(np.int16)
                ones = bit == 1
                l1 = np.bincount(o[ones] - 1, weights=lo[ones], minlength=n)
                u0 = np.bincount(o[~ones], weights=hi[~ones], minlength=n)
                u1 = np.bincount(o[ones] - 1, weights=hi[ones], minlength=n)
                l0 = np.bincount(o[~ones], weights=lo[~ones], minlength=n)
                for k in range(n):
                    dl = sum(comb(j, k) * (l1[j] - u0[j]) for j in range(k, n))
                    du = sum(comb(j, k) * (u1[j] - l0[j]) for j in range(k, n))
                    den = comb(n - 1, k) * 2 ** (n - 1 - k)
                    wp_lower += tails[k] * max(0.0, dl / den) / (2 * n)
                    wp_upper += tails[k] * max(0.0, du / den) / (2 * n)
                    if dl > 0:
                        positive.append(dict(i=i, k=k, lower=dl / den, upper=du / den))
                    if k in (0, n // 2):
                        allpos.append(dict(i=i, k=k, lower=dl / den, upper=du / den))
            result.append(
                dict(
                    n=n,
                    positive=positive,
                    selected=allpos,
                    weighted_positional_lower=wp_lower,
                    weighted_positional_upper=wp_upper,
                )
            )
        if n == max_depth:
            break
        er = (r + q * (r % 2)) // 2
        oq = 3 * q
        v = 3 * r + 1
        or_ = (v + oq * (v % 2)) // 2
        r = np.concatenate((er, or_))
        q = np.concatenate((q, oq))
        o = np.concatenate((o, o + 1))
        words = np.concatenate((words, words + (1 << n)))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-depth", type=int, default=22)
    args = parser.parse_args()
    if not 1 <= args.max_depth <= 22:
        parser.error("max-depth must lie in 1..22; larger domains are not audited here")
    rows = run(args.max_depth)
    output = Path(__file__).resolve().parent / "output"
    output.mkdir(parents=True, exist_ok=True)
    (output / "positional_diagnostic.json").write_text(
        json.dumps(rows, indent=2) + "\n"
    )
    print("FLOATING DIAGNOSTIC ONLY: analytic tails paid; rounding is not certified")
    for row in rows:
        print(
            row["n"], row["weighted_positional_lower"], row["weighted_positional_upper"]
        )


if __name__ == "__main__":
    main()
