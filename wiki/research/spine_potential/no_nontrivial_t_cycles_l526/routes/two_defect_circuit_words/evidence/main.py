#!/usr/bin/env python3
"""Two-defect circuit words: exact finite harness for the composite transfer.

The route (see ``../_index.md``) studies w = C' C^s C'' C^t, a circuit
C = (k, h) being the exponent word (1^{k-1}, h+1), with all six circuit
parameters positive, C' != C, C'' != C (C' = C'' allowed), s, t >= 0 and
s + t >= 1. Every quantity is rebuilt from the literal exponent word: its
length K, letter sum A, prefix-sum carry rho and conductor
Delta = 2^A - 3^K. The composite transfer is checked against that literal
carry, never used to produce it. Checks are over distinct normalized tuples
of the declared box unless a clause says raw tuples or fixed controls:

1.  normalization: a raw tuple with t = 0 is rotated to C'' C' C^s, the
    tuple (C, C'', C', 0, s); the normalized word equals the literal
    rotation of the raw word, the exact rotation identity
    2^{A(b)} rho(ab) - 3^{|b|} rho(ba) = Delta rho(b) holds, gcd(6, Delta)
    = 1, and Delta | rho has the same truth value in both readings;
2.  clause 1: W = W(C, v) = D(C) rho(v) - r_C D(v), v = C' C^s C'', by
    literal words, counted by sign, with its exact 2-adic valuation when
    nonzero; the valuation helper refuses zero;
3.  clause 2: D(C) rho(w) = r_C Delta + 3^{tk} W, and the supplementary
    expansion W = 3^{sk+k''} W(C,C') + 2^{k'+h'+s(k+h)} W(C,C'');
4.  clause 3: Delta | rho(w) implies Delta | W; under Delta | W, with
    j = W/Delta, Delta | rho(w) iff D(C) | r_C + 3^{tk} j (the full
    conductor criterion (J)); its numerator multiplied by Delta is checked
    against the literal carry on every tuple, at both readings, and that
    same numerator supplies the predicate; every exact positive integer quotient at
    Delta > 0 is a stop-and-validate candidate and stops the run immediately
    with its raw/normalized inputs, full (J), quotient and orbit trace;
5.  clause 4: the two-reading identity
    2^{A(C'' C^t)} W - 3^{k''+sk} W(C, C'' C^t C') = Delta W(C, C''),
    hence Delta | W iff Delta | W(C, C'' C^t C'); when s >= 1 the second
    transfer at C'' C^t C' C^s and the route's second necessary relation
    (antecedent: Delta | rho(w));
6.  clause 5: the full block identity and v_2(rho(w) + Delta) = k' at the
    normalized rotation (k'' at the second reading); under Delta | W the
    integer V = 2^{k+h} - 2^k + 3^{tk} j satisfies
    Delta V = D(C)(rho(w) + Delta), V != 0, v_2(V) = k', and
    sign V = sign D(C) when Delta > 0, and the same checks for V';
7.  clause 6: Delta against |W| in all eight conductor-sign patterns; the
    proposed all-positive bound Delta > |W| on every (+,+,+) tuple, whose
    failures are expected rejection data; the observed valuation formula
    v_2(W) = min(k,k') (k != k'), k + min(h,h') (k = k'); adjacent and
    equal-defect tables;
8.  clause 7: Lemma 0 (a) (C' = C'', s + t = 1, a rotation of the
    one-defect word C C'^2) and (b) (C' = C'', s = t >= 1, w = uu with
    u = C' C^s: concatenation factors, quotient equality by cross
    multiplication, Delta > 0 iff D(u) > 0), counted separately;
9.  clause 8 and the witness: the one-defect twin (7, 11) control, the
    family control C = (3,3), C' = C'' = (4,1), s = t = 1, the synthetic
    (J) rejection control at C = (4,1), t = 1, j = 3, a literal negative
    (J) rejection at (5,2,5,4,2,1,0,1) outside the box, and the all-positive
    witness C = (1,3), C' = (3,2), C'' = (5,3), s = 0, t = 1 rejecting the
    proposed size bound; signed-integer orbit checks at every hit;
10. two members outside the box with m = 109 and m = 94 at Delta > 0 lying
    in the joint size window Delta <= min(|W|, |W(C, C'' C^t C')|), where
    the exact depth k' (first) or k'' (second) makes Delta | W impossible:
    the integer comparison (2^{k+h} - 2^k) Delta + 3^{tk} |W| < 2^{k'} Delta,
    and its second-reading form with s, k''; both also satisfy the sharper
    windows Delta 2^{v_2(W)} <= |W| and Delta 2^{v_2(W2nd)} <= |W2nd|;
11. two fixed members at m = 92 and m = 142 satisfy all three size/depth
    inequalities after replacing Delta by 2^A/(1024 K^14), yet fail the
    original window Delta <= |W|. These reject uniform emptiness of that
    weaker system, not of the system with the actual Delta; a further
    m = 92 control survives this relaxation but fails its far-regime
    counterpart, which uses Delta > 2^{A-1};
12. the complete first-positive-cell width certificate for 1 <= K < 8192,
    the finite range proved in ../uniform_closure.md: every width is below
    2^11. This runs in both full and quick modes, with a false-bound
    mutation checked by the same routine; tuple mode does not run it;
13. a separate literal-word box with one, two and three defects, checking
    the cyclic affine and suffix-sum identities and sign bounds used by
    ../bounded_defect_sketch.md, through bounded_defect.py. This is an
    interface check, not evidence of the infinite conclusion by enumeration;
14. integral_cycle.py checks the actual-entrance interface used by
    ../integral_cycle_bound.md, with 208 positive-conductor patterns through
    six defects, finite realized integer segments, mixed-exponent constants
    and the magnitude-relaxation ray. These are finite interface and arithmetic
    checks, not an enumeration proving the universal height bound or the
    seventeen-defect corollary. Full and quick modes both include this leg.

Domain: full box k, k', k'' in 1..5, h, h', h'' in 1..3, s, t in 0..3
(44,100 raw tuples); --quick uses k's in 1..3, h's in 1..3, s, t in 0..2
(4,608 raw tuples) and pins only the counts that box forces.
--tuple K H K1 H1 K2 H2 S T prints the full literal record of one family
member and checks its obligations. Arithmetic: Python integers only.
Standard library plus tools.Checker; no randomness; no Python assert
statements. The cyclic modules also use exact Fractions. Runtime: a few
seconds in full mode, less with --quick.
Writes nothing.

Run from the repository root:
    uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/main.py
adding --quick, or --tuple 1 3 3 2 5 3 0 1 for the all-positive witness.

Limitations: the width certificate covers exactly its proved finite range;
the uniform analytic reduction and source bridges require mathematical
scrutiny. Census counts cover the displayed finite box. The fixed
large-m tuples are single instances, not an unbounded family or a uniform
exclusion. The observed valuation formula and the localization of size
failures are finite observations, not proofs.
"""

from __future__ import annotations

import sys
from collections import Counter

from tools import Checker, evidence_parser
from bounded_defect import check_bounded_defects
from integral_cycle import check_integral_cycles
from uniform_width import check_uniform_width

FULL_BOX = {"k": (1, 5), "h": (1, 3), "run": (0, 3)}
QUICK_BOX = {"k": (1, 3), "h": (1, 3), "run": (0, 2)}
SIGN_PATTERNS = [a + b + c for a in "+-" for b in "+-" for c in "+-"]
CELLS = ("Delta>0", "Delta<0")

