#!/usr/bin/env python3
"""V13 original attack on L169: fresh implementation, adversarial inputs.

Threats:
 A. Huge random seeds (200-bit), deep depths (j <= 14 at p=3,
    j <= 9 at p=5), long orbits: identity (a), recursion (b),
    washout (c) checked against direct ground truth -- built from
    the STATEMENT alone, sharing no code with the evidence.
 B. Engineered giant letters: seeds constructed with
    v_2(q n + d) = t for t up to 40 (n == (2^t u - d) q^{-1} mod
    2^{t+1} for odd u) -- stresses the 2^{-gap} window inverses the
    evidence never sees beyond natural letter sizes.
 C. Abstract letter words: records defined by the recursion with
    seed R_0 = d on RANDOM letter sequences (no integers) must obey
    the window formula from index j on (clause (c)'s well-defined
    reading).
 D. Excluded atom at deep j on all three drivers.
Exit 0 iff no witness.
"""
import random
import sys

random.seed(13169)
fails = []
DRIVERS = [("3x+1", 3, 1, 3), ("3n-1", 3, -1, 3), ("5x+1", 5, 1, 5)]


def orbit(q, d, n, steps):
    pts, letters = [n], []
    for _ in range(steps):
        y = q * pts[-1] + d
        a = (y & -y).bit_length() - 1
        letters.append(a)
        pts.append(y >> a)
        if pts[-1] <= 0:
            break
    return pts, letters


def window_sum(letters, prefix, k, j, q, d, modulus):
    inv2 = pow(2, -1, modulus)
    total = 0
    for m in range(j):
        gap = prefix[k] - prefix[k - m]
        total += pow(q, m, modulus) * pow(inv2, gap, modulus)
    return d * total % modulus


# --- A ---------------------------------------------------------------
for name, q, d, p in DRIVERS:
    js = range(2, 15) if p == 3 else range(2, 10)
    for trial in range(4):
        n0 = random.getrandbits(200) | 1
        if q * n0 + d <= 0:
            continue
        pts, letters = orbit(q, d, n0, 300)
        prefix = [0]
        for a in letters:
            prefix.append(prefix[-1] + a)
        for j in js:
            modulus = p**j
            inv2 = pow(2, -1, modulus)
            direct = [
                (q * pts[k] + d) % modulus for k in range(len(letters))
            ]
            for k in range(j - 1, len(letters)):
                if window_sum(letters, prefix, k, j, q, d, modulus) != direct[k]:
                    fails.append(("identity", name, j, k))
                    break
            r = direct[0]
            for k in range(len(letters) - 1):
                r = (d + q * pow(inv2, letters[k], modulus) * r) % modulus
                if r != direct[k + 1]:
                    fails.append(("recursion", name, j, k))
                    break
            # washout from a random wrong seed in the coset
            r = (d + p * random.randrange(p ** (j - 1))) % modulus
            for k in range(len(letters) - 1):
                r = (d + q * pow(inv2, letters[k], modulus) * r) % modulus
                if k + 1 >= j and r != direct[k + 1]:
                    fails.append(("washout", name, j, k))
                    break
            # excluded atom
            for k in range(1, len(letters)):
                if direct[k] % p**2 == d % p**2 and j >= 2:
                    fails.append(("atom hit", name, j, k))
                    break

# --- B: engineered giant letters --------------------------------------
for name, q, d, p in DRIVERS:
    for t in (10, 20, 30, 40):
        qinv = pow(q, -1, 2 ** (t + 1))
        u = 1  # odd
        n = (2**t * u - d) * qinv % 2 ** (t + 1)
        if n % 2 == 0:
            n += 2**t  # keep odd... recompute honestly below
        # brute-fix: search near the congruence class for odd n with
        # exact valuation t
        base = (2**t - d) * qinv % 2 ** (t + 2)
        found = None
        for add in range(0, 2 ** (t + 2), 2 ** (t + 1)):
            cand = base + add + 2 ** (t + 2) * random.randrange(4)
            if cand % 2 == 1 and cand > 0:
                y = q * cand + d
                if (y & -y).bit_length() - 1 == t:
                    found = cand
                    break
        if found is None:
            continue
        pts, letters = orbit(q, d, found, 50)
        if letters[0] != t:
            fails.append(("valuation engineering", name, t))
            continue
        prefix = [0]
        for a in letters:
            prefix.append(prefix[-1] + a)
        j = 8 if p == 3 else 6
        modulus = p**j
        direct = [(q * pts[k] + d) % modulus for k in range(len(letters))]
        for k in range(j - 1, len(letters)):
            if window_sum(letters, prefix, k, j, q, d, modulus) != direct[k]:
                fails.append(("giant-letter identity", name, t, k))

# --- C: abstract letter words ------------------------------------------
for name, q, d, p in DRIVERS:
    for trial in range(5):
        letters = [random.randint(1, 6) for _ in range(80)]
        prefix = [0]
        for a in letters:
            prefix.append(prefix[-1] + a)
        j = 7 if p == 3 else 5
        modulus = p**j
        inv2 = pow(2, -1, modulus)
        rec = [d % modulus]
        for a in letters:
            rec.append((d + q * pow(inv2, a, modulus) * rec[-1]) % modulus)
        for k in range(j, len(letters)):
            if window_sum(letters, prefix, k, j, q, d, modulus) != rec[k]:
                fails.append(("abstract word", name, k))
                break

print(f"fails={len(fails)}")
for f in fails[:10]:
    print("WITNESS:", f)
sys.exit(1 if fails else 0)
