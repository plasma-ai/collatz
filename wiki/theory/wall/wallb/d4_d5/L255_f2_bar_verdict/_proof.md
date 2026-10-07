---
name: theory/wall/wallb/d4_d5/L255_f2_bar_verdict/_proof
title: Proof of L255
desc: |
  Proof of L255: the structural lemmas F2-C/R/D/S and M0-SPLIT
  (exact, uncapped), the six named-class kills with killing legs
  named, the valuation-reader absorption, and Theorem F2 — on
  realized fixed data the pole choice is a coordinate of the data,
  so every named flip is counterfactual bookkeeping or a location
  read.
tags: []
sources: []
created: 2026-07-24T03:46:36Z
updated: 2026-10-07T19:48:05Z
---

# Proof of L255

***

Conventions: M_{q,c} on odd nonzero integers, ORBIT letters,
s = c*a (L250); the exact residual identity M0 is L252's. The
five-leg admission bar and the leg-(iii) T1/T2/T3 protocol are
stated on the program page
([[theory/wall/wallb/d4_d5/L258_flip_atom_face_obituary/_index|L258]]);
verdicts are spelled in full.

## The structural lemmas

**F2-C (sign confinement is free).** For odd v and q >= 3,
|q v| >= 3 > 1 = |c|, so sign(q v + c) = sign(v). Every chain is
sign-confined, and the anchor a = sign(v_0) is part of any fixed
integer data — no observable earns credit for reading it.

**F2-R (reparametrization).** With a fixed by the data, swapping c
at fixed data is extensionally swapping s = c*a. The negation
involution mu (v_i -> -v_i, letters preserved) is a conjugacy:
q(-v) + (-c) = -(q v + c), so mu carries (q, c, a)-chains to
(q, -c, -a)-chains letterwise and fixes s. Every intrinsic
(mu-covariant) observable therefore factors through (s, unsigned
data).

**F2-D (determinacy — the center).** Let v_0 -> ... -> v_r be any
realized segment with letters e_0, ..., e_{r-1}, E = sum e_i. From
the single step equation 2^{e_0} v_1 = q v_0 + c:

c = 2^{e_0} v_1 - q v_0 — one step, LINEAR in the data.

Unrolling gives q^r v_0 = 2^E v_r - c rho(V) with rho(V) =
sum_{i<r} q^{r-1-i} 2^{E_{i-1}} > 0 (every summand positive), so
2^E v_r - q^r v_0 = c rho(V) has the sign of c and is odd (rho is
odd: its i = 0 summand is odd, all later summands even), never
zero:

c = sign(2^E v_r - q^r v_0) — the aggregate recovery.

