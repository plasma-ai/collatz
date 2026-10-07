---
name: theory/g2_divergence/cyc/L240_one_bit_window_form/_proof
title: Proof of L240 (one-bit window form)
desc: |
  Complete argument for Corollary C1*: the wedge-hybrid window input
  quoted as a named external theorem with its conditionality ledger
  stated exactly, the independent certification of Lambda(q') * X* in
  (1, 2) (164 certified digits, Machin-like series path), the one-bit
  reduction (threshold p' + 1) derived from L239's word engine, the
  near-return trichotomy j in {-1, 0, +1} with the parity kill at one
  further letter, the explicit window bookkeeping, and the twin-gate
  record.
tags: []
sources: []
created: 2026-07-23T23:40:00Z
updated: 2026-10-07T22:41:42Z
---

# Proof of L240 (one-bit window form)

***

## 1. Setting and the window input

All base objects are those of
[[theory/g2_divergence/cyc/L239_corner_reduction_theorem/_proof|L239's _proof.md]]
(consumed as the base claim): the shortcut map C(n) = (3n+1)/2 for odd
n, n/2 for even n, extended 2-adically; words W(x), agreement ell, the
word constants c(V), Delta(V) = 2^A - 3^k, x_+(V) = c(V)/Delta(V); the
corner cell (q', p') = (q_43, p_43) with Lambda = p' ln 2 - q' ln 3 >
0 and Delta = 2^{p'} - 3^{q'} > 0; the word engine Lemmas W1-W6 and
Theorem E* (forms (a)-(d), Part II). Everything in this page's own
derivations (sections 3-4) consumes only that engine plus certified
rational arithmetic; the window input below is the single new
ingredient, and it is conditional.

**The window input (quoted external theorem).** The wedge-hybrid
window theorem for the m = 92 corner -- called **W92*** here -- is not
yet filed as a claim in this corpus (its content is entangled with the
cycles area's Theorem-21' lineage; see the fence in section 6). It is
consumed as a named external input, quoted exactly:

**Theorem W92*.** At the floor X_0 = 2^71 - 1, under the conditional
stack of section 2: every m = 92 cycle of C has (K, K+L) = (q', p')
and minimum x_min in the half-open window (X_0*, X*], where, with
wsum(q') = Sum_{l=1}^{91} 1/(2^{v_l} - 1) the Theorem-21' width row of
the cell,

X_0* = 1/(3 Lambda) - 1, with certified integer part
3745000563697673752432 (safe display: x_min > 3.745000563e21), and

X* = ceil(1/(Lambda - wsum(q'))) = 17233559145553948757361 ~
1.7234e22 = 2^73.8676.

The ceil-enclosure for X* is exact in the source's run of record, and
X* agrees to all 23 digits with an independently bisected
transition integer from a second codebase -- a two-codebase agreement
consumed here as the provenance of the price integer.

Two bookkeeping notes, both certified by `evidence/main.py`:

- **Errata on the printed lower end.** The source display prints the
  window as (3.745001e21, 1.723356e22). The lower end is the
  ledger bound 1/(3 Lambda) - 1, certified integer part
  3745000563697673752432 = 3.7450005637e21: the print rounds a strict
  LOWER bound to nearest (up), overstating it by ~4.4e14 (1 part in
  10^7). Display-level only -- the window statement survives with the
  certified value; the safe display is x_min > 3.745000563e21. (The
  upper display 1.723356e22 rounds X* up, which is safe for an upper
  bound.)
- **How x_min <= X* reads.** Theorem 21' at the cycle's own floor
  gives Lambda - wsum < 1/(x_min - 1), so x_min - 1 <
  1/(Lambda - wsum), so x_min <= ceil(1/(Lambda - wsum)) = X*
  (integrality of x_min suffices). The half-open window (X_0*, X*] is
  used throughout below.

## 2. Conditionality, stated exactly

Corollary C1* inherits the window input's chain and NOTHING else
beyond L239's inputs. The chain:

- **C2 (floor):** x_min > X_0 = 2^71 - 1 -- the verified convergence
  floor (Barina lineage: D. Barina, J. Supercomputing 77 (2021)
  2681-2688 published 2^68; the consumed 2^71 extent is published in
  D. Barina, J. Supercomputing 81 (2025), art. 810, Section 6 and
  Table 10: every positive integer below 2^71 converges). A
  computational input.
- **C7 (printed ceiling):** the Simons-de Weger band ceiling,
  version 1.44 (2010) of the Acta Arith. 117.1 (2005) paper,
  Theorem 3(d), band 91 <= m <= 515619:
  K < K_ceil(m) = 1.4784 m delta^m -- a PRINTED literature input whose
  derivation is Rhin-based. Transcendence enters HERE and only here;
  this claim is therefore NOT transcendence-free -- that distinction
  belongs to the base form
  ([[theory/g2_divergence/cyc/L239_corner_reduction_theorem/_index|L239]]).
- **C8 (ladder):** the Theorem-21'-certified m = 92 ladder bound
  K >= q' at the floor X_0.
- **Theorem 21' itself:** the repaired Hercher width theorem -- old
  registry row L183, filed as
  [[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183]]; consumed with its
  own input inventory (Hercher 2023: Lemma 8, Lemma 20, Remark 7,
  Theorem 14, Theorem 16).
- **C1 (sign anchor): ENTAILED, not assumed.** Lambda > 0 at the cell
  is a certified computed fact (p' - q' delta > 0, re-certified in
  evidence), and the cycle ledger identity (Lemma C5 of L239's
  _proof.md)
  yields Lambda_cycle > 0 for any positive cycle; C1 is redundant in
  the conditionality ledger.
- **SdW Lemma 7 constants: NOT consumed.** The window theorem's
  enumeration stands on the Theorem-21' width test alone (the two
  Cor-5 candidates that Lemma 7's constants would have been needed to
  kill die under the width test as well); the Lemma 7 route is a
  historical alternative branch, not an input.

**Collapse behavior.** If any of C2 / C7 / C8 / Theorem 21' falls,
this page's statements revert to Theorem E* exactly (form (i): window
(0, x_c), threshold p' + 7) -- nothing else moves. If the
certification of section 3 had failed, the one-bit form would die
while the base form stands; it did not fail.

## 3. The certified product: Lambda(q') * X* in (1, 2)

The certification is this claim's own code path
(`evidence/main.py`), independent of the base claim's displays: the
Machin-like pair

ln 2 = 4 atanh(1/7) + 2 atanh(1/17), ln 3 = 2 atanh(1/7) + 4 atanh(1/5),

each identity verified exactly in rational arithmetic ((4/3)^2 (9/8) =
2 and (4/3)(3/2)^2 = 3), evaluated as exact-Fraction series enclosures
with explicit tail bounds. The certified results:

Lambda(q') = 8.90075522456563914709197198023880192374050006118
92445181848400666524342784618415212831633752091897
3369029964515...e-23 (164 certified digits),

and the exact-Fraction product with the exact price integer X* =
17233559145553948757361:

Lambda(q') * X* = 1.53391691602650261472359418182638497951954
00221007243073592999579572734161832818586628
98300765359202089868... (164 certified digits)

with the certified comparisons

1 < Lambda_lo * X* <= Lambda_hi * X* < 2, inside [1.533916, 1.533917],
and 0.6172 <= log2(Lambda * X*) < 0.6173 (exact integer powering),

so ceil(log2(Lambda * X*)) = 1: **ONE bit of analytic slack.** Also
certified, for the width form of section 4: with X_0* = 1/(3 Lambda) -
1 the exact identity Lambda (X* - X_0*) = Lambda (X* + 1) - 1/3 holds,
and

Lambda (X* - X_0*) = 1.200583... in (1, 2).

(Every decimal display above is a rounded display of a certified
enclosure, never exact.)

## 4. Corollary C1* (the one-bit corner reduction) and the near-return trichotomy

Notation of Theorem E*; window W* := (X_0*, X*]; admissible class
V* := {V in {0,1}^{p'} : q' ones, 92 cyclic one-runs, x_+(V) in W*}.

**Corollary C1*.** Under section 2's chain:

**(1) (localization)** Every m = 92 cycle of C -- at ANY cell -- has
(K, K+L) = (q', p') and minimum in W* [Theorem W92*, quoted]. Hence
m = 92 cycles exist iff the corner cell carries one with minimum in
W*.

**(2) (one-bit reduction)** An m = 92 cycle exists iff there are an
integer n in W* and V in V* with ell(W(n), V^inf) >= p' + 1 -- "one
letter past one full period" -- and then n = x_+(V) is exactly a cycle
element realizing V (the minimum, when V is min-anchored). Equivalent
forms (a)/(c)/(d) as in Theorem E* with (0, x_c) replaced by W* and
p' + 7 by p' + 1.

**(3) (near-return trichotomy at one-bit slack)** For any integer n in
W* and V in V*, agreement ell(W(n), V^inf) >= p' forces

C^{p'}(n) = n - j, j = (Delta n - c(V))/2^{p'} in Z, |j| <= 1,

and exactly one of:

- j = 0: n = x_+(V) is an exact cycle element (and conversely);
- j = +1 or j = -1: then Delta n - c(V) = j 2^{p'} exactly, so
  v2(Delta n - c(V)) = p' and the agreement is EXACTLY p' (it cannot
  reach p' + 1).

The surviving near-returns at the corner, under the stated chain, are
exactly C^{p'}(n) = n -+ 1 at agreement exactly one period; a single
further letter of agreement (t = 1: 2 | j and |j| <= 1) forces j = 0,
an exact cycle. This is the certified form of the residue obstruction
statement (M92+, a g0_cycles-side synthesis): drift set at one period
= {-1, 0, +1}, halved to {0} by the next letter.

### Proof

(1) is the quoted input.

(2): (cycle => realization): by (1) the minimum n of an m = 92 cycle
lies in W*; its anchored word V has x_+(V) = n in W* (Lemmas W1/W3:
the periodic word forces n = x_+(V)), so V in V*, and the agreement is
infinite >= p' + 1.

(realization => cycle): suppose n != x_+(V). Rigidity (Corollary W5)
gives

2^{p'+1} <= 2^{ell} <= Delta |n - x_+(V)| < 2^{p'} Lambda (X* - X_0*)
< 2^{p'+1},

a contradiction. Here |n - x_+(V)| < X* - X_0* (both lie in W*);
Delta = 2^{p'} (1 - e^{-Lambda}) < 2^{p'} Lambda (from 1 - e^{-x} < x
for x > 0); and the last inequality is the certified
Lambda (X* - X_0*) < 2 of section 3 (a fortiori from
Lambda X* < 2). So n = x_+(V): an integer in W* realizing V. Then n is
a cycle element with word V^inf; its orbit is an m = 92 corner cycle
(92 cyclic one-runs; fundamental period exactly p' by
gcd(p', q') = 1), and n = x_+(V) is the anchor value of V. [If V is
min-anchored, n is the minimum; the iff in (2) needs only existence of
the cycle.]

The equivalences (a)/(c)/(d) transport verbatim from Theorem E*'s
proof with the two substitutions: the uniqueness-of-representative
step in ((c) <=> (b)) needs only X* < 2^{p'+1} (indeed X* < 2^74),
and the ((d) <=> (a)) step needs only X* < 2^{p'}, both far inside
the certified brackets.

(3): as in Theorem E* Part II: agreement >= p' gives
C^{p'}(n) = n - j with j = (Delta n - c(V))/2^{p'} in Z (halo law,
Lemma W4: v2(Delta n - c(V)) = ell >= p'). Size:

|j| = Delta |n - x_+(V)| / 2^{p'} < Lambda (X* - X_0*) = 1.200583... < 2 (certified),

so |j| <= 1. If j = 0: Delta n = c(V), n = x_+(V), an exact cycle
element (Lemma W3); conversely a cycle element realizing V has j = 0.
If j = -+1: v2(Delta n - c(V)) = v2(2^{p'} j) = p' exactly, so
ell = p' exactly by the halo law. QED

**Bookkeeping made explicit.** The window enters ONLY through
|n - x_+(V)| < X* - X_0*: both the candidate integer n and the anchor
value x_+(V) must lie in W* -- for n this is the statement's
hypothesis; for x_+(V) it is V's admissibility, which (1) grants for
min-anchored words of actual cycles. The coarser bound
|n - x_+(V)| < X* (dropping the floor) gives |j| < Lambda X* =
1.5339 < 2 -- the SAME conclusion |j| <= 1; the headline certification
Lambda X* in (1, 2) is therefore already decisive, and the width form
1.2006 is the sharper bookkeeping. At one-bit slack nothing further
survives: |j| <= 1 cannot be improved to j = 0 by size alone
(1.200583 > 1, certified), and t = 1 letters kill it by parity
instead. Drift counts: at t = 0 at most 3 drift values ({0, -+1}); at
t = 1 exactly {0}.

## 5. Certification gates and the twin gate

Two falsification gates were part of this claim's filing discipline,
and both were required to pass before the one-bit form could stand:

- **The product gate.** If Lambda * X* fell outside (1, 2) under the
  independent enclosure, the one-bit form would die (the 7-bit base
  form stands regardless). Verdict: certified INSIDE --
  1 < 1.5339169160265... < 2, exact-Fraction product of the certified
  164-digit enclosure with the exact 23-digit price integer; also
  inside the coarser bracket [1.533916, 1.533917] carried by the
  window theorem's own record. The one-bit form STANDS (conditionally,
  section 2).
- **The twin gate.** Inherited from
  [[theory/g2_divergence/cyc/L239_corner_reduction_theorem/_proof|L239's _proof.md]]
  section 7 and re-verified in this claim's evidence: the mirrored
  (3n-1) reduction is SATISFIED by all three realized 3n-1 cycles --
  each is found exactly as the j = 0 near-return of its own word
  inside its mirrored window (minima 1, 5, 17; exact closure). Nothing
  on this page excludes, or could exclude, the twin cycles: (2)/(3)
  force existence from deep agreement and are satisfied -- not
  violated -- by the realized twins on their own cells. A reduction
  whose engine could not find the realized twin cycles would be
  suspect; this one finds all three exactly.

**Provenance.** This page is deliberately NOT transcendence-free (C7
is Rhin-based). The transcendence-free claim lives on
[[theory/g2_divergence/cyc/L239_corner_reduction_theorem/_index|L239]] only,
with its provenance fence.

## 6. Scope fences

- Conditional exactly as section 2; a REDUCTION plus a near-return
  classification -- no wedge point is excluded, no cycle bound
  improved. The Diophantine content of the corner is exhausted to
  within one bit; what remains is the word-realization/integrality
  statement (M92+), unchanged.
- The near-return trichotomy quantifies over n in W* and V in V*
  ONLY: no claim is made for integers outside the window or words
  violating admissibility.
- X* is consumed as the window theorem's exact price integer (the
  two-codebase 23-digit agreement quoted in section 1); this claim
  did NOT re-derive wsum(q') -- that reproduction is the window
  theorem's own verification obligation, not this claim's. If the
  window theorem's X* ever moves by even one digit, section 3's
  product must be re-certified: `evidence/main.py` takes X* as a named
  constant, and its pinned record brackets (product, log2, width) are
  restated wherever the move shifts them (door:
  recertify_on_x_star_move).
- The wedge-hybrid window theorem itself (W92*, its Theorem-21'
  lineage, and the census of Cor-5 candidates behind it) is
  cycles-area material entangled with the filed
  [[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183]]; none of it is
  absorbed here beyond the quoted statement and the exact price
  integer.

## 7. Verification record

`evidence/main.py` certifies fresh (exact integer/Fraction arithmetic
in every decided comparison; floats never enter any decision): the
Machin-like identities and enclosures with >= 164 agreed significant
digits for Lambda in full mode, the sign anchor, the product
Lambda * X* inside (1, 2) and inside [1.533916, 1.533917] with its
log2 bracket [0.6172, 0.6173) by exact integer powering, the certified
integer part of X_0* = 1/(3 Lambda) - 1 (and the errata comparison
against the printed 3.745001e21), X_0* > X_0 = 2^71 - 1 with margin
factor > 1.586, the exact width identity and the width enclosure
Lambda (X* - X_0*) in (1.200583, 1.200584) subset (1, 2), the
threshold arithmetic of the trichotomy (1 < width < 2 gives |j| <= 1;
width > 1 blocks the size-only improvement; parity at t = 1 forces
j = 0), a toy near-return battery exercising the trichotomy mechanism
on small cells (j computed exactly, C^A(n) = n - j walked, odd j
forcing agreement exactly A), and the twin-gate walk (exact closure
j = 0 for the three realized 3n-1 cycles inside their mirrored
windows). Runtime ~0.2 s both modes; exit 0 iff all checks pass.

Standing: **PROVED given the stated chain (conditional reduction)**,
author-recorded (tier 0).
Nothing on this page excludes any wedge point; the m = 92 corner
remains open as the word-realization statement, now at one bit of
analytic slack.
