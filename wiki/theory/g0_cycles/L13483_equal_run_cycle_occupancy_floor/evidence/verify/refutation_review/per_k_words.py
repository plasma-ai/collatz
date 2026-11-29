#!/usr/bin/env python3
"""Count census words per run length k in the author's full range.

A primitive gap word of length m has a positive cycle exactly when
2^(sum of (lam + zeta)) > 3^(k m). Words are counted with all rotations,
as the author's run counts them.
"""

import sys


def main():
    """Print words per k for k = 2..9, m = 3..13."""
    total = 0
    for k in range(2, 10):
        lam = (3**k).bit_length() - 1
        count = 0
        for m in range(3, 14):
            for code in range(1, (1 << m) - 1):
                word = [(code >> i) & 1 for i in range(m)]
                if any(m % d == 0 and word == word[d:] + word[:d]
                       for d in range(1, m)):
                    continue
                if (1 << (lam * m + sum(word))) > 3 ** (k * m):
                    count += 1
        total += count
        print(f"k = {k}: lam = {lam}, l = {lam - k}, words {count}")
    print(f"total {total}")
    return 0 if total == 71293 else 1


if __name__ == "__main__":
    sys.exit(main())