# Counts forced by each box, and the account figures over the full box;
# every run recomputes them and fails on a mismatch.
EXPECTED_QUICK = {
    "raw tuples": 4608,
    "raw tuples moved by normalization": 1152,
    "distinct normalized tuples": 3456,
}
EXPECTED_FULL = {
    "raw tuples": 44100,
    "raw tuples moved by normalization": 8820,
    "distinct normalized tuples": 35280,
    "raw Lemma 0 (a)": 420,
    "raw Lemma 0 (b)": 630,
    "raw positive cells": 27373,
    "normalized positive cells": 21826,
    "raw all-positive tuples": 8640,
    "normalized all-positive failures of Delta > |W|": 18,
    "raw-orientation all-positive failures": 1448,
    "raw-orientation all-positive failures with t >= 1": 18,
    "W-divisible positive cells": 0,
    "W-divisible negative cells": 2,
    "negative cells passing (J)": 2,
    "(J) rejections by cell": {"Delta>0": 0, "Delta<0": 0},
    "normalized classes": {"distinct defects": 32760, "Lemma 0 (a)": 210,
                           "Lemma 0 (b)": 630, "equal defects, s != t": 1680,
                           "distinct defects, s = t": 8190},
    "W signs by cell (positive, negative, zero)": {
        "Delta>0": (13729, 8097, 0), "Delta<0": (3977, 9477, 0)},
    "nonzero W valuation histogram": {1: 12096, 2: 9744, 3: 7056, 4: 4032, 5: 1008, 6: 1008, 7: 336},
    "second transfer cells": {"Delta>0": 16279, "Delta<0": 10181},
    "conductor signs (tuples, positive, size, joint)": {
        "+++": (6912, 6912, 18, 18), "++-": (5184, 4836, 831, 283),
        "+-+": (5184, 4836, 253, 213), "+--": (3888, 2449, 580, 258),
        "-++": (5832, 2311, 808, 537), "-+-": (3240, 241, 120, 81),
        "--+": (3240, 241, 101, 75), "---": (1800, 0, 0, 0)},
    "raw size-bound failures by m": {3: 498, 4: 478, 5: 472},
    "equal-defect size survivors by s": {0: 4, 1: 1, 2: 40, 3: 35},
    "joint size window survivors by m": {3: 872, 4: 554, 5: 28, 6: 11},
}


# --------------------------------------------------------------- primitives

def circuit(k, h):
    """The exponent word (1^{k-1}, h+1) of the circuit C = (k, h)."""
    return (1,) * (k - 1) + (h + 1,)


def carry(word):
    """rho(word) = SUM_i 3^{K-1-i} 2^{E_i}, E_i the prefix sums, E_0 = 0."""
    K = len(word)
    total = 0
    prefix = 0
    for index, letter in enumerate(word):
        total += 3 ** (K - 1 - index) * 2**prefix
        prefix += letter
    return total


def conductor(word):
    return 2 ** sum(word) - 3 ** len(word)


def v2(n):
    """Exact 2-adic valuation of a nonzero integer; zero is refused."""
    if n == 0:
        raise ValueError("v_2 of zero is undefined")
    n = abs(n)
    return (n & -n).bit_length() - 1


def sign(n):
    return (n > 0) - (n < 0)


def wronskian(u, v):
    """W(u, v) = rho(v) D(u) - rho(u) D(v), from the literal words."""
    return carry(v) * conductor(u) - carry(u) * conductor(v)


def family_word(k, h, k1, h1, k2, h2, s, t):
    C = circuit(k, h)
    return circuit(k1, h1) + C * s + circuit(k2, h2) + C * t


def block_sum(word):
    """SUM_b 2^{e_b} (2^{g_b} - 1) 3^{K - t_b} over the letters above 1.

    Positions t_b are one-based, g_b = letter - 1 is the excess, and
    e_b = t_b + (sum of earlier excesses). Returns the sum and t_1.
    """
    K = len(word)
    total = 0
    excess = 0
    first = None
    for index, letter in enumerate(word):
        if letter == 1:
            continue
        position = index + 1
        total += 2 ** (position + excess) * (2 ** (letter - 1) - 1) * 3 ** (K - position)
        excess += letter - 1
        if first is None:
            first = position
    return total, first


def orbit_trace(x, word):
    """Return (valid, trace) for the exact signed-integer orbit, including failures."""
    y = x
    trace = []
    for i, e in enumerate(word):
        z = 3 * y + 1
        actual = v2(z) if z else None
        exact = y % 2 != 0 and actual == e
        following = z // 2**e if exact else None
        trace.append((i, y, e, z, actual, following))
        if not exact:
            return False, trace
        y = following
    return y == x, trace


def orbit_returns(x, word):
    """Every exponent exact, all iterates odd integers, and ending at x."""
    return orbit_trace(x, word)[0]


def scaled_J_numerator(k, h, run, W, Delta):
    """Delta times the (J) numerator, defined even when Delta does not divide W."""
    return carry(circuit(k, h)) * Delta + 3 ** (run * k) * W


def criterion_J(k, h, numerator, Delta):
    """Under Delta | W, test the full (J) using its already computed numerator.

    numerator = Delta * (r_C + 3^{run*k} W/Delta), so divisibility by
    Delta * D(C) is exactly (J). No division or discarded prime factor.
    """
    C = circuit(k, h)
    return numerator % (Delta * conductor(C)) == 0


def observed_valuation(k, h, k1, h1):
    """The finite observation under test: min(k,k') or k + min(h,h')."""
    return min(k, k1) if k != k1 else k + min(h, h1)


def normalize(k, h, k1, h1, k2, h2, s, t):
    """Rotate t = 0 to C'' C' C^s; return the tuple and the raw offset."""
    if t >= 1:
        return (k, h, k1, h1, k2, h2, s, t), 0
    return (k, h, k2, h2, k1, h1, 0, s), k1 + s * k


def in_family(k, h, k1, h1, k2, h2, s, t):
    return (
        min(k, h, k1, h1, k2, h2) >= 1
        and (k1, h1) != (k, h)
        and (k2, h2) != (k, h)
        and min(s, t) >= 0
        and s + t >= 1
    )


def lemma0_class(k, h, k1, h1, k2, h2, s, t):
    if (k1, h1) != (k2, h2):
        return "distinct defects"
    if s + t == 1:
        return "Lemma 0 (a)"
    if s == t:
        return "Lemma 0 (b)"
    return "equal defects, s != t"


def raw_tuples(box):
    klo, khi = box["k"]
    hlo, hhi = box["h"]
    rlo, rhi = box["run"]
    circuits = [(k, h) for k in range(klo, khi + 1) for h in range(hlo, hhi + 1)]
    for k, h in circuits:
        for k1, h1 in circuits:
            if (k1, h1) == (k, h):
                continue
            for k2, h2 in circuits:
                if (k2, h2) == (k, h):
                    continue
                for s in range(rlo, rhi + 1):
                    for t in range(rlo, rhi + 1):
                        if s + t >= 1:
                            yield (k, h, k1, h1, k2, h2, s, t)


# ------------------------------------------------------------ the record

