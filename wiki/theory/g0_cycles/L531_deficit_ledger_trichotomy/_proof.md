---
name: theory/g0_cycles/L531_deficit_ledger_trichotomy/_proof
title: 'L531: proofs and derivations'
desc: |
  The complete derivations behind L531: the D1 block form of the
  carry sum, Lemma T and the survivor trichotomy, the realized
  all-survive certificates at p = 7, p = 13, and the corner prime
  17218217, the flicker family's closed forms and the emptiness of
  its all-survive branch, the exact deficit arithmetic, the
  quadratic envelope, and the crossover model with its declared
  calibration and honesty riders.
tags: []
sources: []
created: 2026-07-24T11:38:46Z
updated: 2026-10-07T20:13:12Z
---

# L531: proofs and derivations

***

The complete derivations behind L531: the block form of the carry
sum, LEMMA T and the survivor trichotomy, the realized branch
certificates at p = 7, p = 13, and the corner prime 17218217, the
emptiness of the flicker family's all-survive branch, the exact
deficit arithmetic, the quadratic envelope, and the crossover model
with its declared calibration. Everything here is re-derived from the
definitions; the evidence leg re-verifies every number from scratch.

## 1. Setting

T-map (shortcut Collatz) cycle words: K odd steps with halving
exponents a_1..a_K >= 1, sum A, cell (K, A), Delta = 2^A - 3^K > 0.
Reading the word from any cycle element x gives x·Delta = S(w) with
the carry sum

    S(w) = sum_{i=0}^{K-1} 3^{K-1-i} 2^{c_i},   c_0 = 0,
    c_i = a_1 + ... + a_i,

so every prime p | Delta demands p | S(w) of every realizable word at
the cell — the determinant ledger. The block count (rung, stratum) of
a word is m = #{i : a_i >= 2}. The threshold and floor constants
T = 3^K/Delta and F = (3^K - 2^K)/Delta and the strip closure between
them are [[theory/g0_cycles/L371_t_equals_f/_index|L371]]'s; nothing from
that package is restated here.

