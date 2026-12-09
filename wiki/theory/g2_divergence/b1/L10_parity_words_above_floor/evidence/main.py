#!/usr/bin/env python3
"""Evidence for L10 (parity words above the floor).

What this checks
----------------
1. Admissibility (a): the C-parity word of every n in the range
   contains no factor 11.
2. Substitution bridge (a): the C-word of n equals the image of the
   T-word of n under 1 -> 10, 0 -> 0, letter for letter on long
   prefixes; and on full finite symbol spaces the greedy decoding
   inverts the substitution (every no-11 word decodes to a unique
   T-word whose image restores it -- the bijection at every checked
   length).
3. Finite-prefix realization (a'), for EVERY no-11 word w of length
   l <= L: the Terras bijection (tools class_word: residue mod 2^t <->
   first t T-parities) is verified exhaustively on all residues for
   every width t <= L; w's class r mod 2^t, with t = l - a (+1 if w
   ends in 1), is located through it; four members r + i * 2^t
   (i = 1..4) are verified by direct C-orbit computation to have
   C-prefix w, and one member, r + 1 + 2^t, of the neighboring class
   is verified not to. That no other class realizes w follows from
   the bijection; it is not a scan of the integers.
4. Drift identity (b), exact in Q: on whole C-orbits (cut at 1),
   n_k = n_0 3^{a(k)} 2^{-e(k)} prod (1 + 1/(3 n_j)) at every k.
5. Caps (b) in product form, exact in Q: Cap 1 and Cap 2 on real
   orbit data with integer W; the REAL-W FALSIFIER: the single value
   17 above W = 33/2 violates Cap 2's display (1/51 > 2/105 exactly)
   while the integer pin W = 16 restores it with equality of the
   packing -- the integrality is load-bearing, machine-witnessed.
6. Window and margin arithmetic (c) by integer certificates:
   log2/log6 > 1/3 iff 2^3 > 6; the 5n+1 edge log2/log10 < 1/3 iff
   2^3 < 10; e < 3 by exact Fraction series with tail bound, which
   certifies log 6 > 1 and hence the 2^{-70} pinning width at
   W = 2^68 (6W log6 > 4W = 2^70).
7. Cycle pinning (d) and its cousin reversal, exact: the trivial
   C-cycle (1, 4, 2) satisfies the identity 2^2 = 3 (1 + 1/3); both
   3n-1 cycles ({1, 2} and the cycle through 5) satisfy the REVERSED
   identity 2^e = 3^a prod (1 - 1/(3v)) < 3^a with densities ABOVE
   the edge (6^a > 2^p), and the cycle through 17 likewise -- the
   pinning direction is +1-specific.

Exact integer/Fraction arithmetic in every load-bearing comparison;
no floats. Deterministic. Exit 0 iff all checks pass.
Runtime: ~0.2 s (--quick, N = 2000, L = 8), ~1 s (default,
N = 20000, L = 12).
"""

import sys
from fractions import Fraction
from functools import partial
from math import factorial

from tools import (
    Checker,
    c_step,
    class_word,
    collatz_c,
    evidence_parser,
    orbit_until,
    parity_word,
)


def c_orbit_to_one(n, max_steps=10 ** 6):
    return orbit_until(n, lambda v: v == 1, step=collatz_c,
                       max_steps=max_steps)


def c_word_of(n, length):
    """First `length` C-parities of n."""
    word = []
    v = n
    for _ in range(length):
        word.append(v % 2)
        v = collatz_c(v)
    return tuple(word)


def substitute(t_word):
    """Image of a T-word under 1 -> 10, 0 -> 0."""
    out = []
    for letter in t_word:
        out.append(letter)
        if letter == 1:
            out.append(0)
    return tuple(out)


def greedy_decode(w):
    """Invert the substitution on a finite no-11 word; returns
    (t_word, t) with t as in (a'): a trailing 1 opens one T-step."""
    out = []
    i = 0
    while i < len(w):
        if w[i] == 1:
            out.append(1)
            i += 2          # consumes "10", or a trailing lone "1"
        else:
            out.append(0)
            i += 1
    return tuple(out), len(out)


def no11_words(length):
    """All binary words of the given length with no factor 11."""
    words = [()]
    for _ in range(length):
        words = [w + (x,) for w in words
                 for x in (0, 1) if not (w and w[-1] == 1 and x == 1)]
    return words


