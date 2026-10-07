---
name: theory/g2_divergence/c2/L164_level4_barrier_bracket/_proof
title: Proof of L164 (level-4 barrier bracket)
desc: |
  Proof of L164: the level-4 availability structure, the
  window-flow floor under the L58 schema (gamma = 321/500), the
  steered-witness ceiling via the left Perron certificate
  lam = 44769/50000 with the L432 modelhood lemma quoted as
  dependency input, the exact strict-rise comparison against the
  k = 2 ceiling, the bracket order, and the barrier consequences.
tags: []
sources: []
created: 2026-07-23T22:05:04Z
updated: 2026-10-07T20:02:51Z
---

# Proof of L164 (level-4 barrier bracket)

***

Throughout, T_eps (eps in {+1, -1}) are the shortcut maps
(n -> n/2 for even n, n -> (3n + eps)/2 folded to its odd successor
under the class dynamics below), (i)-(vii) is the level-k
congruence-counting class of L15 instantiated at k = 4 (residue
classes mod 3^4 = 81), R1 element models and counting exponents are
as in Definition R1 (L88), and gamma*_4 is the infimum of counting
exponents over R1 element models of (i)-(vii) at level 4 at a fixed
sign. All arithmetic below is exact; every computation named is
re-verified by `evidence/main.py` against the four pinned
certificates in `evidence/assets/`.

## 1. Availability structure at level 4

For a class a in Z/81 the odd-successor lifts are
lifts(a) = {b in Z/81 : 3b == 2a - eps (mod 81)}. Since 3b mod 81
ranges over multiples of 3, lifts(a) is nonempty iff 2a == eps
(mod 3), i.e. iff a == 2 eps (mod 3); there are exactly 27 such
AVAILABLE classes per sign. When nonempty, the solution set of
3b == 2a - eps (mod 81) is a single class mod 27, i.e. exactly 3
lifts spaced 27 apart; and since 2 is invertible mod 81, every
b in Z/81 is a lift of exactly one available a -- the 81 lift values
partition Z/81 into 27 triples. Even steps act on classes by
a -> 2a (mod 81). (All scans machine-checked, both signs.)

## 2. Floor: gamma*_4 >= 321/500 by windowed certificates

The floor instantiates the window-schedule schema (L58) at level 4.
A window-floor certificate consists of a window depth D = 78, a
weight vector c of 81 nonnegative integers positive on all units
mod 81, a retire policy R of 28 distinct cells (e, o) with
1 <= e + o <= D, a band [Blo, Bhi] = [2^65/3^18, 2^66/3^18] with
Bhi > 1 and every retire cell's size ratio 2^(e+o)/3^o inside the
band exactly, and a return ratio r with 1 < r <= Bhi.

The certified object is the windowed min-steering flow: phi(0, 0) = c
and, for cells of depth e + o >= 1,

F(e, o)[a] = phi(e-1, o)[2a mod 81] + min over b in lifts(a) of phi(e, o-1)[b],

where the even term is present only when e >= 1 and the odd term only
when o >= 1 and a is available; phi(e, o) = 0 at retire cells (their
F banks into the return total T) and phi = F elsewhere. The
certificate's verified content is the return inequality

T_a >= r c_a for every a with c_a > 0.

By the L58 schema this is sound for the floor: any R1 element model
of (i)-(vii) at level 4 whose counting exponent were below gamma
would, along the windowed schedule, return less than Bhi^gamma-scaled
mass through the retired band, contradicting T >= r c once
r^q >= Bhi^p for gamma = p/q; realization ceilings cap windowed
values (L58's consumption audit and interface note carry this
content; the old record named it Remark R-c), so the windowed flow
and the model exponent
bound the same quantity. Here gamma = 321/500 (lowest terms, on the
1/10000 grid: 500 divides 10000) and the exact integer comparison
r^500 >= Bhi^321 holds. Hence every R1 element model of (i)-(vii) at
level 4 has counting exponent at least 321/500, i.e.
gamma*_4 >= 321/500 = 0.6420.

Both signs carry their own certificate; the two certify the identical
gamma. (For calibration, the fixed-schedule level-4 value is L15's
certified 1093/2500 = 0.4372, the trivial-baseline entry of L58's
level-4 row; the staged window search improves it to 0.6420.)

## 3. Ceiling: gamma*_4 <= 1 + log2(44769/50000)

