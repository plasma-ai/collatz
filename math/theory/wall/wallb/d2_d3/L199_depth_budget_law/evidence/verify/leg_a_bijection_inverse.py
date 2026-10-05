#!/usr/bin/env python3
"""Leg A — bijection lemma by EXPLICIT INVERSE construction.

L199 lemma under attack: Phi_{k,d}: x mod 2^(k+d) |-> (parity word of
the k-window from x, T^k(x) mod 2^d) is a bijection
Z/2^(k+d) -> {0,1}^k x Z/2^d.

Route (structurally disjoint from the author's evidence): the author
enumerates START classes forward through T and counts distinct
(word, endpoint) pairs. This leg goes the OTHER direction: for every
pair (w, t) in {0,1}^k x Z/2^d it CONSTRUCTS the unique preimage class
by pure modular arithmetic — the word constraints are solved bit by
bit (letter i pins x mod 2^(i+1) via the affine form of T^i on the
prefix class, using the inverse of 3^a mod 2^(k+d)), then the endpoint
congruence is solved on the word class's lifts — and then checks (1)
the constraint chain is nested/consistent, (2) all 2^(k+d) constructed
classes are pairwise distinct (with |domain| = |codomain| this is
bijectivity), and (3) an independent forward evaluation on a
representative reproduces (w, t) exactly.

(k, d) pairs: (5, 3), (8, 5), (11, 5) — NONE used by the author — plus
(6, 4) as an overlap point with the author's instance set.

What would make this leg fail: if Phi_{k,d} were non-injective at any
tested (k, d), two pairs would solve to the same start class and the
distinctness count would come up short; if the affine composition
T^k(x) = (3^a x + c_w)/2^k or the bit-lifting were wrong, the forward
cross-check (run on every pair) would mismatch.

Exact integer arithmetic throughout; no floats. Deterministic; bounds
are the (k, d) list below. Rerun: python3 leg_a_bijection_inverse.py
"""

import sys

PAIRS = [(5, 3), (8, 5), (11, 5), (6, 4)]


def t_map(x):
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


def forward_word_end(x, k):
    bits = 0
    for i in range(k):
        if x & 1:
            bits |= 1 << i
        x = t_map(x)
    return bits, x


def solve_pair(w, t, k, d):
    """Construct the unique x mod 2^(k+d) with word w, endpoint == t mod 2^d.

    Returns (x_class, ok) where ok records the internal consistency
    checks (constraint nesting, divisibility).
    """
    ok = True
    # walk the word: after i steps the affine form is
    # T^i(x) = (3^a x + c) / 2^i on the word-prefix class.
    a, c = 0, 0
    x_class = 0  # x mod 2^i, i the current prefix length
    for i in range(k):
        b = (w >> i) & 1
        # letter i is the parity of T^i(x) = (3^a x + c)/2^i; the two
        # lifts x_class, x_class + 2^i differ in that parity since 3^a
        # is odd. Require (3^a x_class + c) divisible by 2^i.
        num = 3 ** a * x_class + c
        if num % (1 << i):
            ok = False
            break
        p0 = (num >> i) & 1
        s = (b - p0) & 1
        x_class = x_class + (s << i)
        # update the affine form for step i+1
        if b:
            a, c = a + 1, 3 * c + (1 << i)
        else:
            c = c
    # x_class now pins x mod 2^k with word w. Solve the endpoint
    # congruence on lifts x = x_class + 2^k * s:
    # (3^a x + c)/2^k == t mod 2^d  <=>  3^a x + c == t 2^k mod 2^(k+d)
    num = 3 ** a * x_class + c
    if num % (1 << k):
        ok = False
        return 0, ok
    end0 = num >> k  # endpoint of the base lift, exact integer... as a
    # class value: (3^a x_class + c)/2^k mod anything is the endpoint
    # class of x_class's lift structure; solve s from
    # end0 + 3^a s == t mod 2^d.
    inv3a = pow(3 ** a, -1, 1 << max(d, 1)) if d > 0 else 0
    s = ((t - end0) * inv3a) % (1 << d) if d > 0 else 0
    x_full = (x_class + (s << k)) % (1 << (k + d))
    return x_full, ok


def main():
    all_ok = True
    for k, d in PAIRS:
        seen = set()
        consistent = True
        forward_ok = True
        for w in range(1 << k):
            for t in range(1 << d):
                x_full, ok = solve_pair(w, t, k, d)
                consistent = consistent and ok
                seen.add(x_full)
                # independent forward cross-check on a representative
                # (add 2^(k+d): same class, dodges tiny-orbit reps)
                rep = x_full + (1 << (k + d))
                fw, fe = forward_word_end(rep, k)
                if fw != w or (fe % (1 << d)) != t:
                    forward_ok = False
        distinct = len(seen) == 1 << (k + d)
        ok = consistent and forward_ok and distinct
        all_ok = all_ok and ok
        print(f'  [{"ok" if ok else "FAIL"}] (k, d) = ({k}, {d}): '
              f'{len(seen)}/{1 << (k + d)} distinct preimage classes, '
              f'constraints nested: {consistent}, '
              f'forward cross-check: {forward_ok}')
    print('LEG A: ' + ('PASS' if all_ok else 'FAIL'))
    return 0 if all_ok else 1


if __name__ == '__main__':
    sys.exit(main())