def spans_t(word):
    """t of (a'): l - a, plus 1 if the word ends in 1."""
    l, a = len(word), sum(word)
    return l - a + (1 if word and word[-1] == 1 else 0)


def main():
    arguments = evidence_parser(
        'Verify L10 (parity words above the floor): no-11 '
        'admissibility, the substitution bridge, exhaustive '
        'finite-prefix realization, the exact drift identity and '
        'caps with the real-W falsifier, window/margin integer '
        'certificates, and cycle pinning with its cousin reversal.'
    ).parse_args()
    checker = Checker()
    bound = 2000 if arguments.quick else 20000
    max_len = 8 if arguments.quick else 12

    # -- leg 1: no-11 admissibility on whole orbits
    no11_ok = True
    for n in range(1, bound + 1):
        values = c_orbit_to_one(n)
        if values is None:
            no11_ok = False
            break
        word = tuple(v % 2 for v in values)
        if any(word[i] == 1 and word[i + 1] == 1
               for i in range(len(word) - 1)):
            no11_ok = False
            break
    checker.check(
        f'(a) no factor 11 in the C-word of any n <= {bound} '
        f'(whole orbits, cut at 1)', no11_ok)

    # -- leg 2: substitution bridge + bijection by greedy decoding
    bridge_ok = True
    for n in range(1, bound + 1):
        t_word = parity_word(n, 40)
        image = substitute(t_word)
        if c_word_of(n, len(image)) != image:
            bridge_ok = False
            break
    checker.check(
        f'(a) C-word = substituted T-word (1 -> 10, 0 -> 0) on '
        f'40-T-step prefixes for all n <= {bound}', bridge_ok)

    decode_ok = True
    for length in range(1, max_len + 1):
        for w in no11_words(length):
            u, t = greedy_decode(w)
            if t != spans_t(w):
                decode_ok = False
            image = substitute(u)
            # a trailing 1 truncates its block's forced 0
            if image[:len(w)] != w or len(image) - len(w) > 1:
                decode_ok = False
    checker.check(
        f'(a) greedy decoding inverts the substitution on every '
        f'no-11 word of length <= {max_len}, with (a\')\'s t formula',
        decode_ok)

    # -- leg 3: (a') realization, exhaustive over admissible prefixes.
    # The Terras bijection (residue mod 2^t <-> first t T-parities) is
    # verified exhaustively per width t, then each admissible C-prefix
    # is located through it and verified by DIRECT C-orbit computation
    # on several members of its class -- and on no other class, by the
    # bijection (each T-word has exactly one residue).
    realization_ok = True
    residue_of = {}                      # t -> {T-word: residue}
    for t in range(1, max_len + 1):
        table = {r: class_word(r, t) for r in range(1 << t)}
        if len(set(table.values())) != 1 << t:
            realization_ok = False       # bijection at width t
        residue_of[t] = {word: r for r, word in table.items()}
    for length in range(1, max_len + 1):
        for w in no11_words(length):
            u, t = greedy_decode(w)
            if t != spans_t(w):
                realization_ok = False
                continue
            modulus = 1 << t
            r = residue_of[t].get(u)
            if r is None:
                realization_ok = False
                continue
            members = [r + i * modulus for i in range(1, 5)]
            if any(c_word_of(n, length) != w for n in members):
                realization_ok = False
            # a neighboring class must NOT realize w
            if c_word_of(r + 1 + modulus, length) == w:
                realization_ok = False
    checker.check(
        f'(a\') every no-11 word of length <= {max_len} is realized '
        f'by exactly one residue class mod 2^t (Terras bijection '
        f'verified exhaustively per width; members checked by direct '
        f'C-orbit computation; neighbor class excluded)',
        realization_ok)

    # -- leg 4: drift identity, exact in Q, on whole orbits
    identity_ok = True
    for n0 in (27, 703, 871, 26623, 77031):
        values = c_orbit_to_one(n0)
        if values is None:
            identity_ok = False
            continue
        product = Fraction(1)
        a = e = 0
        for k, v in enumerate(values[:-1]):
            if v % 2 == 1:
                product *= 1 + Fraction(1, 3 * v)
                a += 1
            else:
                e += 1
            predicted = (Fraction(n0) * Fraction(3) ** a
                         / Fraction(2) ** e * product)
            if predicted != values[k + 1]:
                identity_ok = False
                break
    checker.check(
        '(b) drift identity exact in Q at every step of the orbits '
        'of 27, 703, 871, 26623, 77031', identity_ok)

    # -- leg 5: caps in product form + the real-W falsifier
    values = c_orbit_to_one(27)
    if values is None:
        raise AssertionError('27 did not reach 1 within max_steps')
    odd_values = [v for v in values[:-1] if v % 2 == 1]
    a = len(odd_values)
    W = min(odd_values) - 1               # integer floor below all
    true_product = Fraction(1)
    for v in odd_values:
        true_product *= 1 + Fraction(1, 3 * v)
    cap1 = (1 + Fraction(1, 3 * W)) ** a
    cap2 = Fraction(1)
    for i in range(1, a + 1):
        cap2 *= 1 + Fraction(1, 3 * (W + i))
    distinct = len(set(odd_values)) == a
    checker.check(
        '(b) Cap 1 and Cap 2 hold in exact product form on the odd '
        'values of the orbit of 27 (distinct, integer W)',
        distinct and true_product <= cap1 and true_product <= cap2)
    # real-W falsifier: value 17 > W = 33/2, display term uses W + 1
    real_w = Fraction(33, 2)
    true_term = 1 + Fraction(1, 3 * 17)
    display_term = 1 + Fraction(1, 3 * (real_w + 1))
    integer_term = 1 + Fraction(1, 3 * (16 + 1))
    checker.check(
        '(b) real-W falsifier: value 17 > 33/2 VIOLATES Cap 2\'s '
        'display (1/51 > 2/105) while integer W = 16 restores it '
        'with equality', 17 > real_w and true_term > display_term
        and Fraction(1, 51) > Fraction(2, 105)
        and true_term == integer_term)

    # -- leg 6: window and margin integer certificates
    checker.check(
        '(c) margin sign: log2/log6 > 1/3 iff 2^3 > 6; 5n+1 edge '
        'log2/log10 < 1/3 iff 2^3 < 10 (both integer-certified)',
        2 ** 3 > 6 and 2 ** 3 < 10)
    # e < 3 by series with tail bound: e <= sum_{k<8} 1/k! + 2/8!
    e_upper = sum(Fraction(1, factorial(k)) for k in range(8)) \
        + Fraction(2, factorial(8))
    checker.check(
        '(d) e < 3 (exact series + tail), hence log 6 > 1 and the '
        'pinning width 1/(6 W log6) < 1/(4W) = 2^-70 at W = 2^68',
        e_upper < 3 and 6 > 3 and 4 * 2 ** 68 == 2 ** 70)

    # -- leg 7: cycle identities, pinning direction, cousin reversal
    trivial = [1, 4, 2]
    a_t = sum(1 for v in trivial if v % 2 == 1)
    e_t = len(trivial) - a_t
    product = Fraction(1)
    for v in trivial:
        if v % 2 == 1:
            product *= 1 + Fraction(1, 3 * v)
    checker.check(
        '(d) trivial C-cycle (1, 4, 2): identity 2^e = 3^a '
        'prod(1 + 1/(3v)) holds exactly (2^2 = 3 * 4/3)',
        Fraction(2) ** e_t == Fraction(3) ** a_t * product)

    cousin = partial(c_step, m=3, b=-1)
    reversal_ok = True
    for seed in (1, 5, 17):
        cycle = [seed]
        v = cousin(seed)
        while v != seed:
            cycle.append(v)
            v = cousin(v)
        a_c = sum(1 for v in cycle if v % 2 == 1)
        e_c = len(cycle) - a_c
        product = Fraction(1)
        for v in cycle:
            if v % 2 == 1:
                product *= 1 - Fraction(1, 3 * v)
        if Fraction(2) ** e_c != Fraction(3) ** a_c * product:
            reversal_ok = False
        if not 2 ** e_c < 3 ** a_c:          # reversed inequality
            reversal_ok = False
        if not 6 ** a_c > 2 ** len(cycle):   # density above the edge
            reversal_ok = False
    checker.check(
        '(d) cousin reversal on 3n-1 cycles through 1, 5, 17: exact '
        'identity with (1 - 1/(3v)) factors, 2^e < 3^a, densities '
        'ABOVE log2/log6 (6^a > 2^p) -- pinning is +1-specific',
        reversal_ok)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
