"""Independent attack leg for L249 (the general affine collapse).

Verifier-owned; exact integer arithmetic only on verdict paths.
Structural independence from the author's evidence: the author
computes forward Syracuse orbits, builds C_i by the recursion
C_{i+1} = q C_i + c 2^{A_i}, and tallies the census by forward orbit
enumeration; this leg (a) computes C_i by the CLOSED-FORM sum
c * sum_{j<i} q^{i-1-j} 2^{A_j} (the statement's own display, never
the recursion), (b) solves each valuation word BACKWARD to its
unique odd start class n_0 == q^{-k}(2^{A_k} - C_k) mod 2^{A_k+1}
(word-first enumeration, the reverse of the author's orbit-first
tally), and (c) derives every census cell count by exact
AP-interval counting over the CRT class, never by tallying orbits —
a forward-tally bug class cannot be shared.

Sign-bearing contact (seed requirement): c enters the recurrence
through q n + c and the constants through C_i; both are tested at
c = +1 AND the twin c = -1 on both signs of n_0, and --sabotage
sign crosses the two (orbits at c = +1 against constants built with
c = -1) and D1 fails.

Checks:
  D1 collapse identity n_i 2^{A_i} = q^i n_0 + C_i with CLOSED-FORM
     C_i, plus label transport at m in {3,5,7,9,15}, for all six
     (q, c), n_0 both signs, members to ~2^180.
  D2 memoryless corollary q in {3, 9}: n_i == c(-1)^{a_{i-1}} mod 3,
     never 0 (range-exhaustive + big members); and the steelman's
     diagnostic totality: the c = +1-substituted identity fails at
     EVERY step on the twin family.
  D3 q = 5 family leg: n_{i+1} == (c - n_i)(-1)^{a_i} mod 3 and the
     c-recovery c == n_i + (-1)^{a_i} n_{i+1} mod 3, both c.
  D4 word -> class backward solve: every depth-5 valuation word with
     A + 1 <= N solves to one odd class mod 2^{A+1}; a lifted
     representative forward-realizes the word (all six (q, c));
     census cells by AP-interval counting are exactly 2^{N-A-1},
     c-free and q-free — the six census inventories are identical
     without tallying a single orbit.
  D5 twin relabeling: Syr_{3,-1}(x) = -Syr_{3,+1}(-x) termwise with
     equal valuation words (structured + fixed-seed big members,
     both directions), and C_k^{(q,-1)} = -C_k^{(q,+1)} via the
     closed form, q in {3, 5, 9}.
  D6 anchor label anomaly: climb members 2^t(2w+1) - 1 at c = +1
     carry mod-3 labels CONSTANT == 2 == -c and mod-5 labels
     2-periodic via x -> 4x + 3 (t up to 186); the twin anchor's
     labels are the negation; CRT non-eating — each killer layer's
     w-AP meets every class mod m in exact 1/m shares by closed-form
     counting, m in {3, 5, 7}.

Named failing inputs, demonstrable via --sabotage:
  sign    D1 fails with C_i built at -c against orbits run at c
          (the +1/-1 crossing; the seed's sign site).
  word    D4 fails with the class solved one bit short
          (mod 2^{A_k} instead of 2^{A_k+1}: the representative no
          longer pins the final valuation).
  census  D4 fails with the cell count asserted as 2^{N-A}
          (AP-interval counting refutes the doubled cell).
  twin    D5 fails with the relabeling asserted as r -> r (orbit
          values compared unnegated).
  mem     D2 fails with the memoryless label asserted as -c(-1)^a
          on the c-family itself.

Rerun: python l249_affine_leg.py            (full, ~5 s)
       python l249_affine_leg.py --sabotage sign|word|census|twin|mem
"""

import argparse
import random
import sys

CHECKS = []


def check(name, ok):
    CHECKS.append((name, ok))
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    return ok


def nu2(n):
    assert n != 0
    v = 0
    n = abs(n)
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def syr(n, q, c):
    """One Syracuse step on odd n (either sign): (value, valuation)."""
    t = q * n + c
    a = nu2(t)
    return t // (1 << a), a


def syr_orbit(n, k, q, c):
    vals, word = [n], []
    for _ in range(k):
        n, a = syr(n, q, c)
        vals.append(n)
        word.append(a)
    return vals, tuple(word)


def closed_C(word, i, q, c):
    """C_i = c * sum_{j<i} q^{i-1-j} 2^{A_j} — the closed form, never
    the recursion."""
    a_prefix = 0
    total = 0
    for j in range(i):
        total += q ** (i - 1 - j) * (1 << a_prefix)
        a_prefix += word[j]
    return c * total