The ceiling instantiates the level-4 steered witness
([[theory/g2_divergence/c2/L432_level4_steered_witness/_index|L432]]). A
steered-ceiling certificate consists of a steering schedule sigma
assigning to each of the 27 available classes a one of its lifts
sigma(a) in lifts(a); a strictly positive integer vector v of length
81; a rational lam = 44769/50000; a root class (class 1) and integer
root size 5161302.

Let S be the 81 x 81 nonnegative steered transition matrix with
S[a][2a mod 81] += 1/2 (even edge) and, for available a,
S[a][sigma(a)] += 3/2 (steered odd edge). The certificate's verified
content, entrywise in exact arithmetic, is the left Perron law

(S^T v)[a] = (1/2) v[half(a)] + (3/2) * (sum of v[a'] over available
a' with sigma(a') = a) <= lam v[a],

with half(a) = 41a mod 81 (2 * 41 == 1 mod 81). A positive vector
with S^T v <= lam v entrywise gives rho(S) = rho(S^T) <= lam < 1.
Additionally: lam < 3/2 and the available-to-available odd edges
a -> sigma(a) are acyclic (no pure-odd divergence in the steered
automaton), and the cap inequalities root_size >= C0 and
root_size >= C0 / (1 - lam)^2 hold with C0 = sum(v) / v[root_class].

The steered-witness lemma (L432) -- the dependency input quoted here,
proved there -- states: a steering schedule on the available classes
mod 81 together with a positive Perron certificate (v, lam), lam < 1,
acyclic pure-odd part, and a root of size at least C0 / (1 - lam)^2
yields an R1 element model of (i)-(vii) at level 4, sign eps = -1,
with counting exponent at most 1 + log2(lam). The certificate above
satisfies every hypothesis, so gamma*_4 <= 1 + log2(44769/50000) at
eps = -1. The eps = +1 case follows by the L16 negation transport;
concretely the +1 certificate is the exact mirror of the -1 one
(sigma_+1(a) = -sigma_-1(-a) mod 81, v_+1(a) = v_-1(-a), same lam),
and its cap inequality is checked as corroboration -- the +1 leg's
modelhood rides the transport, not a native construction.

Decimal form: 1 + log2(44769/50000) < 8406/10000 is equivalent to the
integer inequality (2 * 44769)^10000 < 50000^10000 * 2^8406, which
holds; and (2 * 44769)^10000 >= 50000^10000 * 2^8405, so the grid
bound is tight -- 1 + log2(lam) lies in [0.8405, 0.8406).

## 4. Strict rise over the level-2 ceiling

At k = 2 the steered witness of L89 certifies
gamma*_2 <= log2(191/125). The level-4 floor of Section 2 strictly
exceeds it:

321/500 > log2(191/125) iff 2^(321/500) > 191/125 iff 2^321 * 125^500 > 191^500,

and the right-hand integer inequality holds. Hence
gamma*_4 >= 321/500 > log2(191/125) >= gamma*_2: the barrier value
strictly rises from level 2 to level 4. This is a two-point
comparison of certified endpoint values; no assertion is made about
levels between 2 and 4 or about monotonicity of k -> gamma*_k (the
level-3 bracket, L113, records the same caveat).

## 5. Bracket order and the barrier consequences

The bracket is nonempty: 321/500 < 1 + log2(44769/50000) iff
50000^500 < 44769^500 * 2^179, which holds. So

gamma*_4 in [321/500, 1 + log2(44769/50000)] subset [0.6420, 0.8406).

Barrier form (d): the steered witness is an R1 element model
satisfying every axiom of (i)-(vii) at level 4 whose counting
exponent is at most 1 + log2(44769/50000) < 1. Any derivation sound
over the class must hold in every model of it; positive density
forces counting exponent 1, an exponent bound above
1 + log2(44769/50000) contradicts the witness directly, and
co-x^delta completeness forces exponent above the witness's as well.
None is derivable from level-4 congruence data alone. QED

## Dependency ledger

- **L58** (window-schedule certificates, this theme): soundness of
  the floor schema and the realization-ceiling remark; also the
  level-4 calibration value (L15's 1093/2500, quoted in L58's table).
- **L432** (level-4 steered witness, this theme): the ceiling's
  modelhood -- schedule + Perron certificate + cap imply an R1 model
  at exponent 1 + log2(lam) -- and the eps = +1 transport via L16.
- **L89** (level-2 steered witness): the k = 2 ceiling
  log2(191/125), the strict-rise comparison point.
- Everything else -- availability scans, flow recomputation,
  Perron/cap verification, and the exact integer comparisons -- is
  self-contained and machine-checked in `evidence/main.py`.
