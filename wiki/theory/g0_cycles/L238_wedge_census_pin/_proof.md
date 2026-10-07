---
name: theory/g0_cycles/L238_wedge_census_pin/_proof
title: L238 — proof
desc: |
  Canonical proof of L238: the wedge frame consumed as printed; the
  certified-complete enumeration (proxy grid, D1 fuzz-budget and D2
  wraparound certificates, exact interval refilter); the
  re-certification record (independent implementations
  cell-for-cell, corner enclosures, T_flip(92) correction, gap
  bars); the Lemma-4.5 n!-floor scoping with the padding remark;
  disclosures.
tags: []
sources: []
created: 2026-07-24T07:19:11Z
updated: 2026-10-07T20:18:58Z
---

# L238 — proof

***

Canonical proof of the certified wedge census pin. The frame is
consumed as printed (section 1); the mathematics this claim adds is
the certified-complete enumeration (section 2) and its
re-certification record (sections 3–5), plus the honest scoping of
the Lemma-4.5 n!-floor (section 6). Map convention throughout: the
shortcut map C(n) = n/2 (n even), (3n+1)/2 (n odd).

## 1. The frame, consumed as printed

For a nontrivial cycle of C with K odd steps, A total steps, and m
local minima, all elements above the floor X0 = 2^71 - 1, the wedge
ledger imposes, with delta = log2(3) and eta(K) =
ceil(K delta) - K delta:

- **Pinch.** A = ceil(K delta): the cycle product identity forces
  2^A = 3^K prod(1 + 1/(3 n_j)) over the odd elements n_j, so
  0 < A - K delta and, above the floor, A - K delta < 1.
- **Margin filter (two-sided).** Lambda(K) = eta(K) ln 2 <
  min(m/X0, U(K, m)) with U(K, m) = m c_m 2^(-r_m K) — the m/X0 arm
  from the cycle equation above the floor (Cor-5 branch), the
  U(K, m) arm from the SdW Lemma-7 bands c_m, r_m, both evaluated
  from the printed formulas as certified intervals
  (c_92 in [0.30576362, 0.30576363], consistent with the printed
  c_m < 0.30577).
- **Ladder anchor.** K >= q_43 for m <= 100 (21'-certified at
  m = 92 — the stall of [[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119]]
  — and range-argued to 100), K >= q_41 for 101 <= m <= 124
  (printed row, not 21'-rerun). These grades are inherited, not
  re-proved; this pin does not upgrade them.
- **Ceiling.** K < 1.4784 m delta^m, the conservative upper
  endpoint of the certified enclosure. The true K2(m) is at most
  the band value, so the census is a deliberate superset near the
  ceiling: cells may die, none are missing.

Everything in this section enters as a graded input named in the
statement; the claim is conditional on all of it.

## 2. The certified-complete enumeration

The pair layer of the wedge is a one-dimensional inhomogeneous
approximation problem, solved to completeness by an exact integer
lattice walk. All claim-bearing steps are exact or certified:

- delta and theta enclosures by atanh series with explicit
  geometric tails (width < 8.8e-108); theta replaced by a rational
  proxy P / 2^400 with certified error < 2^(-165) at all K < 2^79.
- The candidate set {K in [Klow, Kceil) : (K P mod 2^400) in the
  top window} enumerated by a recursive minimal-multiplier lattice
  algorithm (Euclid-type, exact integers), self-tested exhaustively
  against brute force (4000 random cases plus full small-case
  sweeps).
- The window enlarged by the certified fuzz; every hit re-filtered
  by certified interval evaluation of the exact wedge conditions of
  section 1. 26,120 raw hits were exactness-filtered (row profile
  9/21/41/71/121/206/339/553/897/1463/2372/3832/6191/10004), giving
  52,240 certified decisions.

Two certificate-hygiene repairs (D1/D2) close the gaps between what
the original code asserted and what completeness requires; both live
on the evidence copy of implementation #1 (the frozen original is
superseded by it here):

