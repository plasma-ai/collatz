#!/usr/bin/env python3
"""The function-field falsifier at link 8: exact GF(2)[t] verification.

Link 8's target shape is an effective bound
log gcd(rho(w), 2^A - 3^K) <= eps * A off the trivial-necklace powers.
Transcribed to F_2[t] by 2 -> t, 3 -> 1 + t, a word w = (l_1, ..., l_K)
(letters l_i >= 1, sum l_i = A) has

    rho_t(w) = SUM_{i=1..K} (1+t)^(K-i) * t^(e_{i-1}),
    e_j = l_1 + ... + l_j (e_0 = 0),
    Delta_t = t^A + (1+t)^K            (char 2: + is -),

the exact analogue of the integer carry rho and conductor Delta. This
script verifies, in exact GF(2) polynomial arithmetic (integers as bit
masks, standard library only, deterministic, under a minute):

 1. FAMILY k=2, cell (K, A) = (3, 6): exhaustively over all primitive
    words, max deg gcd(rho_t, Delta_t) = 2, attained by three words
    including (1, 1, 4), whose ENTIRE carry divides the conductor
    (gcd = rho_t), and (4, 1, 1), whose rho_t has degree 4 — the gcd
    carries half the degree of rho_t at the family's base cell.
 2. FAMILY k=3, cell (7, 14): exhaustively, max deg gcd = 8 >= A/2 = 7,
    attained by the witness word (6, 2, 1, 1, 1, 1, 2) among others.
 3. FAMILY k=4, cell (15, 30): the pinned primitive witness
    (1, 1, 1, 1, 1, 1, 1, 2, 2, 6, 5, 2, 2, 3, 1) has deg gcd = 18
    >= A/2 = 15. (The cell's word count ~7.8e7 makes exhaustion pointless
    once one witness is exhibited: existence is the falsifier.)
 4. CONTROLS off the family — cells (7, 13), (7, 15), (6, 12), (5, 10)
    exhaustively: max deg gcd = 4, 0, 4, 2 respectively, every one
    strictly below A/2. The linear-in-A gcd degree is a property of the
    cells (K, A) = (2^k - 1, 2(2^k - 1)), not of F_2[t] words at large.
 5. The mechanism: the char-2 Frobenius (1+t)^(2^k) = t^(2^k) + 1,
    checked for k = 2, 3, 4 — the identity that has no integer analogue.

Exit 0 = every check passes; writes output/results.json.
"""

from __future__ import annotations

import json
from itertools import combinations
from pathlib import Path


# ---- GF(2)[t] arithmetic on ints-as-bitmasks --------------------------------

def pmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def pdeg(a):
    return a.bit_length() - 1


def pmod(a, b):
    db = pdeg(b)
    while a and pdeg(a) >= db:
        a ^= b << (pdeg(a) - db)
    return a


def pgcd(a, b):
    while b:
        a, b = b, pmod(a, b)
    return a


def onep_pow(n):
    """(1 + t)^n by square-and-multiply."""
    r = 1
    base = 0b11
    while n:
        if n & 1:
            r = pmul(r, base)
        base = pmul(base, base)
        n >>= 1
    return r


# ---- the transcription ------------------------------------------------------

def rho_t(word):
    K = len(word)
    r = 0
    e = 0
    for i, l in enumerate(word):
        r ^= pmul(onep_pow(K - 1 - i), 1 << e)
        e += l
    return r


def delta_t(K, A):
    return (1 << A) ^ onep_pow(K)


def is_primitive(word):
    K = len(word)
    for d in range(1, K):
        if K % d == 0 and word == word[d:] + word[:d]:
            return False
    return True


def compositions(A, K):
    for cuts in combinations(range(1, A), K - 1):
        prev = 0
        w = []
        for c in cuts:
            w.append(c - prev)
            prev = c
        w.append(A - prev)
        yield tuple(w)


def exhaustive_max(K, A):
    """(max deg gcd, one maximizing word, attainer count) over primitive words."""
    D = delta_t(K, A)
    best, best_w, count = 0, None, 0
    for w in compositions(A, K):
        if not is_primitive(list(w)):
            continue
        d = pdeg(pgcd(rho_t(w), D))
        if d > best:
            best, best_w, count = d, w, 1
        elif d == best:
            count += 1
    return best, best_w, count


def main():
    results = {}
    failures = []

    def check(name, cond, detail):
        results[name] = {"pass": bool(cond), **detail}
        print(f"{'PASS' if cond else 'FAIL'} {name}: {detail}")
        if not cond:
            failures.append(name)

    # 1. family k=2, exhaustive
    d2, w2, c2 = exhaustive_max(3, 6)
    D2 = delta_t(3, 6)
    r114 = rho_t((1, 1, 4))
    d411 = pdeg(pgcd(rho_t((4, 1, 1)), D2))
    check(
        "family_k2_exhaustive",
        d2 == 2 and c2 == 3
        and pgcd(r114, D2) == r114 and pdeg(r114) == 2
        and d411 == 2 and pdeg(rho_t((4, 1, 1))) == 4,
        {"cell": [3, 6], "max_deg_gcd": d2, "attainers": c2,
         "carry_divides_conductor_at": [1, 1, 4],
         "deg_gcd_at_411": d411, "deg_rho_at_411": pdeg(rho_t((4, 1, 1)))},
    )

    # 2. family k=3, exhaustive
    d3, w3, c3 = exhaustive_max(7, 14)
    named3 = (6, 2, 1, 1, 1, 1, 2)
    dn3 = pdeg(pgcd(rho_t(named3), delta_t(7, 14)))
    check(
        "family_k3_exhaustive",
        d3 == 8 and d3 >= 7 and dn3 == 8 and is_primitive(list(named3)),
        {"cell": [7, 14], "max_deg_gcd": d3, "half_A": 7,
         "named_witness": list(named3), "named_witness_deg_gcd": dn3,
         "attainers": c3},
    )

    # 3. family k=4, pinned witness
    w4 = (1, 1, 1, 1, 1, 1, 1, 2, 2, 6, 5, 2, 2, 3, 1)
    ok_cell = len(w4) == 15 and sum(w4) == 30
    d4 = pdeg(pgcd(rho_t(w4), delta_t(15, 30)))
    check(
        "family_k4_witness",
        ok_cell and is_primitive(list(w4)) and d4 == 18 and d4 >= 15,
        {"cell": [15, 30], "witness": list(w4), "deg_gcd": d4,
         "half_A": 15},
    )

    # 4. controls off the family
    expected = {(7, 13): 4, (7, 15): 0, (6, 12): 4, (5, 10): 2}
    for (K, A), exp in expected.items():
        d, w, c = exhaustive_max(K, A)
        check(
            f"control_{K}_{A}",
            d == exp and 2 * d < A,
            {"cell": [K, A], "max_deg_gcd": d, "expected": exp,
             "strictly_below_half_A": 2 * d < A},
        )

    # 5. the Frobenius mechanism
    frob = all(
        onep_pow(2**k) == (1 << 2**k) ^ 1 for k in (2, 3, 4)
    )
    check("frobenius_char2", frob, {"k": [2, 3, 4]})

    out = Path(__file__).resolve().parent / "output"
    out.mkdir(exist_ok=True)
    (out / "results.json").write_text(
        json.dumps(results, indent=2, sort_keys=True) + "\n"
    )
    print(f"RESULT {'OK' if not failures else 'FAIL ' + ','.join(failures)}")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