def a_partial(word, i):
    return sum(word[:i])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sabotage",
                    choices=["sign", "word", "census", "twin", "mem"])
    args = ap.parse_args()
    sab = args.sabotage

    rng = random.Random(20260726)
    moduli = (3, 5, 7, 9, 15)

    # -- D1: collapse identity with closed-form constants.
    seeds = [3, 27, (1 << 12) + 1, (1 << 60) + 7, (1 << 180) + 11,
             -5, -(1 << 60) - 9]
    depth = 10
    ok = True
    for q in (3, 5, 9):
        for c in (1, -1):
            c_for_consts = -c if sab == "sign" else c
            for n0 in seeds:
                vals, word = syr_orbit(n0, depth, q, c)
                for i in range(depth + 1):
                    ci = closed_C(word, i, q, c_for_consts)
                    ai = a_partial(word, i)
                    ok &= vals[i] * (1 << ai) == q ** i * n0 + ci
                    for m in moduli:
                        inv = pow(pow(2, ai, m), -1, m)
                        ok &= vals[i] % m == (
                            pow(q, i, m) * n0 + ci) * inv % m
    check("D1 collapse: n_i 2^A_i = q^i n_0 + C_i with CLOSED-FORM "
          "C_i, label transport at m in {3,5,7,9,15}; all six (q, c), "
          "n_0 both signs, members to ~2^180", ok)

    # -- D2: memoryless corollary + diagnostic totality on the twin.
    ok = True
    bound = 1 << 14
    for q in (3, 9):
        for c in (1, -1):
            for n in range(1, bound, 2):
                n1, a = syr(n, q, c)
                ok &= n1 % 3 == (c * (-1) ** a) % 3 and n1 % 3 != 0
            for n in ((1 << 180) + 11, -(1 << 60) - 9):
                vals, word = syr_orbit(n, 8, q, c)
                for i in range(1, 9):
                    ok &= vals[i] % 3 == (c * (-1) ** word[i - 1]) % 3
    # steelman totality: c = +1 substitution fails at EVERY twin step
    expect = 1 if sab == "mem" else -1
    for n in range(1, bound, 2):
        n1, a = syr(n, 3, -1)
        # own-family identity with the leg's expected sign
        ok &= n1 % 3 == (expect * (-1) ** a) % 3
        # the +1-substituted reader is wrong here, at every step
        ok &= n1 % 3 != ((+1) * (-1) ** a) % 3
    check("D2 memoryless q in {3,9}: label = c(-1)^a, never 0 "
          "(exhaustive to 2^14 + big members both signs); the "
          "+1-substituted identity fails at EVERY step of the twin "
          "(diagnostic totality)", ok)

    # -- D3: q = 5 recursion + c-recovery.
    ok = True
    for c in (1, -1):
        for n in range(1, bound, 2):
            n1, a = syr(n, 5, c)
            ok &= n1 % 3 == ((c - n) * (-1) ** a) % 3
            ok &= (n + (-1) ** a * n1) % 3 == c % 3
        for n in ((1 << 180) + 11, -(1 << 60) - 9):
            vals, word = syr_orbit(n, 8, 5, c)
            for i in range(8):
                ok &= vals[i + 1] % 3 == (
                    (c - vals[i]) * (-1) ** word[i]) % 3
    check("D3 q = 5 family leg: n' == (c - n)(-1)^a mod 3 and "
          "c-recovery from consecutive labels, both c, exhaustive + "
          "big members", ok)

    # -- D4: word-first backward solve + AP-interval census.
    N, M = 14, 5

    def words_of_depth(depth_words, budget):
        """All valuation words (a_i >= 1) with sum <= budget."""
        if depth_words == 0:
            yield ()
            return
        for a0 in range(1, budget - depth_words + 2):
            for rest in words_of_depth(depth_words - 1, budget - a0):
                yield (a0,) + rest

    def count_in_ap(residue, modulus, upper):
        """#{x == residue mod modulus, 1 <= x < upper}, exact."""
        if residue < 1:
            residue += modulus * ((1 - residue + modulus - 1) // modulus)
        if residue >= upper:
            return 0
        return (upper - 1 - residue) // modulus + 1

    ok = True
    total_cells = None
    for q in (3, 5, 9):
        for c in (1, -1):
            inventory = {}
            for word in words_of_depth(M, N - 1):
                ak = sum(word)
                mod = 1 << (ak + (0 if sab == "word" else 1))
                ck = closed_C(word, M, q, c)
                n0 = (pow(q, -M, mod) * ((1 << ak) - ck)) % mod
                ok &= n0 % 2 == 1
                # forward realization on a lifted representative
                rep = n0 + mod * 2
                _, got = syr_orbit(rep, M, q, c)
                ok &= got == word
                # census cell counts by AP-interval counting: the cell
                # (lab, word) is one class mod 3 * 2^(A+1) by CRT
                window = 3 << N
                expected = 1 << (N - ak - (0 if sab == "census" else 1))
                for lab in (0, 1, 2):
                    hits = sum(
                        1 for j in range(3)
                        if (n0 + (j << (ak + 1))) % 3 == lab
                    )
                    # exactly one CRT lift mod 3*2^(A+1) realizes lab
                    ok &= hits == 1
                    crt = next(
                        n0 + (j << (ak + 1)) for j in range(3)
                        if (n0 + (j << (ak + 1))) % 3 == lab
                    )
                    cnt = count_in_ap(crt, 3 << (ak + 1), window)
                    ok &= cnt == expected
                    inventory[(lab, word)] = cnt
            if total_cells is None:
                total_cells = inventory
            ok &= inventory == total_cells  # identical across all six
    check(f"D4 word-first backward solve: every depth-{M} word with "
          f"A + 1 <= {N} is one odd class mod 2^(A+1) (forward-"
          f"realized, all six (q, c)); AP-interval census cells "
          f"exactly 2^(N-A-1), inventory identical across the six "
          f"(q, c) with no orbit tally "
          f"({len(total_cells)} cells)", ok)

    # -- D5: twin relabeling + window constant negation.
    ok = True
    twins = [rng.getrandbits(80) | 1 for _ in range(6)]
    twins += [3, 27, (1 << 180) + 11]
    flip = 1 if sab == "twin" else -1
    for x in twins:
        tvals, tword = syr_orbit(x, 8, 3, -1)
        pvals, pword = syr_orbit(-x, 8, 3, 1)
        ok &= [flip * v for v in pvals] == tvals and pword == tword
    for q in (3, 5, 9):
        for n0 in ((1 << 60) + 7, 27, (1 << 12) + 1):
            _, word = syr_orbit(n0, 10, q, 1)
            for i in range(11):
                ok &= closed_C(word, i, q, -1) == -closed_C(word, i, q, 1)
    check("D5 twin relabeling: Syr_{3,-1}(x) = -Syr_{3,+1}(-x) "
          "termwise with equal words (structured + fixed-seed 80-bit "
          "members); C_k^{(q,-1)} = -C_k^{(q,+1)} via the closed "
          "form, q in {3,5,9}", ok)

    # -- D6: anchor label anomaly + CRT non-eating by closed form.
    ok = True
    K = 8
    for t in (12, 60, 186):
        for w in (0, 1, (1 << 40) + 3):
            x0 = (1 << t) * (2 * w + 1) - 1
            vals, word = syr_orbit(x0, K, 3, 1)
            ok &= all(v % 3 == 2 for v in vals[1:])
            ok &= all(vals[i + 1] % 5 == (4 * vals[i] + 3) % 5
                      for i in range(K))
            ok &= all(vals[i + 2] % 5 == vals[i] % 5
                      for i in range(K - 1))
            y0 = (1 << t) * (2 * w + 1) + 1
            tvals, _ = syr_orbit(y0, K, 3, -1)
            ok &= all(v % 3 == 1 for v in tvals[1:])
    # CRT non-eating: layer AP step is a 2-power, coprime to odd m,
    # so w -> member(w) mod m is a bijection on any m consecutive w
    for m in (3, 5, 7):
        for t in (14, 186):
            for member in (
                lambda w: (1 << t) * (2 * w + 1) - 1,
                lambda w: (1 << t) * (2 * w + 1),
                lambda w: (1 << (t + K)) * (2 * w + 1) - (1 << K),
            ):
                step = member(1) - member(0)  # the AP step, a 2-power
                ok &= step == 1 << nu2(step) and step % m != 0
                seen = {member(w) % m for w in range(m)}
                ok &= seen == set(range(m))
    check("D6 anchor anomaly: climb labels CONSTANT == -c mod 3 past "
          "step 0, mod-5 2-periodic via x -> 4x + 3 (t to 186); twin "
          "negated; CRT non-eating: every layer AP (2-power step) "
          "bijects classes mod m over m consecutive w, m in {3,5,7}",
          ok)

    bad = [name for name, ok_ in CHECKS if not ok_]
    if bad:
        print(f"FAILED: {len(bad)} of {len(CHECKS)} checks")
        return 1
    print(f"ALL CHECKS PASS ({len(CHECKS)} checks)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
