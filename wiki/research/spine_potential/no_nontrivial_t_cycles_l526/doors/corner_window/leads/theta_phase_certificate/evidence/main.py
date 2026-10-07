#!/usr/bin/env python3
"""Evidence for the theta_phase_certificate lead (Tier 0).

Proposed tracked home:
  wiki/research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/
    leads/theta_phase_certificate/evidence/main.py

Self-contained: no imports outside the standard library, no repository imports,
no committed inputs.  The six certificate parts below are recomputed here from
their definitions and printed; the dual phase sign, the tight bound 0.955733...,
the 1,729/1,730, 3,091/3,092 and 0.4588 thresholds, the maximum-overlap counts,
the mean 6.44 and the 4,000-frequency table are not.  Exits 0 only if all six
parts pass.

  (i)   rebuild the 57-state alphabet from BOTH presentations and check all 356
        site occurrences agree;
  (ii)  certify the least cyclic gap and that the 57 gaps sum to P;
  (iii) run the 1,653 pair-prefix queries; report zero candidates and the least
        positive pin with pairwise-nonadjacent realizing sites;
  (iv)  close the exact rational aggregate at s = 1/2 AND at s = 9/20 with the
        trivial support bound and no overlap bound;
  (v)   discriminating planted-hit control + exhaustive inhabited-twin control;
  (vi)  normal-form inclusion against a locally rebuilt (7,5) census, with a
        mutation control.
"""

from __future__ import annotations

import math
from bisect import bisect_left, bisect_right
from fractions import Fraction
from itertools import combinations, combinations_with_replacement

CF = (1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1)
P = 44_835_377_399
W = 203_490
DIM = 46
FAILURES: list[str] = []


def check(label: str, ok: bool, detail: str = "") -> None:
    if not ok:
        FAILURES.append(label)
    print(f"[{'PASS' if ok else 'FAIL'}] {label}" + (f" :: {detail}" if detail else ""))


def convergents() -> list[tuple[int, int]]:
    out, pm2, pm1, qm2, qm1 = [], 0, 1, 1, 0
    for a in CF:
        p, q = a * pm1 + pm2, a * qm1 + qm2
        out.append((p, q))
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
    return out


def standard_word(n: int) -> tuple[int, ...]:
    old, cur = (1,), (2,)
    for k in range(2, n + 1):
        old, cur = cur, cur * CF[k] + old
    return cur


def cyclic_window(sorted_values: list[int], start: int, length: int) -> list[int]:
    """Values of sorted_values inside start + {1,...,length} modulo P."""
    lo, hi = (start + 1) % P, (start + length) % P
    if lo <= hi:
        return sorted_values[bisect_left(sorted_values, lo):bisect_right(sorted_values, hi)]
    return (sorted_values[bisect_left(sorted_values, lo):]
            + sorted_values[:bisect_right(sorted_values, hi)])


def carry(exps: tuple[int, ...]) -> int:
    k = len(exps)
    return sum(3 ** (k - 1 - j) * 2 ** q for j, q in enumerate(exps))


# ---------------------------------------------------------------- (i) alphabet
conv = convergents()
p_j, q_j = conv[7]
p_r, q_r = conv[5]
word = standard_word(7)
heights = [0]
for letter in word:
    heights.append(heights[-1] + letter)

check("(j,r)=(7,5): (p_7,q_7)=(485,306), (p_5,q_5)=(65,41)",
      (p_j, q_j, p_r, q_r) == (485, 306, 65, 41), f"{(p_j, q_j, p_r, q_r)}")
check("standard word w_7 has length q_7 and weight p_7",
      (len(word), sum(word)) == (q_j, p_j), f"{(len(word), sum(word))}")
check("W = q_8 * q_7 = 203,490", conv[8][1] * q_j == W, f"{conv[8][1]}*{q_j}")
check("P divides 2^65 - 3^41", (2 ** p_r - 3 ** q_r) % P == 0)

d_j = 2 ** p_j - 3 ** q_j
check("gcd(d_7, P) = 1", math.gcd(d_j, P) == 1)
inv_dj, inv2 = pow(d_j, -1, P), pow(2, -1, P)

sites: dict[tuple[int, int], list[int]] = {}
alphabet: dict[tuple[int, int], int] = {}
occurrences = disagreements = 0
for s in range(1, q_j):
    z = q_r * heights[s] - p_r * s
    term = pow(3, q_j - 1 - s, P) * pow(2, heights[s], P) % P
    entries = []
    if word[s - 1] >= 2:
        entries.append(((z, -1), (-term * inv2 * inv_dj) % P))
    if word[s] >= 2:
        entries.append(((z, +1), (term * inv_dj) % P))
    for key, residue in entries:
        occurrences += 1
        if key in alphabet and alphabet[key] != residue:
            disagreements += 1
        alphabet.setdefault(key, residue)
        sites.setdefault(key, []).append(s)

check("356 site occurrences scanned", occurrences == 356, f"{occurrences}")
check("every repeated (z,sign) key carries the same residue",
      disagreements == 0, f"{disagreements} disagreements")