- **D1 — fuzz-budget certificate.** The original asserted
  2^79 (err + 2^-QBITS) < 2^-165, but the enumeration spends only
  2^168 grid units of window enlargement on the 2^400 grid; the
  asserted budget scales to 2^235 >> 2^168, so the in-code
  certificate did not justify the enlargement spent (the run was
  sound only via the much sharper actual theta width, ~2e-107).
  Repair: a second assert, 2^79 (err + 2^-QBITS) Q_MOD < 2^168,
  tying the certified error to the spent budget. Measured on the
  rerun: scaled fuzz <= 1.37e37 grid units against 2^168 ~ 3.74e50
  — about 45 bits of headroom.
- **D2 — wraparound guard.** The census window [Elo, Q-1] sits at
  the top of the grid: a true candidate with {K theta} within the
  proxy fuzz of 1 would wrap past Q to ~0 and be missed — a
  false-negative channel the exact refilter cannot catch (the
  refilter only kills false positives). Repair: a best-approximation
  guard. q_45 = 31150961018190238869556 is the largest convergent
  denominator <= 2^79 (asserted: q_46 > 2^79), so for every
  K <= 2^79, ||K theta|| >= ||q_45 theta||, certified by
  sign-constant interval enclosure: min ||K theta|| >= 5.75781e-25
  over K <= 2^79 (the conservative lower endpoint), exceeding the
  spent fuzz budget (1.45e-70 in fractional units) by ~150 bits.
  Wraparound is excluded.
- **Range completeness.** Both certificates quantify over K <= 2^79
  only; the repaired enumeration asserts every row's Kmax <= 2^79
  (max census Kmax ~ 1.56e23 < 2^79 ~ 6.04e23).

The repaired script regenerates a census artifact byte-identical to
the artifact of record (sha256 pinned in the evidence): the repairs
are certificate hygiene only; no data changed.

## 3. Re-certification record: independent implementations

The census was produced and checked by three independently coded
implementations; this tree's evidence carries two of them runnable
(#1 and #3), and #2's cell-for-cell agreement is on record in its
own frozen script (provenance, not re-run here):

- **#1** (`route4_exact.py`): atanh-series intervals on a binary
  grid, top-window geometry, power-of-two proxy modulus 2^400,
  recursive two-branch lattice walk; D1/D2 repairs landed.
- **#2**: an independent verifier's own atanh derivation, modulus
  2^460, explicit-stack walk, mpmath cross-checks.
- **#3** (`census_third.py`): an independent code path throughout —
  MERCATOR-series constants, decimal directed rounding,
  bottom-window geometry via theta' = 1 - theta with eta(K) =
  {K theta'} and A = 2K - floor(K theta'), proxy a
  continued-fraction convergent of theta' with q* ~ 1e40, a
  split-free loop-based wrap-point-descent enumerator with its own
  derivation and its own analogs of the D1/D2 certificates
  (window-pad assert; theta'-side wraparound guard with its own
  largest-convergent certificate), and both filter comparisons as
  certified exact-interval decisions — no float decision anywhere.
  Its enumerator is self-tested against brute force: 4000 random
  cases, exhaustive small moduli, Fibonacci pairs, and the
  descend-by-1 megacase (modulus 10^6 + 7) that implementation #1's
  recursion cannot survive (section 7).

**Agreement.** All 14 rows agree cell-for-cell across #1 (artifact
of record), #1's repaired rerun, and #3: identical (K, A) lists,
counts 7/18/35/60/103/173/282/453/737/1187/1903/3044/4868/7795,
total 20,665. Every third-implementation certified interval for the
corner constants lies inside the pinned decimal enclosures,
including U(q_43, 92), c_92, log2(Delta) in
[3.2591935e20, 3.2591936e20], and log2 C(A-1, K-1) in
[3.0960889e20, 3.0960890e20].

