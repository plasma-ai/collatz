#!/usr/bin/env python3
"""Grader's census for the L13483 review: findings F1, F2 and F3.

Route. Gap words are enumerated as necklace representatives: every bitmask
of length m is kept when it is the least of its rotations and no proper
rotation equals it. For each run length k and each kept word, the circuit
recurrence is composed in a-space over the rationals,

    a -> (3^k a + 2^(l + zeta) - 1) / 2^(lam + zeta),

and the fixed point of the composition over the whole word is the rational
cycle alpha_0; alpha_1, ..., alpha_(m-1) follow by stepping. q is their common
denominator and a_i = q alpha_i. The integer cycle of x -> (3x + q)/2 (x odd),
x/2 (x even) through x_0 = 2^k a_0 - q is then followed step by step and its
parities are compared with the word, and closure is checked. This route uses
neither the author's integer closed form with a gcd nor the reviewer's
step-level composition of T in x-space or its Lyndon generator.

Each word stands for its m rotations; every statistic below is counted per
word (per rotation), as the author's run counts, at the levels the author's
run checks: 1 <= j <= min(m, 6), and for the count also 2^j < m.

Printed:
  F1  count pairs (2^j < m) and how many have a_min + 1 <= 2^(j lam), the only
      case in which the author's count leg names any position; and the least
      margin floor(log2(a_min + 1)) - j lam over all count pairs.
  F2  occupancy pairs with two or more a_i below 2^(j lam), and how many of
      them have two such indices followed by the same j letters, the only
      case in which the author's Lemma 2 leg could fail; and how many have
      any two circuit starts followed by the same j letters.
  F3  for each k: whether some group of circuit starts with the same next j
      letters separates modulo 2^(M + 2) (the author's control), whether all
      groups agree modulo 2^(M + l) (the wider address), and whether some
      group separates modulo 2^(M + l + 1).

Run, with the frozen checkout's interpreter:
    nice -n 19 uv run --no-sync --directory <frozen checkout> python \
        <grader's scratch folder>/grader_census.py
"""

import sys
from fractions import Fraction


def lam_of(k):
    """Return floor(k log2 3) as the bit length of 3^k minus one."""
    return (3**k).bit_length() - 1


def necklace_words(m):
    """Yield the primitive binary words of length m that are least rotations."""
    for code in range(1 << m):
        word = tuple((code >> (m - 1 - i)) & 1 for i in range(m))
        rotations = [word[d:] + word[:d] for d in range(1, m)]
        if all(word < r for r in rotations):
            yield word


def cycle_of(k, word):
    """Return (q, a) for the reduced integer cycle of the gap word, or None."""
    lam = lam_of(k)
    ell = lam - k
    m = len(word)
    total = sum(lam + z for z in word)
    if (1 << total) <= 3 ** (k * m):
        return None
    # compose a -> (3^k a + 2^(l+z) - 1) / 2^(lam+z) as a -> P a + Q
    p_coef, q_coef = Fraction(1), Fraction(0)
    for z in word:
        scale = Fraction(1, 1 << (lam + z))
        p_coef, q_coef = (3**k * p_coef * scale,
                          (3**k * q_coef + (1 << (ell + z)) - 1) * scale)
    alpha = [q_coef / (1 - p_coef)]
    for z in word[:-1]:
        alpha.append((3**k * alpha[-1] + (1 << (ell + z)) - 1)
                     / (1 << (lam + z)))
    q = alpha[0].denominator
    assert all(x.denominator == q for x in alpha)
    a = [int(x * q) for x in alpha]
    assert all(v > 0 and v % 2 == 1 for v in a)
    # follow the integer map step by step through one period
    x = (a[0] << k) - q
    for i, z in enumerate(word):
        assert x == (a[i] << k) - q
        for _ in range(k):
            assert x % 2 == 1
            x = (3 * x + q) // 2
        for _ in range(ell + z):
            assert x % 2 == 0
            x //= 2
    assert x == (a[0] << k) - q
    assert len(set(a)) == m
    return q, a


