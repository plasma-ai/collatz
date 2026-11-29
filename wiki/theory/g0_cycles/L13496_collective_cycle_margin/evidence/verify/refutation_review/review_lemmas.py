#!/usr/bin/env python3
"""Direct tests of the lemmas of L13496 against the map T itself.

T(x) = x/2 (x even), (3x+1)/2 (x odd). Each leg compares a proof step with
the actual iterates, and each leg reports a count that would be nonzero if
the step were false, plus a sharpness count showing it can fail.

1. Section 1.6: for every odd x <= 2*10^5 the run of odd iterates from x
   has length exactly v2(x+1), and 2^t <= x+1.
2. Lemma 2.1 with large random representatives: for j <= 14, the parity
   word of r + 2^j M (three random M < 2^80) is the same for each residue r,
   and the 2^j words are distinct.
3. Lemma 2.2: 0 <= c <= 2^(j-o)(3^o - 2^o) for 3000 random x < 2^200 and
   j <= 120; and sharpness: for j <= 12 the cap is attained by some class
   for every o.
4. (2a) and (2b) for every x < 2^(j+1), resp. x <= V_j, j <= 16.
5. Lemma 7.2: for j <= 16 and d = 1..min(4, j), every x <= V_j with
   T^j(x) > V_(j-d) has o_j(x) >= o_*(j, d), with o_* computed here from
   the (2b) form by Fractions (least o with 3^o (3 + 2^-o) >= V_(j-d));
   and the count of such x with o_j(x) = o_*(j, d) exactly (a positive
   count shows the threshold could not be raised by one).
"""

import random
import sys
from fractions import Fraction

FAILURES = []


def check(label, ok, detail=""):
    print(f"  [{'ok' if ok else 'FAIL'}] {label}{' -- ' + detail if detail else ''}")
    if not ok:
        FAILURES.append(label)


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def iterate(x, j):
    odd = 0
    word = []
    for _ in range(j):
        bit = x % 2
        word.append(bit)
        odd += bit
        x = T(x)
    return x, odd, tuple(word)


def v2(n):
    t = 0
    while n % 2 == 0:
        n //= 2
        t += 1
    return t


def main():
    rng = random.Random(20261129)

    print("1. runs of odd points")
    bad = 0
    for x in range(1, 200001, 2):
        t = v2(x + 1)
        y, run = x, 0
        while y % 2 == 1:
            run += 1
            y = T(y)
        bad += not (run == t and 2**t <= x + 1)
    check("run length = v2(x+1) and 2^t <= x+1 for odd x <= 2*10^5", bad == 0, f"{bad} failures")

    print("2. Lemma 2.1 with random large representatives")
    bad = 0
    for j in range(0, 15):
        modulus = 2**j
        words = set()
        for r in range(modulus):
            reps = [r + modulus * rng.randrange(1, 2**80) for _ in range(3)]
            found = {iterate(x, j)[2] for x in reps}
            bad += len(found) != 1
            words |= found
        bad += len(words) != modulus
    check("parity word depends only on x mod 2^j and is injective, j <= 14", bad == 0, f"{bad} failures")

    print("3. Lemma 2.2 cap and its sharpness")
    bad = 0
    for _ in range(3000):
        x = rng.randrange(1, 2**200)
        j = rng.randrange(0, 121)
        y, o, _ = iterate(x, j)
        c = 2**j * y - 3**o * x
        bad += not (0 <= c <= 2 ** (j - o) * (3**o - 2**o))
    check("0 <= c <= 2^(j-o)(3^o - 2^o) on 3000 random (x, j)", bad == 0, f"{bad} failures")
    missing = 0
    for j in range(0, 13):
        best = {}
        for x in range(2**j, 2 ** (j + 1)):
            y, o, _ = iterate(x, j)
            c = 2**j * y - 3**o * x
            best[o] = max(best.get(o, -1), c)
        for o in range(j + 1):
            missing += best.get(o) != 2 ** (j - o) * (3**o - 2**o)
    check("the cap is attained for every (j, o), j <= 12", missing == 0, f"{missing} not attained")

    print("4. (2a) and (2b) on all starts")
    bad_a = bad_b = starts = 0
    for j in range(0, 17):
        for x in range(1, 3 * 2**j + 1):
            starts += 1
            y, o, _ = iterate(x, j)
            if x < 2 ** (j + 1):
                bad_a += not (y < 3 ** (o + 1))
            bad_b += not (2**o * y < 3**o * (3 * 2**o + 1))
    print(f"  (j, x) pairs examined: {starts}")
    check("(2a) T^j(x) < 3^(o+1) for x < 2^(j+1), j <= 16", bad_a == 0, f"{bad_a} failures")
    check("(2b) T^j(x) < 3^o (3 + 2^-o) for x <= V_j, j <= 16", bad_b == 0, f"{bad_b} failures")

    print("5. Lemma 7.2 threshold against the map")
    bad = tight = exceed = 0
    for j in range(1, 17):
        data = [iterate(x, j)[:2] for x in range(1, 3 * 2**j + 1)]
        for d in range(1, min(4, j) + 1):
            target = 3 * 2 ** (j - d)
            o_star = 0
            while Fraction(3**o_star) * (3 + Fraction(1, 2**o_star)) < target:
                o_star += 1
            for y, o in data:
                if y > target:
                    exceed += 1
                    bad += o < o_star
                    tight += o == o_star
    check("T^j(x) > V_(j-d) implies o_j(x) >= o_*(j, d), j <= 16, d <= 4", bad == 0, f"{bad} failures")
    print(f"  (j, d, x) with T^j(x) > V_(j-d): {exceed}; of these with o_j(x) = o_*(j, d) exactly: {tight}")
    check("the threshold is attained (it could not be raised by one)", tight > 0)

    print(f"{'ALL PASS' if not FAILURES else 'FAILURES: ' + str(FAILURES)}")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