**Gap bars.** Minimum relative U-band decision gap over every
checked K, both pass and fail sides: 2.895275e-03 (at m = 105,
K = 127688327355861934422064, a certified U-kill) > 1e-3; only 6 of
26,120 U-gaps fall in (1e-3, 1e-2]. Bar semantics: the ">1e-3, no
borderline certification" bar is the band-filter (Lambda vs U)
metric. The Cor-5 side cannot carry a fixed bar for any correct
implementation: the enumeration window edge and the Cor-5 threshold
coincide by construction (both (m/X0)/ln2 up to ~1e-123 relative),
so raw hits land quasi-uniformly up to the threshold and the minimum
cor5 gap shrinks like 1/N_hits. Measured cor5 disclosure minimum:
1.614927e-04 (m = 99, K = 3399892034800022227908, pass side — an
exact-rational comparison against intervals of ~1e-100 relative
width, certified regardless of gap size). A rerun should hold the
U-band bar and expect the cor5 minimum to move with hit count.

## 4. Corner-cell constants and the T_flip(92) correction

At the corner cell (m = 92, K = q_43), re-certified inside the
pinned enclosures: eta in [1.284107542e-22, 1.284107543e-22];
eta/q_43 = p_43/q_43 - delta in [6.244680669e-43, 6.244680670e-43]
(inside the stall enclosure of
[[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119]]);
Lambda(q_43) = eta ln 2 in [8.900755224e-23, 8.900755225e-23] =
2^(-73.250); U(q_43, 92) in [1.23474e-13, 1.23475e-13]; c_92 in
[0.30576362, 0.30576363]; m/X0 = 92/(2^71 - 1) = 3.8963516e-20
exact at 8 s.f.; log2(Delta) in [3.2591935e20, 3.2591936e20].

**T_flip(92) correction (of record).** The upstream frozen prose
displayed "all lie below T_flip(92) ~ 3.026e20"; that display value
is ~1.3% high. T_flip(92) — the K at which the census bound branch
flips, U(K, 92) = 92/X0, in closed form log2(c_92 X0)/r_92 — is
certified as T_flip(92) in [2.98739616e20, 2.98739616e20] (equal at
9 digits; certified interval width < 1e16 absolute), i.e. 2.987e20
at 4 s.f. The substance is unaffected: all seven m = 92 census K's
lie below even the corrected flip point (max K = 2.8796e20 <
2.9874e20), certified. Display-only correction; this section is the
correction of record.

**Best-approximant language.** Census K's are combinations of
one-sided best approximants (semiconvergents), never "upper
convergents": 7941964418702608664581 = q_43 + q_44 is certified a
semiconvergent, not a convergent (absent from the certified
convergent list; a_44 = 37). Lambda(q_43) carries the
units-correct value above; the historical 4.33e-43 figure is the
ratio-vs-difference units slip (ln 2 (p_43/q_43 - delta), not
eta ln 2) and is never used.

## 5. What the pin asserts, and what it does not

This is a data pin: it certifies the exact shape of the wedge —
the complete cell list per cross-section and the delta^m cell
explosion (growth ratios N(m+1)/N(m) = 2.57, 1.94, 1.71, 1.72,
1.68, 1.63, 1.61, 1.63, 1.61, 1.60, 1.60, 1.60, 1.60 -> 1.585 =
delta), which is the non-termination half of the "per-cell closure
cannot finish" argument. It removes no cells; kills and prices
against these cells are their consumers' business
([[theory/g0_cycles/L374_m92_free_kills/_index|L374]]).

## 6. Appendix: the Lemma-4.5 n!-floor, honestly scoped