def run(ks, ms):
    """Run the census and return its statistics."""
    st = {"cycles": 0, "words": 0, "q1": 0, "cnt_pairs": 0, "cnt_entered": 0,
          "margin": None, "occ_two": 0, "occ_shared": 0, "occ_two_all_m": 0,
          "occ_any_repeat": 0,
          "fail_m1": 0, "fail_ml": 0, "sep_m2": {}, "sep_ml1": {}}
    for k in ks:
        lam = lam_of(k)
        ell = lam - k
        st["sep_m2"].setdefault(k, 0)
        st["sep_ml1"].setdefault(k, 0)
        for m in ms:
            for word in necklace_words(m):
                got = cycle_of(k, word)
                if got is None:
                    continue
                q, a = got
                st["cycles"] += 1
                st["words"] += m
                st["q1"] += q == 1
                a_min = min(a)
                sep2 = sepl1 = False
                for j in range(1, min(m, 6) + 1):
                    top = 1 << (j * lam)
                    groups = {}
                    for i in range(m):
                        factor = tuple(word[(i + t) % m] for t in range(j))
                        groups.setdefault(factor, []).append(a[i])
                    for factor, members in groups.items():
                        expo = j * lam + sum(factor)
                        if len({v % (1 << (expo + 1)) for v in members}) > 1:
                            st["fail_m1"] += m
                        if len({v % (1 << (expo + ell)) for v in members}) > 1:
                            st["fail_ml"] += m
                        sep2 |= len({v % (1 << (expo + 2))
                                     for v in members}) > 1
                        sepl1 |= len({v % (1 << (expo + ell + 1))
                                      for v in members}) > 1
                    below = [i for i in range(m) if a[i] < top]
                    if len(below) >= 2:
                        st["occ_two"] += m
                        st["occ_two_all_m"] += m * (len(below) == m)
                        st["occ_any_repeat"] += m * (len(groups) < m)
                        seen = set()
                        shared = False
                        for i in below:
                            factor = tuple(word[(i + t) % m] for t in range(j))
                            shared |= factor in seen
                            seen.add(factor)
                        st["occ_shared"] += m * shared
                    if (1 << j) < m:
                        st["cnt_pairs"] += m
                        st["cnt_entered"] += m * (a_min + 1 <= top)
                        margin = (a_min + 1).bit_length() - 1 - j * lam
                        if st["margin"] is None or margin < st["margin"][0]:
                            st["margin"] = (margin, k, m, j, q, a_min)
                st["sep_m2"][k] += m * sep2
                st["sep_ml1"][k] += m * sepl1
    return st


def show(label, st):
    """Print one census."""
    print(f"[{label}]")
    print(f"  cycles {st['cycles']}, words {st['words']}, q = 1: {st['q1']}")
    print(f"  F1: count pairs {st['cnt_pairs']}, with a_min + 1 <= 2^(j lam) "
          f"{st['cnt_entered']}; least floor(log2(a_min+1)) - j lam "
          f"(margin, k, m, j, q, a_min): {st['margin']}")
    print(f"  F2: pairs with two or more a_i below 2^(j lam) {st['occ_two']}, "
          f"of these with all m below {st['occ_two_all_m']}, with two below "
          f"sharing their next j letters {st['occ_shared']}, with any two "
          f"circuit starts sharing their next j letters "
          f"{st['occ_any_repeat']}")
    print(f"  F3: Lemma 1 mod 2^(M+1) failures {st['fail_m1']}, wider address "
          f"mod 2^(M+l) failures {st['fail_ml']}")
    print(f"      words separating mod 2^(M+2), by k: {st['sep_m2']}")
    print(f"      words separating mod 2^(M+l+1), by k: {st['sep_ml1']}")


def main():
    """Run the author's range and a longer-run range."""
    st = run(range(2, 10), range(3, 14))
    show("author's range: k = 2..9, m = 3..13", st)
    ok = (st["words"] == 71293 and st["cycles"] == 6031 and st["q1"] == 0
          and st["cnt_pairs"] == 211808 and st["cnt_entered"] == 0
          and st["occ_two"] == 372 and st["occ_shared"] == 0
          and st["occ_any_repeat"] == 0
          and st["fail_m1"] == 0 and st["fail_ml"] == 0
          and sum(st["sep_m2"].values()) == 16640
          and all(st["sep_m2"][k] == 0 for k in range(4, 10)))
    st2 = run(range(10, 17), range(3, 13))
    show("longer runs: k = 10..16, m = 3..12", st2)
    ok &= (st2["cnt_entered"] == 0 and st2["occ_shared"] == 0
           and st2["fail_m1"] == 0 and st2["fail_ml"] == 0
           and sum(st2["sep_m2"].values()) == 0)
    print("ALL AS STATED IN THE REPORT" if ok else "MISMATCH WITH THE REPORT")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