check("|Sigma| = 57 with 57 distinct residues",
      len(alphabet) == 57 == len(set(alphabet.values())), f"{len(alphabet)}")
check("z-ranges are exactly -22..6 (plus) and -4..23 (minus)",
      sorted(z for z, sg in alphabet if sg == 1) == list(range(-22, 7))
      and sorted(z for z, sg in alphabet if sg == -1) == list(range(-4, 24)))

# second presentation: b_{(z,+)} = beta G^z, b_{(z,-)} = -beta G^z / 2
u = pow(q_r, -1, p_r)
v = (q_r * u - 1) // p_r
check("Bezout 41u - 65v = 1", q_r * u - p_r * v == 1, f"u={u}, v={v}")
G = pow(2, u, P) * pow(3, -v, P) % P
delta = q_r * p_j - p_r * q_j
check("d_7 * 3^-306 == G^delta - 1 (mod P) with delta = -5",
      delta == -5 and d_j * pow(3, -q_j, P) % P == (pow(G, delta, P) - 1) % P)
beta = pow(3, -1, P) * pow((pow(G, delta, P) - 1) % P, -1, P) % P
generated = {(z, 1): beta * pow(G, z, P) % P for z in range(-22, 7)}
generated.update({(z, -1): (-beta * pow(G, z, P) * inv2) % P for z in range(-4, 24)})
check("the generator presentation reproduces all 57 direct residues",
      generated == alphabet,
      f"{sum(1 for k in alphabet if generated.get(k) != alphabet[k])} mismatches")

# ---------------------------------------------------------------- (ii) spacing
ordered = sorted(alphabet.values())
gaps = [(ordered[(i + 1) % 57] - ordered[i]) % P for i in range(57)]
check("least cyclic gap = 20,073,029 > W", min(gaps) == 20_073_029 > W,
      f"{min(gaps)} vs W={W}")
check("the 57 cyclic gaps sum to P", sum(gaps) == P, f"{sum(gaps)}")
OVERLAP_BOUND = math.comb(57 + 1, 2)
check("uniform overlap bound C(58,2) = 1653", OVERLAP_BOUND == 1653)

# -------------------------------------------------------- (iii) literal phase
rho, height = 0, 0
for letter in word:
    rho = (3 * rho + pow(2, height, P)) % P
    height += letter
base = rho * inv_dj % P
check("normalized baseline b_0 = 33,002,611,711", base == 33_002_611_711, f"{base}")

keys = sorted(alphabet)


def prefix_scan(phase: int) -> tuple[int, int]:
    """(candidate count, least positive pin) over all 1653 first-two multisets."""
    candidates = 0
    least = None
    for i, first in enumerate(keys):
        for second in keys[i:]:
            start = (phase - base - alphabet[first] - alphabet[second]) % P
            candidates += len(cyclic_window(ordered, start, W))
            idx = bisect_left(ordered, start)
            pin = (ordered[idx % 57] - start) % P
            if pin and (least is None or pin < least):
                least = pin
    return candidates, least


queries = sum(1 for i, _ in enumerate(keys) for _ in keys[i:])
check("exactly 1653 pair-prefix queries", queries == 1653, f"{queries}")
literal_candidates, least_pin = prefix_scan(0)
check("zero candidate third states at the literal phase => N(0) = 0",
      literal_candidates == 0, f"{literal_candidates}")
check("least positive relaxed pin = 2,147,978 > W", least_pin == 2_147_978 > W,
      f"{least_pin}")

# the least pin must be an ACTUAL source pin: exhibit nonadjacent sites
least_states = next(
    (a, b, c) for a, b, c in combinations_with_replacement(keys, 3)
    if (base + alphabet[a] + alphabet[b] + alphabet[c]) % P == least_pin)
realization = next(
    (t for t in (tuple(sorted((x, y, z))) for x in sites[least_states[0]]
                 for y in sites[least_states[1]] for z in sites[least_states[2]])
     if len(set(t)) == 3 and all(n - m >= 2 for m, n in zip(t, t[1:]))), None)
check("the least pin has pairwise-nonadjacent realizing sites (2,24,253)",
      realization == (2, 24, 253), f"states {least_states}, sites {realization}")

# ------------------------------------------------------- (iv) rational closure
def aggregate(x: Fraction, unit_mass: int, support: int) -> Fraction:
    """Exact upper bound for Q given e^{-pi/s^2} < x and N(0) = 0."""
    theta_hi = 1 + 2 * x / (1 - x)
    return unit_mass * x + support * (theta_hi ** DIM - 1 - 2 * DIM * x)


SUPPORT = math.comb(57 + 2, 3)
check("census-free support bound C(59,3) = 32,509", SUPPORT == 32_509)

# s = 1/2: pi > 3 and a 21-term positive Taylor sum give e^{-4pi} < 1/160000
e12 = sum(Fraction(12 ** k, math.factorial(k)) for k in range(21))
check("21-term Taylor lower bound gives e^12 > 160,000", e12 > 160_000,
      f"{float(e12):.4f}")