def evaluate(k, h, k1, h1, k2, h2, s, t):
    """Every quantity from literal words; also allows a raw t = 0 reading."""
    C, C1, C2 = circuit(k, h), circuit(k1, h1), circuit(k2, h2)
    v = C1 + C * s + C2
    w = v + C * t
    K, A = len(w), sum(w)
    Delta = conductor(w)
    rho_w = carry(w)
    DC, rC = conductor(C), carry(C)
    W = wronskian(C, v)
    W1, W2 = wronskian(C, C1), wronskian(C, C2)
    second_block = C2 + C * t + C1
    second_word = second_block + C * s
    Wsecond = wronskian(C, second_block)
    rec = {
        "tuple": (k, h, k1, h1, k2, h2, s, t),
        "word": w,
        "m": s + t + 2,
        "K": K,
        "A": A,
        "Delta": Delta,
        "D": (DC, conductor(C1), conductor(C2)),
        "rC": rC,
        "rho_v": carry(v),
        "D_v": conductor(v),
        "W": W,
        "W1": W1,
        "W2": W2,
        "rho_w": rho_w,
        "Wsecond": Wsecond,
        "second_word": second_word,
        "rho_second": carry(second_word),
        "pattern": "".join("+" if d > 0 else "-" for d in (DC, conductor(C1), conductor(C2))),
        "cell": "Delta>0" if Delta > 0 else "Delta<0",
        "class": lemma0_class(k, h, k1, h1, k2, h2, s, t),
    }
    rec["J_numerator_scaled"] = scaled_J_numerator(k, h, t, W, Delta)
    rec["J_second_numerator_scaled"] = scaled_J_numerator(k, h, s, Wsecond, Delta)
    rec["rho_div"] = rho_w % Delta == 0
    rec["W_div"] = W % Delta == 0
    if rec["W_div"]:
        j = W // Delta
        rec["j"] = j
        rec["J"] = criterion_J(k, h, rec["J_numerator_scaled"], Delta)
        rec["J_second"] = criterion_J(k, h, rec["J_second_numerator_scaled"], Delta)
        rec["V"] = 2 ** (k + h) - 2**k + 3 ** (t * k) * j
    return rec


class CandidateFound(RuntimeError):
    """An exact positive integral quotient stops all further computation."""


def stop_on_candidate(rec, raw=None):
    """Print the complete validation input, then stop before any further scan.

    The stop depends on literal carry divisibility, independently of (J).
    This makes an erroneous implementation of (J) unable to hide a hit.
    """
    if rec["Delta"] <= 0 or rec["rho_w"] % rec["Delta"]:
        return
    raw = rec["tuple"] if raw is None else raw
    norm, offset = normalize(*raw)
    print("CANDIDATE: stop and validate; no Collatz counterexample is asserted")
    print(f"  raw tuple={raw}; normalized tuple={norm}; rotation offset={offset}")
    for label, tup in (("raw", raw), ("normalized", norm)):
        record = evaluate(*tup)
        print(f"  {label}: tuple={tup}; word={record['word']}; m={record['m']}; "
              f"K={record['K']}; A={record['A']}")
        print(f"    Delta={record['Delta']}; rho={record['rho_w']}; W={record['W']}; "
              f"W-divisible={record['W_div']}")
        if record["W_div"]:
            k, _, _, _, _, _, _, t = tup
            total = record["J_numerator_scaled"] // record["Delta"]
            modulus = abs(record["D"][0])
            print(f"    full (J): j={record['j']}; D(C)={record['D'][0]}; "
                  f"r_C={record['rC']}; 3^(tk)={3 ** (t * k)}; numerator={total}; "
                  f"residue modulo {modulus}={total % modulus}; pass={record['J']}")
        if record["rho_div"]:
            x = record["rho_w"] // record["Delta"]
            ok, trace = orbit_trace(x, record["word"])
            print(f"    quotient={x}; exact signed-integer orbit returns={ok}")
            print("    orbit rows: (index, x_i, prescribed e_i, 3*x_i+1, actual v_2, x_(i+1))")
            for row in trace:
                print(f"      {row}")
    raise CandidateFound("positive integral quotient: validation required; computation stopped")


def normalization_obligations(raw, norm, offset, ob):
    """Literal rotation and divisibility for an individual raw/normalized pair."""
    raw_word, word = family_word(*raw), family_word(*norm)
    Delta = conductor(raw_word)
    tag = {"raw": raw, "normalized": norm, "offset": offset, "raw_word": raw_word}
    ob.check("normalized word is the literal rotation of the raw word",
             word == raw_word[offset:] + raw_word[:offset]
             and in_family(*norm) and norm[7] >= 1, tag)
    ob.check("gcd(6, Delta) = 1 and Delta equal in both readings",
             Delta % 2 != 0 and Delta % 3 != 0 and conductor(word) == Delta, tag)
    ob.antecedent("t=0 raw tuple (nontrivial normalization rotation)", raw[7] == 0, Delta)
    if raw[7] == 0:
        a, b = raw_word[:offset], raw_word[offset:]
        ob.check("rotation identity 2^{A(b)} rho(ab) - 3^{|b|} rho(ba) = Delta rho(b)",
                 2 ** sum(b) * carry(a + b) - 3 ** len(b) * carry(b + a) == Delta * carry(b), tag)
        ob.check("Delta | rho has one truth value in both readings",
                 (carry(raw_word) % Delta == 0) == (carry(word) % Delta == 0), tag)