**Block form.** Write a rung-m word as m blocks: block b consists of
k_b >= 1 letters, all of exponent 1 except the last, which carries
exponent 1 + l_b with l_b >= 1 (so K = sum k_b, A = K + sum l_b, and
the block count is m). Within a block the partial sums step by 1, so
the block's letters contribute a geometric run: with
K_{>b} = sum_{b' > b} k_{b'} and A_{<b} = sum_{b' < b} (k_{b'} + l_{b'}),

    sum_{i in block b} 3^{K-1-i} 2^{c_i}
      = 2^{A_{<b}} 3^{K_{>b}} (3^{k_b} - 2^{k_b}),

summing the geometric series sum_{j<k} 3^{k-1-j} 2^j = 3^k - 2^k.
Hence the **D1 block identity**

    S(w) = sum_{b=1}^{m} 3^{K_{>b}} 2^{A_{<b}} (3^{k_b} - 2^{k_b}).

(The last separator l_m never appears in any A_{<b}: S is independent
of the final letter's exponent. The evidence leg checks the identity
letter-for-letter on hundreds of random skeletons, exactly and mod p.)

## 2. LEMMA T (two-block translate rigidity)

**Lemma T.** Fix a cell (K, A), an m-block skeleton
(k_1..k_m; l_1..l_m), and indices i < j. Let w_s be the family with
k_i = a + s and k_j = b - s, everything else fixed (valid while both
stay >= 1). Then there are s-free explicit rationals C0, C1 with

    S(w_s) = C0 + C1 · (2/3)^s    exactly, for every valid s.

*Proof.* Track each D1 term under the transfer, which moves s letters
from block j to block i and conserves K, A, and the block count:

- b < i: K_{>b} and A_{<b} both contain the transfer pair's totals,
  which the transfer conserves — the term is s-free.
- b = i: A_{<i} is s-free and K_{>i} = C - s, so the term is
  3^{C-s} 2^{A_{<i}} (3^{a+s} - 2^{a+s})
  = 3^{C+a} 2^{A_{<i}} - 3^{C} 2^{A_{<i}+a} (2/3)^s — an s-free part
  plus a (2/3)^s multiple.
- i < b < j: K_{>b} = C' - s and A_{<b} = C'' + s, so the term scales
  exactly by (2/3)^s.
- b = j: K_{>j} is s-free and A_{<j} = A_0 + s, so the term is
  3^{K_{>j}} 2^{A_0+s} (3^{b-s} - 2^{b-s})
  = 3^{K_{>j}+b} 2^{A_0} (2/3)^s - 3^{K_{>j}} 2^{A_0+b} — a (2/3)^s
  multiple plus an s-free part.
- b > j: both prefix and suffix contain the pair's conserved totals —
  s-free.

Collecting the two groups gives the claimed form. For the adjacent
pair (i, i+1) the (2/3)^s coefficient collapses to the closed form

    C1 = 3^{K_{>i}} 2^{A_{<i} + k_i} (2^{l_i} - 1)

(K_{>i} and k_i read at s = 0), which for the pair (1, 2) is
3^{K - k_1} 2^{k_1} (2^{l_1} - 1), the form section 4's
constructions use. QED.

**Corollary (survivor trichotomy).** For any prime p | Delta with
p not in {2, 3}, the mod-p survivor set {s : p | S(w_s)} of any
two-block translate family is **empty**, **everything**, or **exactly
one class** s == s* (mod ord_p(2/3)).

*Proof.* Let tau = 2·3^{-1} mod p. Then S(w_s) == C0 + C1·tau^s
(mod p). tau == 1 is impossible (it would force p | 2 - 3 = -1). If
C1 == 0: the set is everything (C0 == 0) or empty (C0 != 0). If
C1 != 0: survivors solve tau^s == -C0/C1, which has no solution when
-C0/C1 lies outside <tau> and exactly the class
s == s* (mod ord_p(tau)) when it lies inside. QED.

**The pricing consequence, stated honestly.** The per-family kill
fraction 1 - 1/ord_p(2/3) holds ONLY in the one-class branch. A
census law pricing every family at that fraction is false: the
all-survive branch (C0 == C1 == 0 mod p) is realized in nature —
section 3 exhibits it at a tiny natural cell and section 4 constructs
it at both corner cells, at the ledger primes themselves, at an
in-generation-1 rung. Any deficit accounting built on this claim must
price the trichotomy, not the compression.

## 3. The realized all-survive branch at p = 7

Cell (6, 12), Delta = 4096 - 729 = 3367 = 7·13·37. Skeleton
ks = (1, 5), ls = (3, 3); transfer pair (1, 2). The five translates
(k_1, k_2) = (1+s, 5-s), s = 0..4, have exact carry sums

    3619, 2485, 1729, 1225, 889   — all divisible by 7,

with w_0 = (4, 1, 1, 1, 1, 4) and S(w_0) = 3619 = 7·11·47. The
claimed-by-compression kill fraction at p = 7 would be
1 - 1/ord_7(2/3) = 5/6; the actual kill fraction of this family is 0.
(The evidence leg also runs a random small-cell scan: all three
branches occur in nature, and no (family, prime) pair violates the
trichotomy.)

## 4. The realized all-survive branch at the corner cells

**Construction recipe.** At a cell (K, A), prime p | Delta, rung m:
take m blocks with the transfer pair adjacent in slots 1, 2. Set the
separator after block 1 to l_1 = ord_p(2): by the adjacent closed
form C1 = 3^{K-k_1} 2^{k_1} (2^{l_1} - 1) == 0 (mod p), the family is
constant mod p. The s-free value is then S == X + 2^{l_2}·Z (mod p),
where l_2 (the separator after block 2) enters every later term
through A_{<b} and X, Z collect the rest; one discrete log
2^{l_2} == -X/Z in <2> forces C0 == 0 (when Z == 0 the constraint is
X == 0; when -X/Z lies outside <2> — index (p-1)/ord_p(2) — the
filler blocks are re-randomized and the dlog retried). The last block
and last separator absorb K and A - K, so every family member is a
legal rung-m word at the exact cell.

**At p = 13 on the level-47 corner cell.** 13 | Delta_47 at
(q_47, p_47) = (1752190149218482586763461, 2777155680644301964114340)
(one modexp: 2^{p_47} == 3^{q_47} mod 13). ord_13(2) = 12, so
l_1 = 12; <2> = F_13^*, so the dlog always lands. The evidence leg
constructs a 93-block family with a million-plus translates,
verifies C0 == C1 == 0 by exact fit at s = 0, 1, and samples members
across the range — every sampled S == 0 (mod 13); by Lemma T the
whole family survives. The compression's claimed kill fraction
1 - 1/ord_13(2/3) = 3/4; actual 0.

**At the corner prime 17218217 on the level-43 corner cell.**
p = 17218217 is prime, divides Delta_43 at
(q_43, p_43) = (205632218873398596256, 325919355854421968365) with
common residue 2^{p_43} == 3^{q_43} == 5853653 (mod p);
p - 1 = 2^3·53·40609 with 40609 prime; ord_p(2) = 40609 and 2/3 is a
primitive root (ord_p(2/3) = p - 1). Here l_1 = 40609 and the dlog
target must land in <2>, a subgroup of index 424 — a few hundred
filler retries. The evidence leg constructs the family fresh at rung
93 (in generation 1), verifies C0 == C1 == 0, samples a
million-member family to zero residues throughout, and runs the
perturbation control: bumping l_1 to 40610 breaks the degeneracy
(nonzero residues), so the construction is not an evaluator artifact.
The compression's claimed kill fraction here is
1 - 1/(p-1) ~ 1 - 2^{-24.04}; actual 0.

## 5. The flicker family: one-class, empty, and provably-no-all-survive

The **flicker family** at stratum f on a cell (K, A) is the
(f+1)-block skeleton

    ks = (s, 2, 2, .., 2, K - s - 2(f-1)),   ls = (1, 1, .., 1, A-K-f)

(translate parameter s in the first block against the last). Its
Lemma-T constants have the closed form

    C0 = gamma_f = 3^K - 2^{K+f},
    C1 = alpha_f = 3^{K+2} (1 - (8/9)^f),

verified letter-exactly at small cells by the evidence leg. At the
corner prime p = 17218217 on the level-43 corner cell:

- **One-class branch (generic strata).** alpha_f != 0 (mod p) unless
  ord_p(8/9) | f, and 2/3 is a primitive root, so the survivor class
  s*(f) = dlog_{2/3}(-gamma_f/alpha_f) exists and is unique mod p - 1.
  The evidence leg computes s*(91) = 16607313 and s*(92) = 1216692 by
  baby-step giant-step — single classes out of 17,218,216
  consecutive translates.
- **Empty branch (degenerate strata).** ord_p(8/9) = 8609108 =
  (p-1)/2. At f == 0 (mod 8609108), alpha_f == 0 while
  gamma_f != 0 — the whole stratum dies: the empty branch, realized
  at the corner prime itself.
- **All-survive branch: provably empty at every stratum.** All-survive
  needs alpha_f == gamma_f == 0. alpha_f == 0 forces
  8609108 | f; since 40609 | 8609108, this forces 2^f == 1 (mod p),
  so gamma_f == 3^K - 2^K (mod p) — independent of f. One modular
  exponentiation gives 3^{q_43} - 2^{q_43} == 10992628 != 0 (mod p)
  (the same integer as the g = 0 strip-certificate residue on
  [[theory/g0_cycles/L371_t_equals_f/_index|L371]] — one number, two roles).
  So no stratum of the flicker family lies in the all-survive branch.

The counterexample families of section 4 are NOT flicker families:
the degenerate classification of the flicker family is correct and
coexists with realized all-survive families of other shapes at the
same prime and cell.

## 6. The deficit arithmetic

**The corner ladder.** The upper best approximations p_n/q_n of
log2 3 (continued-fraction convergents with 2^{p_n} > 3^{q_n}, plus
the semiconvergent fans between consecutive upper convergents). The
evidence leg re-derives the ladder from an exact rational enclosure
of log2 3 (2200 bits; the enclosure certifies every partial quotient
it emits, and the small upper convergents are additionally certified
by exact 2^p vs 3^q integer comparison). The level-43 convergent is
the corner cell (q_43, p_43) above; levels 45 and 47 as in section 4.

**The census and the deficit.** At rung m and cell (K, A), the
aligned m-block word census is

    #{words} = C(K-1, m-1) · C(A-K-1, m-1)

(choose the m block boundaries in the K letters and the m separator
weights in A - K; both are compositions into m positive parts), and
W(m) = log2 of the census at the rung-m corner cell. The word-side
determinant deficit is

    Def_word(m) = W(m) - sum_{known primes p | Delta_corner(m)} log2 p.

The only known prime of the rung-92 corner determinant Delta_43 is
17218217 (24.0374 bits); later corners carry known primes of their
own (9343 | Delta_45 on L371, 13 | Delta_47 in section 4), outside
generation 1. Exact big-integer binomials give

    W(92)  = 11279.7041 bits,      Def_word(92) = 11255.667 bits,
    W(93) - W(92) = 121.14 bits/rung  (generation 1: the corner cell
    is fixed, only m moves).

**The quadratic envelope.** Under the pinned ceiling model (next
paragraph) the rung-m corner denominator satisfies
log2 q_corner(m) = m·log2(log2 3) + O(log m), and for fixed m,
log2 C(q-1, m-1) = (m-1) log2 q - log2 (m-1)! + O(m^2/q); with
A - K = (log2 3 - 1)·K·(1 + o(1)) both binomial factors carry the
same leading term, so

    W(m) = 2·log2(log2 3)·m^2·(1 + o(1)) = 1.32890·m^2·(1 + o(1)),

the quadratic envelope (printed 1.3288 truncated elsewhere; the
evidence asserts the five-digit constant and the measured
W(500) = 332284.1 at the rung-500 corner, the index-209 convergent —
within 0.1 pct of the envelope). The envelope's status is a
calibrated-model law: it consumes the ceiling model's corner
selection, while each W(m) value itself is an exact census at its
cell.

## 7. The crossover model (calibrated, declared)

**The ceiling model.** corner(m) = the deepest ladder cell with
q <= ceiling(m), ceiling(m) = 1.4784·m·(log2 3)^m — the SdW band
shape with its constant pinned by calibration. Under it the level
43/45/47/49 corners enter at rungs 91, 102, 111, 120, and the reigns
m = 92..101 pass through the level-43 corner and its semiconvergent
fan cells (fan indices 1 and 3 at m = 99 and m = 101).

**The price curve.** The procurement (floor-verification) price of
rung m is modeled as

    LB(m) = $7000 · 2^{log2 T_corner(m) - 74}

— the banded 2x/bit calibration anchored at the certified $7K/2^74
edge. The threshold at the level-45 corner is
T = 3^K/Delta = 2.505629422e24 = 2^81.0514, so

    LB(102) = $7000·2^{7.0514} = $928,528 ~ 9.3x the $100K gate,

while LB(101) = $16.4K sits below it: **m* = 102 is the first rung
whose modeled floor price exceeds the gate**. Corner thresholds are
nondecreasing in m (verified per-rung 92..500), so the crossing is
permanent within the model.

**Honesty riders (binding).** (i) The price is a MODEL price, not a
bound: the calibration bounds cost growth from above, so no artifact
certifies a growth lower bound — the certified floor is the $7K
anchor alone, and the crossover survives as an economics estimate
needing a true per-bit factor >= 1.458 over the 7.05 bits from the
anchor to the level-45 threshold. (ii) Corner-window liveness past
the certified range and the ceiling constant are model inputs, not
theorems. (iii) The trichotomy weakens the ledger's pricing power in
principle: all-survive families exist in nature (sections 3-4), so
per-prime supply accounting must be per-family, not uniform.

## 8. How to verify

`evidence/main.py` re-verifies every clause from scratch: the ladder
from an exact enclosure, the ledger prime and its orders, the exact
binomial census values, the envelope constant and W(500), the entry
rungs and the crossover with per-rung threshold monotonicity, the D1
identity and Lemma T exactly on random skeletons, the trichotomy scan
with branch counts, the p = 7 family exactly, both corner-cell
all-survive constructions with perturbation controls, and the flicker
family's closed form, one-class strata, degenerate strata, and
all-survive emptiness. Runtime ~10 s in `--quick`, ~1 min full.