The counting-door analysis behind the census cites "ESS's own
A(n,0) >= n!" with the exact check n! > C(ceil(n delta) - 1, n - 1)
for n >= 4. Here A(n,0) is the number of nondegenerate solutions of
x_1 + ... + x_n = 1 in roots of unity, a lower bound for any
function ESS call admissible in their (1.2) at r = 0 (their
Ã(n,0); A(n,r) there names the specific bound of their Theorem
1.1). But the ESS lower-bound example (introduction, preprint page
3: permutations of -zeta - ... - zeta^{p-1} = 1, all coefficients
1) proves A(n,0) >= n! only at n = p - 1, p prime. At n = 5 (n + 1 = 6
composite) the example is silent, and the naive largest-prime
fallback A(5,0) >= 4! = 24 < 35 = words(5) would not carry the row.
The floor holds for every n >= 4 by the following elementary
padding remark (classical import: ESS = Evertse–Schlickewei–Schmidt
unit-equation counting; Bertrand's postulate).

> Let p be the largest prime <= n + 1; Bertrand gives p - 1 <= n <=
> 2(p - 1). Start from the ESS base solution of
> x_1 + ... + x_{p-1} = 1 over the roots of unity: x_i = -zeta^i
> (zeta a primitive p-th root), and split s = n - (p - 1) DISTINCT
> terms, each at most once, via the rank-0 identity
> 1 = z6 + z6^{-1} (z6 a primitive 6th root):
> -zeta^i -> (-zeta^i z6) + (-zeta^i z6^{-1}). This yields one
> n-term solution of x_1 + ... + x_n = 1 in roots of unity (rank 0)
> with n pairwise-distinct coordinates, hence n! ordered solutions
> by permutation symmetry of the all-ones equation. Distinctness:
> zeta^i z6^e = zeta^j z6^f with (i, e) != (j, f) forces z6^{e-f}
> to be a p-th root of unity, impossible for p >= 5 since
> ord(z6^{e-f}) in {2, 3, 6}. Nondegeneracy: write any proper
> subsum in the basis {1, z6} of Q(zeta_p, z6) over Q(zeta_p) (the
> degree is exactly 2 for p >= 5, using z6^{-1} = 1 - z6): the
> z6-coordinate is -sum_{i in L} zeta^i + sum_{i in R} zeta^i over
> disjoint split-index sets L (left halves) and R (right halves),
> and the 1-coordinate reduces to a +-1 combination of distinct
> elements of {zeta, ..., zeta^{p-1}}. Since
> {zeta, ..., zeta^{p-1}} is a Q-basis of Q(zeta_p), both
> coordinates vanish only for the empty subsum. So every padded
> solution is nondegenerate, and A(n,0) >= n! for all
> 4 <= n <= 2(p - 1), i.e. all n >= 4.

Exact verification: n! > C(ceil(n delta) - 1, n - 1) for ALL
4 <= n <= 60, with the ESS-verbatim rows (n = 4, 6, 10, 12, 16,
...) and the padded rows (n = 5, 7, 8, 9, 11, ...) carried by the
remark; worst ratio at n = 4 (24 vs 20); asymptotically
n log2 n - 1.44 n >> 1.506 n, so the floor dominates for every
larger n. The scoped floor leaves the counting-door conclusion it
serves (the n!-floor blocks any field-uniform refinement from
undercutting word enumeration beyond k = 3) standing with honest
hypotheses; the numeric claims of the original table are unchanged.

## 7. Disclosures

- **`min_k` recursion depth (implementation #1), crash-not-wrong:**
  adversarial descend-by-1 moduli overflow the recursion limit;
  implementation #3's loop-based enumerator survives the 10^6 + 7
  megacase by design. The wart cannot fire on the actual census
  inputs (the continued-fraction partial quotients of theta are
  small in the certified prefix); left as-is (repairs were scoped
  to D1/D2).
- **Kmax convention:** all implementations floor the same
  conservative upper endpoint of the ceiling enclosure; asserted
  equal per row (superset semantics, section 1).
- **Klow grades are inherited, not re-proved** (section 1); this
  pin does not upgrade them.
- **Gap-bar semantics** (section 3): the 1e-3 bar is the U-band
  metric; the cor5-side minimum is structurally ~1/N_hits — a
  disclosure value, not a bar violation.
- **Display conventions:** the upstream up-rounded 6-digit display
  m/X0 = 3.89636e-20 is that code's `up=True` convention for the
  exact rational 92/(2^71 - 1) = 3.89635155...e-20 (3.8963516e-20
  at 8 s.f.); every comparison in every implementation uses the
  exact rational. Display-only.