q_half = aggregate(Fraction(1, 160_000), 2 * DIM * OVERLAP_BOUND, SUPPORT)
check("s = 1/2 with the overlap bound: Q < 1", q_half < 1, f"{float(q_half):.18f}")

# s = 9/20: pi > 157/50 gives pi/s^2 > 1256/81; the trivial support bound alone
# closes, with NO overlap bound.  This is why the overlap lemma is unnecessary.
expo = Fraction(157, 50) * Fraction(400, 81)
partial = Fraction(0)
term = Fraction(1)
for k in range(200):
    if k:
        term = term * expo / k
    partial += term
check("pi/s^2 > 1256/81 at s = 9/20 and e^{1256/81} > 92*32509",
      expo == Fraction(1256, 81) and partial > 2 * DIM * SUPPORT,
      f"{float(partial):.6e} > {2 * DIM * SUPPORT}")
q_low = aggregate(1 / partial, 2 * DIM * SUPPORT, SUPPORT)
check("s = 9/20 with the TRIVIAL support bound and no overlap bound: Q < 1",
      q_low < 1, f"{float(q_low):.12f}")

# ------------------------------------------------------------- (v) controls
planted_candidates, _ = prefix_scan(least_pin - 1)
check("planted-hit control DISCRIMINATES: 0 candidates at the literal phase, "
      f"{planted_candidates} at the planted phase t = {least_pin - 1}",
      literal_candidates == 0 < planted_candidates,
      f"{literal_candidates} vs {planted_candidates}")

twin_mod = abs(2 ** 11 - 3 ** 7)
twin_coef = (-pow(2 ** 5, -1, twin_mod) * 3 ** 4) % twin_mod
twin_hits = [(sq, tq) for sq in combinations(range(5), 3)
             for tq in combinations(range(6), 4)
             if (twin_coef * carry(sq) - carry(tq)) % twin_mod == 0]
check("inhabited twin (K,A)=(7,11): modulus 139, coefficient 80, and exactly 3 "
      "zero-difference pairs over all 150 candidates, so its Q >= 3",
      (twin_mod, twin_coef, len(twin_hits)) == (139, 80, 3),
      f"{(twin_mod, twin_coef, len(twin_hits))}: {twin_hits}")

# ------------------------------------------------------- (vi) normal-form check
def census_pins() -> dict[tuple, int]:
    """Rebuild the (7,5) admissible-triple census locally: signed-state multisets
    of size 3 over pairwise-nonadjacent sites."""
    options: list[list[tuple[int, int]]] = [[] for _ in range(q_j)]
    for s in range(1, q_j):
        z = q_r * heights[s] - p_r * s
        if word[s - 1] >= 2:
            options[s].append((z, -1))
        if word[s] >= 2:
            options[s].append((z, +1))
    prefix: set = set()
    prefix_at = [frozenset()] * (q_j + 1)
    pairs: set = set()
    pairs_at = [frozenset()] * (q_j + 1)
    triples: set = set()
    for s in range(1, q_j):
        if s - 2 >= 1:
            for pair in pairs_at[s - 2]:
                for st in options[s]:
                    triples.add(tuple(sorted(pair + (st,))))
            for a in prefix_at[s - 2]:
                for st in options[s]:
                    pairs.add(tuple(sorted((a, st))))
        pairs_at[s] = frozenset(pairs)
        prefix |= set(options[s])
        prefix_at[s] = frozenset(prefix)
    return {t: (base + sum(alphabet[st] for st in t)) % P for t in sorted(triples)}


pins = census_pins()
check("the locally rebuilt (7,5) census has 32,444 admissible configurations",
      len(pins) == 32_444, f"{len(pins)}")
support = sorted(set(pins.values()))
check("it reduces to 31,939 distinct source residues mod P",
      len(support) == 31_939, f"{len(support)}")
check("every census pin lies in the 57-state normal form b_0 + b+b+b",
      all(len(t) == 3 and all(st in alphabet for st in t) for t in pins),
      "shape check")
relaxed = {(base + alphabet[a] + alphabet[b] + alphabet[c]) % P
           for a, b, c in combinations_with_replacement(keys, 3)}
check("the census support sits inside the unrestricted 3-multiset sumset",
      set(support) <= relaxed, f"{len(set(support) - relaxed)} outside")
check("the actual literal-phase overlap is 0 and the least pin is an actual "
      "source residue", cyclic_window(support, 0, W) == [] and least_pin in relaxed
      and least_pin in set(support), "both")
check("no relaxed pin is 0 or lands in {1..W} (the zero-difference case)",
      0 not in relaxed and not any(1 <= r <= W for r in relaxed))

mutated = dict(alphabet)
victim = keys[0]
mutated[victim] = (mutated[victim] + 1) % P
detected = sum(1 for t, pin in pins.items()
               if (base + sum(mutated[st] for st in t)) % P != pin)
check("mutation control: a one-unit change to a single state residue is detected",
      detected > 0, f"{detected} mismatches raised")

print()
print(f"TOTAL: {len(FAILURES)} FAILURES")
for f in FAILURES:
    print("  FAILED:", f)
raise SystemExit(1 if FAILURES else 0)