On INTO-a chains (v_r = a) this reads s = sign(2^E - q^r |v_0|).
COROLLARY (no double realization): if (v_0, word) were realized at
both signs, the one-step recovery would force c = -c. So the
c-swap at fixed (integers, word) always exits the realized set: a
flip exhibit at fixed words compares a realized read against
counterfactual bookkeeping of an unrealized tuple. The pole choice
is not a hidden variable of realized chain data; it is a coordinate
of it. (Provenance: the corollary is entailed by F2-S below with
recoveries via the step equation and L252's M0; the
coordinate/determinacy framing and its kill application are this
row's contribution.)

**F2-S (first-letter separation).** For odd v, q v + 1 and
q v - 1 are consecutive even numbers, so exactly one of them is
== 2 (mod 4): exactly one of nu_2(q v + 1), nu_2(q v - 1) equals 1
and the other is >= 2. (2-adically: the poles -+1/q are separated
by |2/q|_2 = 1/2, so no point is 1/4-close to both.) The forced
first letters at c and -c always differ, and a same-word membership
flip is decided at letter index zero by pole geometry alone.

**M0-SPLIT.** On INTO-a chains L252's identity
rho - s 2^E = -c q^r v_0 rearranges (using |v_0| = a v_0 and
s = c a) to rho = s(2^E - q^r |v_0|). The unsigned residual
magnitude |rho| = rho is the word datum itself, c-free; the entire
c-dependence of the identity is the single label s. Order-coupled
point-anchored value data inside the f2 identity splits as (c-free
order datum) x (label s): nothing sign-consuming is left inside
the coupling.

## The six classes

**f2-a (residual-sign reader SGN(c; V) = sign(rho - c a 2^E)).**
Flip exhibits at fixed (v_0, word) exist (e.g. q = 3: V = (5) with
word (4): SGN(+1) = -1, SGN(-1) = +1). But SGN is
mu-transport-exact and factors through (q, word, s): by M0-SPLIT
its value is -s on the realized slot. The c-slot is anchor-relative
labeling — the L250 s-law genre. bar-FAIL leg (iii) (T1+T3). The
only beyond-skeleton resolution is the one bit a = sign(v_0)
(witness: the identical-word pair (5; word (4)) and (-5; word (4)),
both realized at s = +1, read differently at the same slot).

**f2-b (residual-order reader RO(c; V) = [sign(2^E - q^r |v_0|) =
c sign(v_0)]).** Flips on every enumerated chain — own slot TRUE by
F2-D, swapped slot FALSE. But by F2-D the own-slot read is
DATA-DETERMINED: s is a function of the unsigned data on the
realized domain, so the flip lives entirely on the counterfactual
slot; by M0-SPLIT the order content is c-free. bar-FAIL leg (iii)
(T2), the counterfactual slot routed to leg (iv) as a membership
read.

**f2-c (residual-congruence CONG_k(c; V) = [rho == -c q^r v_0 mod
2^k], domain k <= E).** At k <= E the own slot holds because
rho + c q^r v_0 = s 2^E == 0 (mod 2^k); the swapped slot fails for
2 <= k <= E because rho + (-c) q^r v_0 differs from s 2^E by
2 c q^r v_0, and nu_2(2 q^r v_0) = 1. At k > E neither statement is
claimed nor tested — the domain restriction is part of the class
definition. The flip reads the realization tower's level-k
membership, not the pole: C2'a-genre congruence bookkeeping.
bar-FAIL leg (iv); certificate use is additionally walled by the
congruence-stacking design rule.

**f2-d (realization membership REAL(c; v_0, W)).** Flips on every
chain — own slot realized, swapped slot unrealized (F2-D
corollary). The swapped slot dies at letter INDEX 0 every time
(F2-S): the flip content is the one-bit first-letter
pole-separation skeleton plus the congruence tower; nothing past
letter zero is ever read. bar-FAIL leg (iv).

**f2-e (fenced point attainment ATT(c; v_0) = [the (q, c)-orbit of
v_0 reaches sign(v_0)]; wordless; step cap 200, value cap 2^100;
verdicts REACHED/CYCLE/CAP, CAP rows fence data excluded from flip
claims).** Named exhibit (q = 3, v_0 = 5): REACHED in one odd step
at c = +1, CYCLE at c = -1. Census: 678 flip pairs of 1026 decided
pairs; 1974 fence pairs, all at q in {5, 9} — q = 3 is fully
decided in range with zero CAP verdicts. The observable is
WORDLESS: the c-swap REGENERATES the entire letter stream,
diverging at index 0 (F2-S); the definition's only c-read is letter
generation, and ATT is verdict-exactly mu-covariant on the whole
sweep. The flip is localization signature — the point's location
relative to the two poles — not pole-choice consumption; by F2-D no
fixed-data read of c exists to consume. bar-FAIL leg (iii) (T3 /
regeneration).

**f2-f (point-coordinate reader PC_k(c; v) = [nu_2(q v + c) =
k]).** Flips at every odd v (F2-S). Exact invariant reconstruction:
with depth(v) = max(nu_2(q v + 1), nu_2(q v - 1)) — invariant
LOCATION data — PC_k(c; v) = [c is the nearer-pole slot] *
[depth(v) = k] for k >= 2, and PC_1(c; v) = [c is the farther-pole
slot]. The flip bit is pure pole ownership; the {1, >= 2} split is
the one-bit skeleton. bar-FAIL legs (iii)+(iv).

**Valuation-reader absorption (menu completeness).** The two
natural classes not in the table are absorbed without new legs. The
residual's 2-adic valuation face is c-BLIND: rho is odd on every
chain, so nu_2(rho -+ 2^E) = 0 at both slots identically — no
observable exists there. The residual's q-adic face (rho mod
q^{r+j}) is L252's P-C prong verbatim, walled by the
congruence-stacking design rule — cited, not re-run.

## Theorem F2 (named-class NO)

Every exact observable in the six named classes fails the admission
bar, with one root: on realized fixed data the pole choice c is a
coordinate of the data (F2-D, linearly recoverable from one step).
Hence (1) no flip with both sides realized exists at fixed
(integers, word); (2) same-word flips read realization membership,
decided at letter zero by pole separation (F2-S) and at depth by
the congruence tower — the automatic-FAIL genres of leg (iv);
(3) wordless flips regenerate the letter stream, and the
regenerated verdict reads the point's location (leg (iii), T3). The
f2 shape carries no pole-choice consumption at fixed integers.

The fence is stated loud on the claim page: named classes only,
intrinsicness hypothesis, enumeration and sweep caps as tabled. The
lemmas are exact and uncapped.
