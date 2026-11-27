#!/usr/bin/env python3
"""Leg 2 -- Lemma T by a closed-form inverse, and prefix pinning of (c).

What this leg checks
--------------------
A. Lemma T (Terras bijection) for N = 1..16, by constructing the
   inverse instead of counting images. For each parity vector p in
   {0,1}^N the composed T-branch is T^N(x) = (A x + B) / 2^N with
   A = 3^{#ones}, B = sum_k p_k 3^{#ones after k} 2^k. Any x realizing
   p must satisfy A x + B == 0 (mod 2^N), whose unique solution is
   x_p = -B A^{-1} mod 2^N. The leg checks that the parity vector of
   x_p (and of x_p + 2^N, a second lift) is exactly p, for every p.
   That gives surjectivity, hence bijectivity of Z/2^N -> {0,1}^N.
B. Prefix pinning, the "Consequently" sentence of (c), on integers:
   for every block j = 2..16 and every odd x in B_j, take the forward
   in-block Syracuse word of x; for every prefix w of that word, all x
   sharing (j, w) agree mod 2^{E(w)+1} (sharper than the claimed
   2^{E(w)}, since the next odd point adds a parity bit 1). The leg
   also reports, as a calibration, that agreement mod 2^{E(w)+2}
   fails for some class (so the pin is not trivially stronger).

Which input would make it fail
------------------------------
A parity vector whose constructed residue does not realize it (Lemma T
false at that N), or two integers in the same block with the same
in-block word prefix that differ mod 2^{E+1}.

Rerun
-----
    python3 leg2_lemma_t_and_pinning.py

Standard library only; exact integers; deterministic. Exit 0 iff every
check passes. Runtime under 1 s.
"""

import sys

FAILURES = []


def check(name, ok):
    """Record and print one named check."""
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        FAILURES.append(name)


def parity_vector(x, n_len):
    bits = []
    for _ in range(n_len):
        bits.append(x & 1)
        x = (3 * x + 1) >> 1 if x & 1 else x >> 1
    return bits


# --- A. Lemma T by closed-form inverse ------------------------------
ok_t = True
for n_len in range(1, 17):
    modulus = 1 << n_len
    seen = set()
    for code in range(modulus):
        p = [(code >> k) & 1 for k in range(n_len)]
        a_coef, b_coef = 1, 0
        for k, bit in enumerate(p):
            if bit:
                a_coef, b_coef = 3 * a_coef, 3 * b_coef + (1 << k)
        x_p = (-b_coef * pow(a_coef, -1, modulus)) % modulus
        ok_t &= parity_vector(x_p, n_len) == p
        ok_t &= parity_vector(x_p + modulus, n_len) == p
        seen.add(x_p)
    ok_t &= len(seen) == modulus
check("Lemma T: closed-form inverse realizes every parity vector, N = 1..16",
      ok_t)


# --- B. prefix pinning on integers -----------------------------------
def inblock_word(x, j):
    """Forward in-block Syracuse word of odd x in B_j."""
    word = []
    while True:
        y = 3 * x + 1
        v = (y & -y).bit_length() - 1
        nxt = y >> v
        if nxt.bit_length() - 1 != j:
            return word
        word.append(v)
        x = nxt


ok_pin = True
classes = 0
nontrivial = 0
sharper_fails = False
for j in range(2, 17):
    pins = {}
    for x in range(2**j + 1, 2 ** (j + 1), 2):
        word = inblock_word(x, j)
        for m in range(1, len(word) + 1):
            prefix = tuple(word[:m])
            pins.setdefault(prefix, []).append(x)
    for prefix, entries in pins.items():
        e_sum = sum(prefix)
        classes += 1
        residues = {x % (1 << (e_sum + 1)) for x in entries}
        ok_pin &= len(residues) == 1
        if len(entries) > 1:
            nontrivial += 1
            if len({x % (1 << (e_sum + 2)) for x in entries}) > 1:
                sharper_fails = True
print(f"     prefix classes examined: {classes}; with >= 2 entries: {nontrivial}")
check("(c) same-block same-prefix entries agree mod 2^{E+1}, j = 2..16",
      ok_pin and nontrivial > 0)
check("calibration: agreement mod 2^{E+2} fails for some class", sharper_fails)

if FAILURES:
    print(f"FAILURES: {', '.join(FAILURES)}")
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)