def tuple_obligations(rec, ob):
    """The per-tuple identities and implications of clauses 1-7."""
    k, h, k1, h1, k2, h2, s, t = rec["tuple"]
    C, C1, C2 = circuit(k, h), circuit(k1, h1), circuit(k2, h2)
    DC, rC, Delta, W = rec["D"][0], rec["rC"], rec["Delta"], rec["W"]
    rho_w, w = rec["rho_w"], rec["word"]
    tag = rec["tuple"]
    for name, holds in (
        ("Delta | rho(w): necessary implication and orbit", rec["rho_div"]),
        ("Delta | W: exact j, full (J), quotient relation, V and V'", rec["W_div"]),
        ("Delta > 0 and Delta | W: signs of V and V'", Delta > 0 and rec["W_div"]),
        ("s >= 1: second transfer with a nonempty trailing run", s >= 1),
        ("s = 0: second reading is the defining W identity", s == 0),
        ("s >= 1 and Delta | rho(w): route's second necessary relation", s >= 1 and rec["rho_div"]),
        ("equal defects: factored expansion", C1 == C2),
        ("Lemma 0 (a): equal defects and s+t=1", rec["class"] == "Lemma 0 (a)"),
        ("Lemma 0 (b): equal defects and s=t>=1", rec["class"] == "Lemma 0 (b)"),
    ):
        ob.antecedent(name, holds, Delta)
    ob.check("normalized tuple satisfies the family restrictions and t >= 1",
             in_family(*tag) and t >= 1, tag)
    ob.check("word length and sum match the parameter formulas",
             rec["K"] == k1 + k2 + (s + t) * k
             and rec["A"] == k1 + h1 + k2 + h2 + (s + t) * (k + h), tag)
    ob.check("circuit conductor and carry match 2^{k+h}-3^k, 3^k-2^k",
             DC == 2 ** (k + h) - 3**k and rC == 3**k - 2**k and DC != 0, tag)
    ob.check("W(C,v) = D(C) rho(v) - r_C D(v) from literal v",
             W == DC * rec["rho_v"] - rC * rec["D_v"], tag)
    # clause 2
    ob.check("transfer D(C) rho(w) = r_C Delta + 3^{tk} W, using the (J) numerator",
             DC * rho_w == rec["J_numerator_scaled"], tag)
    ob.check("expansion W = 3^{sk+k''} W(C,C') + 2^{k'+h'+s(k+h)} W(C,C'')",
             W == 3 ** (s * k + k2) * rec["W1"] + 2 ** (k1 + h1 + s * (k + h)) * rec["W2"], tag)
    # clause 3
    if rec["rho_div"]:
        ob.check("Delta | rho(w) implies Delta | W", rec["W_div"], tag)
        ob.check("Delta | rho(w): exact signed-integer orbit with the word's exponents",
                 orbit_returns(rho_w // Delta, w), tag)
    if rec["W_div"]:
        j = rec["j"]
        ob.check("j = W/Delta is exact", j * Delta == W, tag)
        ob.check("(J): Delta | rho(w) iff D(C) | r_C + 3^{tk} j", rec["J"] == rec["rho_div"], tag)
        j2 = rec["Wsecond"] // Delta
        ob.check("quotient relation 2^{A(C''C^t)} j - 3^{k''+sk} j2nd = W(C,C'')",
                 j2 * Delta == rec["Wsecond"]
                 and 2 ** (k2 + h2 + t * (k + h)) * j - 3 ** (k2 + s * k) * j2 == rec["W2"], tag)
        ob.check("second (J): Delta | rho(w') iff D(C) | r_C + 3^{sk} j2nd",
                 j2 * Delta == rec["Wsecond"]
                 and rec["J_second"] == (rec["rho_second"] % Delta == 0), tag)
    # clause 5
    blocks, first = block_sum(w)
    ob.check("block identity rho(w) + Delta = SUM_b 2^{e_b}(2^{g_b}-1)3^{K-t_b}",
             rho_w + Delta == blocks and first == k1, tag)
    ob.check("depth v_2(rho(w) + Delta) = k'",
             rho_w + Delta != 0 and v2(rho_w + Delta) == k1, tag)
    if rec["W_div"]:
        V = rec["V"]
        ob.check("V: Delta V = D(C)(rho(w) + Delta)", Delta * V == DC * (rho_w + Delta), tag)
        ob.check("V != 0 and v_2(V) = k'", V != 0 and v2(V) == k1, tag)
        Vsecond = 2 ** (k + h) - 2**k + 3 ** (s * k) * j2
        ob.check("V': Delta V' = D(C)(rho(w') + Delta), V' != 0 and v_2(V') = k''",
                 Delta * Vsecond == DC * (rec["rho_second"] + Delta)
                 and Vsecond != 0 and v2(Vsecond) == k2, tag)
        if Delta > 0:
            ob.check("sign V = sign V' = sign D(C) at Delta > 0",
                     sign(V) == sign(Vsecond) == sign(DC), tag)
    # clause 4
    second, Wsecond = rec["second_word"], rec["Wsecond"]
    offset = k1 + s * k
    ob.check("C'' C^t C' C^s is the literal rotation of w", second == w[offset:] + w[:offset], tag)
    ob.check("second reading: Delta and carry divisibility agree with w",
             conductor(second) == Delta and (rec["rho_second"] % Delta == 0) == rec["rho_div"], tag)
    ob.check("two-reading identity 2^{A(C''C^t)} W - 3^{k''+sk} W2nd = Delta W(C,C'')",
             2 ** sum(C2 + C * t) * W - 3 ** (k2 + s * k) * Wsecond == Delta * rec["W2"], tag)
    ob.check("Delta | W iff Delta | W(C, C'' C^t C')", rec["W_div"] == (Wsecond % Delta == 0), tag)
    ob.check("observed: W(C, C'' C^t C') != 0 with v_2 = v_2(W(C,C''))",
             Wsecond != 0 and rec["W2"] != 0 and v2(Wsecond) == v2(rec["W2"]), tag)
    ob.check("second reading: v_2(rho(C''C^tC'C^s) + Delta) = k''",
             rec["rho_second"] + Delta != 0 and v2(rec["rho_second"] + Delta) == k2, tag)
    if s >= 1:
        ob.check("second transfer D(C) rho(C''C^tC'C^s) = r_C Delta + 3^{sk} W2nd, using the (J) numerator",
                 DC * rec["rho_second"] == rec["J_second_numerator_scaled"], tag)
        if rec["rho_div"]:
            ob.check("route's second relation: Delta | rho(w) implies Delta | W2nd",
                     Wsecond % Delta == 0, tag)
    else:
        ob.check("s=0: D(C) rho(w') = r_C Delta + W(C,w') using the (J) numerator",
                 DC * rec["rho_second"] == rec["J_second_numerator_scaled"], tag)
    if C1 == C2:
        factor = 3 ** (s * k + k1) + 2 ** (k1 + h1 + s * (k + h))
        ob.check("equal defects: W = W(C,C') (3^{sk+k'} + 2^{k'+h'+s(k+h)}), factor odd",
                 W == rec["W1"] * factor and factor % 2 == 1, tag)
    # clause 7
    if rec["class"] == "Lemma 0 (a)":
        one_defect = C + C1 + C1
        found = any(one_defect == w[i:] + w[:i] for i in range(len(w)))
        ob.check("Lemma 0 (a): w is a rotation of the one-defect word C C'^2", found, tag)
        ob.check("Lemma 0 (a): one-defect reading has the same cell sign and carry divisibility",
                 conductor(one_defect) == Delta
                 and (carry(one_defect) % Delta == 0) == rec["rho_div"], tag)
    if rec["class"] == "Lemma 0 (b)":
        u = C1 + C * s
        Du, ru, Ku, Au = conductor(u), carry(u), len(u), sum(u)
        ob.check("Lemma 0 (b): w = uu, u = C' C^s", w == u + u, tag)
        ob.check("Lemma 0 (b): rho(uu) = (3^|u| + 2^A(u)) rho(u), D(uu) = (2^A(u) + 3^|u|) D(u)",
                 rho_w == (3**Ku + 2**Au) * ru and Delta == (2**Au + 3**Ku) * Du, tag)
        ob.check("Lemma 0 (b): rho(w) D(u) = rho(u) Delta and Delta > 0 iff D(u) > 0",
                 rho_w * Du == ru * Delta and (Delta > 0) == (Du > 0), tag)


class Obligations:
    """Aggregate per-tuple obligations; keep the first failing tuple."""

    def __init__(self):
        self.count = Counter()
        self.failed = Counter()
        self.first = {}
        self.antecedents = {}

    def antecedent(self, name, holds, Delta):
        counts = self.antecedents.setdefault(name, {cell: 0 for cell in CELLS})
        counts["Delta>0" if Delta > 0 else "Delta<0"] += bool(holds)

    def check(self, name, ok, tag):
        self.count[name] += 1
        if not ok:
            self.failed[name] += 1
            self.first.setdefault(name, tag)
        return ok

    def report(self, checker, scope):
        for name, cases in self.count.items():
            detail = f"{self.failed[name]} failures, first tuple {self.first.get(name)}"
            first = self.first.get(name)
            if isinstance(first, tuple) and len(first) == 8:
                detail += f", literal word {family_word(*first)}"
            checker.check(f"{name} [{cases} {scope}]", self.failed[name] == 0, detail)
        print(f"CONDITIONAL ANTECEDENTS ({scope}; zero means unexercised):")
        for name, counts in self.antecedents.items():
            print(f"  {name}: {counts}")


# ------------------------------------------------------------ the census

def census(checker, box, expected):
    print(
        f"BOX k,k',k'' in {box['k'][0]}..{box['k'][1]}; h,h',h'' in "
        f"{box['h'][0]}..{box['h'][1]}; s,t in {box['run'][0]}..{box['run'][1]}; "
        "C' != C, C'' != C, s+t >= 1"
    )
    rotation = Obligations()
    ob = Obligations()
    counts = Counter()
    images = set()
    origins = {}
    raw_to_normalized = {}
    raw_size_fail = Counter()
    normalized = []
    for raw in raw_tuples(box):
        counts["raw tuples"] += 1
        counts[f"raw {lemma0_class(*raw)}"] += 1
        norm, offset = normalize(*raw)
        raw_to_normalized[raw] = (norm, offset)
        origins.setdefault(norm, []).append(raw)
        raw_word = family_word(*raw)
        Delta = conductor(raw_word)
        rho_raw = carry(raw_word)
        # Stop at the first raw hit, even if normalization or (J) is defective.
        if Delta > 0 and rho_raw % Delta == 0:
            stop_on_candidate(evaluate(*raw))
        normalization_obligations(raw, norm, offset, rotation)
        if offset:
            counts["raw tuples moved by normalization"] += 1
            images.add(norm)
        else:
            normalized.append(norm)
        # Raw-orientation reconciliation: W of the raw tuple's own block.
        k, h, k1, h1, k2, h2, s, t = raw
        C = circuit(k, h)
        if min(conductor(C), conductor(circuit(k1, h1)), conductor(circuit(k2, h2))) > 0:
            counts["raw all-positive tuples"] += 1
            if Delta <= abs(wronskian(C, circuit(k1, h1) + C * s + circuit(k2, h2))):
                raw_size_fail[s + t + 2] += 1
                counts["raw-orientation all-positive failures with t >= 1"] += t >= 1
        if Delta > 0:
            counts["raw positive cells"] += 1
    counts["distinct normalized tuples"] = len(normalized)
    rotation.report(checker, "raw tuples")
    checker.check(
        "raw/normalized pairs are retained without missing or duplicated tuples",
        len(raw_to_normalized) == counts["raw tuples"]
        and len(normalized) == len(set(normalized))
        and set(normalized) == set(origins)
        and all(len(rows) == (2 if norm[6] == 0 else 1) for norm, rows in origins.items()),
    )
    checker.check(
        "every moved tuple lands on a distinct normalized tuple with s = 0",
        len(images) == counts["raw tuples moved by normalization"]
        and images == {n for n in normalized if n[6] == 0},
    )

    # Pre-built keys: every category prints, including zeros.
    w_sign = {cell: Counter({"W>0": 0, "W<0": 0, "W=0": 0}) for cell in CELLS}
    w_val = Counter()
    div = {cell: Counter({key: 0 for key in (
        "tuples", "Delta | rho", "Delta | W", "(J) pass", "(J) reject",
        "positive integer quotient")}) for cell in CELLS}
    second = {cell: Counter({"s>=1 tuples": 0, "antecedent Delta | rho(w)": 0,
                             "Delta | W2nd": 0}) for cell in CELLS}
    depth = Counter({"V checked": 0, "V sign checked (Delta > 0)": 0})
    patterns = {p: Counter({key: 0 for key in (
        "tuples", "raw weight", "Delta>0", "Delta<0", "Delta>|W| at Delta>0",
        "Delta<=|W| at Delta>0", "Delta=|W| at Delta>0", "Delta<|W| at Delta<0",
        "Delta<=min(|W|,|W2nd|) at Delta>0",
        "Delta | W at Delta>0", "Delta | W at Delta<0",
        "(J) pass at Delta>0", "(J) reject at Delta>0",
        "(J) pass at Delta<0", "(J) reject at Delta<0")})
        for p in SIGN_PATTERNS}
    proposed_fail = Counter()
    joint_by_m = Counter()
    proposed_witness_seen = False
    valuation = Counter({"agree": 0, "disagree": 0, "adjacent agree": 0, "adjacent disagree": 0})
    equal_by_s = {s: Counter({"tuples": 0, "Delta>0": 0, "Delta<=|W| at Delta>0": 0,
                             "W>0": 0, "W<0": 0, "W=0": 0,
                             "v_2(W) = v_2(W(C,C'))": 0})
                  for s in range(box["run"][0], box["run"][1] + 1)}
    equal_depth_by_s = {s: Counter() for s in equal_by_s}
    classes = Counter({c: 0 for c in ("distinct defects", "Lemma 0 (a)", "Lemma 0 (b)",
                                      "equal defects, s != t", "distinct defects, s = t")})
    hits = []
    for norm in normalized:
        rec = evaluate(*norm)
        stop_on_candidate(rec, origins[norm][0])
        tuple_obligations(rec, ob)
        k, h, k1, h1, k2, h2, s, t = norm
        weight = len(origins[norm])
        cell, W, Delta, pattern = rec["cell"], rec["W"], rec["Delta"], rec["pattern"]
        classes[rec["class"]] += 1
        if rec["class"] == "distinct defects" and s == t:
            classes["distinct defects, s = t"] += 1
        # clause 1
        if W == 0:
            w_sign[cell]["W=0"] += 1
        else:
            w_sign[cell]["W>0" if W > 0 else "W<0"] += 1
            w_val[v2(W)] += 1
            agree = v2(W) == observed_valuation(k, h, k1, h1)
            valuation["agree" if agree else "disagree"] += 1
            if s == 0:
                valuation["adjacent agree" if agree else "adjacent disagree"] += 1
        # clause 3
        d = div[cell]
        d["tuples"] += 1
        d["Delta | rho"] += rec["rho_div"]
        if rec["W_div"]:
            d["Delta | W"] += 1
            d["(J) pass" if rec["J"] else "(J) reject"] += 1
        if rec["rho_div"]:
            x = rec["rho_w"] // Delta
            hits.append((norm, x, orbit_returns(x, rec["word"])))
            if Delta > 0 and x > 0:
                d["positive integer quotient"] += 1
        # clause 4
        if s >= 1:
            second[cell]["s>=1 tuples"] += 1
            second[cell]["antecedent Delta | rho(w)"] += rec["rho_div"]
            second[cell]["Delta | W2nd"] += rec["Wsecond"] % Delta == 0
        # clause 5
        if rec["W_div"]:
            depth["V checked"] += 1
            depth["V sign checked (Delta > 0)"] += Delta > 0
        # clause 6
        p = patterns[pattern]
        p["tuples"] += 1
        p["raw weight"] += weight
        p[cell] += 1
        if Delta > 0:
            p["Delta>|W| at Delta>0" if Delta > abs(W) else "Delta<=|W| at Delta>0"] += 1
            p["Delta=|W| at Delta>0"] += Delta == abs(W)
            if Delta <= min(abs(W), abs(rec["Wsecond"])):
                p["Delta<=min(|W|,|W2nd|) at Delta>0"] += 1
                joint_by_m[rec["m"]] += 1
            p["Delta | W at Delta>0"] += rec["W_div"]
        else:
            p["Delta | W at Delta<0"] += rec["W_div"]
            p["Delta<|W| at Delta<0"] += Delta < abs(W)
        if rec["W_div"]:
            p[f"(J) {'pass' if rec['J'] else 'reject'} at {cell}"] += 1
        if pattern == "+++" and Delta <= abs(W):
            proposed_fail[(s, t)] += 1
            proposed_witness_seen |= norm == (1, 3, 3, 2, 5, 3, 0, 1)
        if rec["class"] == "equal defects, s != t":
            e = equal_by_s[s]
            e["tuples"] += 1
            e["Delta>0"] += Delta > 0
            e["Delta<=|W| at Delta>0"] += Delta > 0 and Delta <= abs(W)
            e["W>0" if W > 0 else "W<0" if W < 0 else "W=0"] += 1
            if W:
                equal_depth_by_s[s][v2(W)] += 1
            e["v_2(W) = v_2(W(C,C'))"] += W != 0 and rec["W1"] != 0 and v2(W) == v2(rec["W1"])
    ob.report(checker, "normalized tuples")

    # Reaching this point means the exceptional stop never fired.
    checker.check("no exact positive integer quotient rho(w)/Delta at Delta > 0",
                  div["Delta>0"]["Delta | rho"] == 0)

    # Counts and tables.
    print(f"COUNTS {dict(counts)}")
    print(f"CLASSES (distinct normalized) {dict(classes)}")
    print("CLAUSE 1  W sign by cell (distinct normalized):")
    for cell in CELLS:
        print(f"  {cell}: {dict(w_sign[cell])}")
    print(f"  v_2(W) distribution: {dict(sorted(w_val.items()))}")
    print("CLAUSE 3  divisibility by cell (distinct normalized; antecedents include zeros):")
    for cell in CELLS:
        print(f"  {cell}: {dict(div[cell])}")
    print("CLAUSE 4  second reading, s >= 1 (antecedent of the route's relation: Delta | rho(w)):")
    for cell in CELLS:
        print(f"  {cell}: {dict(second[cell])}")
    positive_antecedent = second["Delta>0"]["antecedent Delta | rho(w)"]
    if positive_antecedent == 0:
        print("  VACUOUS at Delta > 0: the route's second relation has no positive-cell antecedent here")
    print(f"CLAUSE 5  {dict(depth)}")
    if depth["V sign checked (Delta > 0)"] == 0:
        print("  VACUOUS at Delta > 0: no positive cell is W-divisible, so the sign of V is unexercised there")
    print("CLAUSE 6  conductor signs (D(C), D(C'), D(C'')), distinct normalized:")
    print("  raw weight counts preimages of each normalized sign pattern, not raw orientations")
    for pattern in SIGN_PATTERNS:
        print(f"  ({pattern}) {dict(patterns[pattern])}")
    print(f"  joint size window Delta <= min(|W|, |W2nd|) at Delta > 0, by m: {dict(sorted(joint_by_m.items()))}")
    print(f"  proposed all-positive bound Delta > |W|: failures by (s,t) {dict(sorted(proposed_fail.items()))}")
    print(f"  raw-orientation reconciliation: all-positive raw tuples {counts['raw all-positive tuples']}, "
          f"failures of Delta > |W(C, C' C^s C'')| by m {dict(sorted(raw_size_fail.items()))}, "
          f"total {sum(raw_size_fail.values())}")
    print(f"  observed valuation formula: {dict(valuation)}")
    print("  equal defects, s != t, by s:")
    for s in sorted(equal_by_s):
        print(f"    s={s}: {dict(equal_by_s[s])}; nonzero v_2 histogram {dict(sorted(equal_depth_by_s[s].items()))}")
    print(f"  Delta | rho hits (all at Delta < 0): {[(n, x) for n, x, _ in hits]}")

    checker.check("all eight conductor-sign patterns occur", all(patterns[p]["tuples"] > 0 for p in SIGN_PATTERNS))
    checker.check("the mirror pattern (-,-,-) has Delta < 0 throughout", patterns["---"]["Delta>0"] == 0)
    checker.check("W != 0 on every normalized tuple", w_sign["Delta>0"]["W=0"] + w_sign["Delta<0"]["W=0"] == 0)
    checker.check("observed: v_2(W) = min(k,k') or k + min(h,h') on every normalized tuple",
                  valuation["disagree"] == 0)
    figures = dict(counts)
    figures["normalized positive cells"] = div["Delta>0"]["tuples"]
    figures["normalized all-positive failures of Delta > |W|"] = sum(proposed_fail.values())
    figures["raw-orientation all-positive failures"] = sum(raw_size_fail.values())
    figures["W-divisible positive cells"] = div["Delta>0"]["Delta | W"]
    figures["W-divisible negative cells"] = div["Delta<0"]["Delta | W"]
    figures["negative cells passing (J)"] = div["Delta<0"]["(J) pass"]
    figures["(J) rejections by cell"] = {cell: div[cell]["(J) reject"] for cell in CELLS}
    figures["normalized classes"] = dict(classes)
    figures["W signs by cell (positive, negative, zero)"] = {
        cell: tuple(w_sign[cell][key] for key in ("W>0", "W<0", "W=0")) for cell in CELLS}
    figures["nonzero W valuation histogram"] = dict(w_val)
    figures["second transfer cells"] = {cell: second[cell]["s>=1 tuples"] for cell in CELLS}
    figures["conductor signs (tuples, positive, size, joint)"] = {
        p: tuple(patterns[p][key] for key in (
            "tuples", "Delta>0", "Delta<=|W| at Delta>0", "Delta<=min(|W|,|W2nd|) at Delta>0"))
        for p in SIGN_PATTERNS}
    figures["raw size-bound failures by m"] = dict(raw_size_fail)
    figures["equal-defect size survivors by s"] = {
        s: row["Delta<=|W| at Delta>0"] for s, row in equal_by_s.items()}
    figures["joint size window survivors by m"] = dict(sorted(joint_by_m.items()))
    if expected is EXPECTED_FULL:
        checker.check("observed: every all-positive failure of Delta > |W| has (s,t) = (0,1)",
                      set(proposed_fail) == {(0, 1)} and proposed_witness_seen)
    for key, value in expected.items():
        checker.check(f"account figure: {key} = {value}", figures.get(key) == value, str(figures.get(key)))
    return counts


# ------------------------------------------------------------- controls

def check_controls(checker):
    # The valuation helper refuses zero rather than returning a number.
    try:
        v2(0)
        refused = False
    except ValueError:
        refused = True
    checker.check("valuation helper refuses zero; v_2(-12) = 2", refused and v2(-12) == 2)

    # One-defect twin (not a two-defect member): C = (3,3), C' = (4,1), m = 2.
    C, C1 = circuit(3, 3), circuit(4, 1)
    word = C1 + C
    Delta, rho_w = conductor(word), carry(word)
    W = wronskian(C, C1)
    ok = (len(word), sum(word), Delta, W, rho_w) == (7, 11, -139, 3336, 2363)
    ok = ok and W % Delta == 0 and W // Delta == -24 and rho_w % Delta == 0
    ok = ok and rho_w // Delta == -17 and orbit_returns(-17, word)
    ok = ok and conductor(C) * rho_w == carry(C) * Delta + 3**3 * W
    ok = ok and criterion_J(3, 3, scaled_J_numerator(3, 3, 1, W, Delta), Delta)
    checker.check("twin control (one defect): (K,A)=(7,11), Delta=-139, W=3336, j=-24, rho=2363, x=-17", ok)

    # Family member: C = (3,3), C' = C'' = (4,1), s = t = 1 (Lemma 0 (b)).
    rec = evaluate(3, 3, 4, 1, 4, 1, 1, 1)
    ok = (rec["Delta"], rec["W"], rec["rho_w"]) == (-588665, 14127960, 10007305)
    ok = ok and rec["W_div"] and rec["j"] == -24 and rec["J"] and rec["rho_div"]
    ok = ok and rec["rho_w"] // rec["Delta"] == -17 and orbit_returns(-17, rec["word"])
    ok = ok and rec["class"] == "Lemma 0 (b)"
    checker.check("family control (Lemma 0 (b)): Delta=-588665, W=14127960, rho=10007305, j=-24, (J), x=-17", ok)
    ob = Obligations()
    tuple_obligations(rec, ob)
    ob.report(checker, "fixed family control, outside census counts")

    # Synthetic (J) predicate control: j = 3 is supplied independently of a word.
    k, h, t, j = 4, 1, 1, 3
    DC, rC = conductor(circuit(k, h)), carry(circuit(k, h))
    total = scaled_J_numerator(k, h, t, j, 1)
    radical = 7  # the product of the distinct primes of |D(C)| = 49
    ok = (DC, rC, 3 ** (t * k), total) == (-49, 65, 81, 308)
    ok = ok and total % radical == 0 and total % 49 == 14 and not criterion_J(k, h, total, 1)
    checker.check("synthetic (J) control: 308 passes the radical 7, fails the full conductor 49 (residue 14)", ok)
    print("PREDICATE-ONLY COVERAGE: synthetic j supplied=1; radical passes=1; "
          "full (J) rejects=1; no word-family or cycle count is incremented")

    # Literal negative-cell rejection, outside the census (h' = 4).
    # Unlike the synthetic 49-versus-7 control, |D(C)| = 115 is squarefree:
    # this detects projection to the prime 5, not replacement by the radical.
    rec = evaluate(5, 2, 5, 4, 2, 1, 0, 1)
    stop_on_candidate(rec)
    total = rec["J_numerator_scaled"] // rec["Delta"] if rec["W_div"] else None
    ok = (rec["Delta"], rec["W"], rec["rho_w"], rec["D"][0], rec["rC"]) == (
        -7153, -915584, 1947793, -115, 211)
    ok = ok and rec["W_div"] and rec["j"] == 128 and total == 31315
    ok = ok and total % 5 == 0 and total % 115 == 35 and not rec["J"] and not rec["rho_div"]
    checker.check(
        "literal (J) rejection: Delta=-7153, W=-915584, j=128; 31315 passes 5, fails 115 (residue 35)",
        ok,
    )
    print(f"LITERAL REJECTION CONTROL: tuple={rec['tuple']}; word={rec['word']}; "
          f"Delta={rec['Delta']}; rho={rec['rho_w']}; W={rec['W']}; "
          f"j={rec.get('j')}; full (J)={rec.get('J')}")
    print("LITERAL REJECTION COVERAGE (outside census): Delta<0 and Delta|W=1; "
          "full (J) rejects=1; Delta>0 and Delta|W=0; no cycle hit")
    ob = Obligations()
    tuple_obligations(rec, ob)
    ob.report(checker, "fixed literal (J) rejection, outside census counts")


def check_witness(checker):
    """The all-positive witness rejecting the proposed size bound."""
    rec = evaluate(1, 3, 3, 2, 5, 3, 0, 1)
    DC = rec["D"][0]
    ok = rec["D"] == (13, 5, 13) and (rec["m"], rec["K"], rec["A"]) == (3, 9, 17)
    ok = ok and (rec["rho_v"], rec["D_v"], rec["W"]) == (11369, 1631, 146166)
    ok = ok and (rec["Delta"], rec["rho_w"]) == (111389, 42299)
    ok = ok and DC * rec["rho_w"] == rec["Delta"] + 3 * rec["W"] == 549887
    checker.check("witness: conductors (13,5,13), m=3, K=9, A=17, W=146166, Delta=111389, rho=42299", ok)
    checker.check(
        "witness rejects the proposed bound: 0 < Delta < |W|, Delta divides neither W nor rho",
        0 < rec["Delta"] < abs(rec["W"]) and not rec["W_div"] and not rec["rho_div"],
    )


def depth_excludes(k, h, run, W, Delta, depth):
    """Under Delta | W the integer V = 2^{k+h} - 2^k + 3^{run k} W/Delta has
    v_2(V) = depth, so 2^depth <= |V|. True when that size is unreachable:
    (2^{k+h} - 2^k) Delta + 3^{run k} |W| < 2^depth Delta, all integers."""
    return (2 ** (k + h) - 2**k) * Delta + 3 ** (run * k) * abs(W) < 2**depth * Delta


def check_large_m_witnesses(checker):
    """Members with m >= 92 in the joint size window, each excluded by one depth."""
    expected = {
        (1, 5, 1643, 221, 74, 311, 103, 4): (109, 1824, 2891, "+-+", True, False, 1),
        (3, 2, 130, 770, 1312, 51, 0, 92): (94, 1718, 2723, "++-", False, True, 3),
    }
    for tup, (m, K, A, pattern, first, second, valuation) in expected.items():
        rec = evaluate(*tup)
        stop_on_candidate(rec)
        k, h, k1, h1, k2, h2, s, t = tup
        Delta, W, Wsecond = rec["Delta"], rec["W"], rec["Wsecond"]
        ok = (rec["m"], rec["K"], rec["A"], rec["pattern"]) == (m, K, A, pattern)
        ok = ok and 0 < Delta <= min(abs(W), abs(Wsecond)) and not rec["W_div"]
        ok = ok and depth_excludes(k, h, t, W, Delta, k1) == first
        ok = ok and depth_excludes(k, h, s, Wsecond, Delta, k2) == second
        checker.check(
            f"large-m witness {tup}: m={m}, Delta <= min(|W|,|W2nd|); depth k' excludes "
            f"Delta | W: {first}, depth k'' excludes: {second}",
            ok,
        )
        checker.check(
            f"large-m witness {tup}: both W valuations are {valuation}; both sharper windows hold",
            W != 0 and Wsecond != 0 and v2(W) == v2(Wsecond) == valuation
            and Delta * 2**valuation <= min(abs(W), abs(Wsecond)),
        )
        checker.check(
            f"large-m witness {tup}: the same depth still excludes after the width substitution",
            width_relaxed_conditions(rec) == (True, not first, not second),
        )
        ob = Obligations()
        tuple_obligations(rec, ob)
        ob.report(checker, f"fixed large-m tuple {tup}, outside census counts")


def width_relaxed_conditions(rec, R=None):
    """The three integer inequalities using P/R in place of Delta.

    P = 2^A, default R = 1024 K^14, B0 = 2^{k+h} - 2^k. At a positive cell,
    Delta > P/R makes these weaker than the joint window and two depth
    magnitude conditions. No divisibility or nonvanishing is inferred.
    R = 2 is justified only in the far regime P > 2 * 3^K.
    """
    k, h, k1, _, k2, _, s, t = rec["tuple"]
    P = 2 ** rec["A"]
    R = 1024 * rec["K"]**14 if R is None else R
    B0 = 2 ** (k + h) - 2**k
    W, Wsecond = abs(rec["W"]), abs(rec["Wsecond"])
    return (
        P <= R * min(W, Wsecond),
        2**k1 * P <= B0 * P + R * 3 ** (t * k) * W,
        2**k2 * P <= B0 * P + R * 3 ** (s * k) * Wsecond,
    )


def check_width_relaxation_controls(checker):
    """Fixed survivors of the weaker system; neither survives the actual window."""
    expected = {
        (1, 1, 2, 1, 66, 2, 45, 45): (92, 158, 251),
        (1, 1, 1, 3, 106, 2, 70, 70): (142, 247, 392),
    }
    for tup, dimensions in expected.items():
        rec = evaluate(*tup)
        stop_on_candidate(rec)
        P, R = 2 ** rec["A"], 1024 * rec["K"]**14
        tests = width_relaxed_conditions(rec)
        checker.check(
            f"width-relaxation control {tup}: (m,K,A)={dimensions}, distinct defects, 3^K < 2^A < 2*3^K",
            (rec["m"], rec["K"], rec["A"]) == dimensions
            and tup[2:4] != tup[4:6] and 3 ** rec["K"] < P < 2 * 3 ** rec["K"],
        )
        checker.check(
            f"width-relaxation control {tup}: all three weaker inequalities hold",
            all(tests) and P < R * rec["Delta"],
        )
        checker.check(
            f"width-relaxation control {tup}: actual Delta > |W|, no W-divisibility or cycle hit",
            rec["Delta"] > abs(rec["W"]) > 0 and not rec["W_div"] and not rec["rho_div"],
        )
        print(f"WIDTH-RELAXATION CONTROL (outside census): tuple={tup}; "
              f"(m,K,A)={dimensions}; (window, first depth, second depth)={tests}; "
              "actual-Delta window fails; no W-divisible conditional instance")
        ob = Obligations()
        tuple_obligations(rec, ob)
        ob.report(checker, f"fixed width-relaxation tuple {tup}, outside census counts")

    tup = (1, 1, 2, 1, 66, 3, 45, 45)
    rec = evaluate(*tup)
    stop_on_candidate(rec)
    P = 2 ** rec["A"]
    far_tests = width_relaxed_conditions(rec, R=2)
    checker.check(
        "far-regime control: (m,K,A)=(92,158,252), Delta > 2^{A-1}",
        (rec["m"], rec["K"], rec["A"]) == (92, 158, 252)
        and P > 2 * 3 ** rec["K"] and 2 * rec["Delta"] > P,
    )
    checker.check(
        "far-regime control: width relaxation survives, R=2 window fails",
        all(width_relaxed_conditions(rec)) and not far_tests[0]
        and rec["Delta"] > abs(rec["W"]) > 0 and not rec["W_div"] and not rec["rho_div"],
    )
    print(f"FAR-REGIME CONTROL (outside census): tuple={tup}; "
          f"R=2 (window, first depth, second depth)={far_tests}; "
          "no W-divisible conditional instance")
    ob = Obligations()
    tuple_obligations(rec, ob)
    ob.report(checker, "fixed far-regime tuple, outside census counts")


# ----------------------------------------------------------------- one tuple

def show_tuple(checker, raw):
    norm, offset = normalize(*raw)
    raw_word, rec = family_word(*raw), evaluate(*norm)
    stop_on_candidate(evaluate(*raw))
    stop_on_candidate(rec, raw)
    print(f"raw tuple (k,h,k',h',k'',h'',s,t) = {raw}; normalized {norm}, offset {offset}")
    print(f"raw word {raw_word}")
    print(f"word {rec['word']}  m={rec['m']} K={rec['K']} A={rec['A']}")
    print(f"conductors D(C),D(C'),D(C'') = {rec['D']}  pattern ({rec['pattern']})  r_C = {rec['rC']}")
    print(f"rho(v)={rec['rho_v']} D(v)={rec['D_v']} W={rec['W']} W(C,C')={rec['W1']} W(C,C'')={rec['W2']}")
    print(f"W sign={sign(rec['W'])}; v_2(W)={v2(rec['W']) if rec['W'] else 'zero category (no valuation)'}")
    print(f"Delta={rec['Delta']} rho(w)={rec['rho_w']}  class: {rec['class']}")
    k, t = norm[0], norm[7]
    print(f"transfer: D(C) rho(w) = {rec['D'][0] * rec['rho_w']} = "
          f"r_C Delta + 3^(tk) W = {rec['rC'] * rec['Delta']} + {3 ** (t * k) * rec['W']}")
    print(f"Delta | W: {rec['W_div']}  Delta | rho(w): {rec['rho_div']}  "
          f"j={rec.get('j')} (J)={rec.get('J')} V={rec.get('V')}")
    if rec["W_div"]:
        total = rec["J_numerator_scaled"] // rec["Delta"]
        print(f"full (J): numerator={total}; D(C)={rec['D'][0]}; "
              f"residue modulo |D(C)|={total % abs(rec['D'][0])}")
    if rec["rho_div"]:
        x = rec["rho_w"] // rec["Delta"]
        ok, trace = orbit_trace(x, rec["word"])
        print(f"exact quotient={x}; signed-integer orbit returns={ok}; "
              f"(index,x_i,e_i,3*x_i+1,actual v_2,x_(i+1))={trace}")
    print(f"Delta > |W|: {rec['Delta'] > abs(rec['W'])}  second reading W={rec['Wsecond']}")
    if rec["Delta"] > 0:
        print("WIDTH RELAXATION using 2^A/(1024 K^14), not a divisibility test: "
              f"(window, first depth, second depth)={width_relaxed_conditions(rec)}")
        if 2 ** rec["A"] > 2 * 3 ** rec["K"]:
            print("FAR REGIME using Delta > 2^{A-1}: "
                  f"(window, first depth, second depth)={width_relaxed_conditions(rec, R=2)}")
    if rec["pattern"] == "+++" and rec["Delta"] <= abs(rec["W"]):
        print("proposed all-positive bound Delta > |W| is rejected here: expected data, not a failed identity")
    ob = Obligations()
    normalization_obligations(raw, norm, offset, ob)
    tuple_obligations(rec, ob)
    ob.report(checker, "tuple")
    checker.check("no exact positive integer quotient rho(w)/Delta at Delta > 0",
                  rec["Delta"] < 0 or not rec["rho_div"])


def main():
    parser = evidence_parser(
        "Two-defect circuit words: exact finite harness for the composite transfer."
    )
    parser.add_argument(
        "--tuple", nargs=8, type=int, metavar=("K", "H", "K1", "H1", "K2", "H2", "S", "T"),
        help="print and check the full literal record of one family member",
    )
    args = parser.parse_args()
    checker = Checker()
    try:
        if args.tuple:
            if not in_family(*args.tuple):
                parser.error("the tuple is not a member of the two-defect family")
            show_tuple(checker, tuple(args.tuple))
        else:
            box = QUICK_BOX if args.quick else FULL_BOX
            census(checker, box, EXPECTED_QUICK if args.quick else EXPECTED_FULL)
            check_controls(checker)
            check_witness(checker)
            check_large_m_witnesses(checker)
            check_width_relaxation_controls(checker)
            check_uniform_width(checker)
            check_bounded_defects(checker)
            check_integral_cycles(checker)
    except CandidateFound as error:
        checker.check("no exact positive integer quotient rho(w)/Delta at Delta > 0", False, str(error))
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
