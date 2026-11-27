---
name: research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/signed_counting
title: "Signed counting at the original source"
desc: "Exact admission and endpoint recursions preserve all source costs; their asymptotic signed upper estimate remains open."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Signed counting at the original source

***

The necessary instances B are exclusions of an infinite positive
ordinary recurrence

    qv_(j+1)=pv_j+r+e_j, e_j in {0,1},

at (p,q,r)=(9,8,0),(2187,2048,0),(243,128,106). Their
[[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/_index|native dictionaries]]
make each an instance implied by the Collatz conjecture. They
do not make the three exclusions a sufficient decomposition of
L529. The general unchanged-source price S remains the target.

## The argument and the unpaid step

1. Exact length-L admission gives 2^L distinct residues A_L
   modulo q^L. Every finite binary word pays a unique source
   residue, but infinite admission at one positive source is
   a separate condition.
2. [[theory/spine_potential/paid_excursion/L11391_signed_admission_consumer/_index|L11391]]
   proves that one infinite positive source v_0, with
   B_original=v_0+(r+1)/(p-q), would force at least
   1+floor((L log(q/2)-log B_original)/log(p/q)) distinct
   admitted positive integers in [1,(q/2)^L]. The same original
   pays the constant at all horizons.
3. The nonnegative Fejer kernel with bandwidth H_L=2^(L-1)
   gives the signed mass S_L and the necessary lower slope
   kappa=4 log(q/2)/(pi^2 log(p/q)). Both exact Fourier
   recursions retain the affine phase and all residue atoms.
4. **[GAP F]** Prove the strictly subcritical liminf upper bound
   [[theory/spine_potential/paid_excursion/L11394_native_signed_upper_estimate/_index|L11394]].
   This optional sufficient supplier is not known to follow from
   the conjecture. No estimate for it is supplied by the finite
   mass table or by replacing the Fourier sum with its absolute value.
5. A second possible consumer is
   [[theory/spine_potential/paid_excursion/L11392_complete_endpoint_amortization/_index|L11392's exact positive-count identity]].
   It pays the full ordinary periods and every boundary term,
   leaving the weighted discrepancy E_L at explicit endpoints.
   **[GAP E]** A liminf upper slope strictly below
   log(q/2)/log(p/q) would also exclude B. It is unproved.
   Since E_L differs from the original count by bounded costs,
   the identity itself does not advance that asymptotic bound.
6. **[GAP S]** Even all three exclusions leave arbitrary native
   itineraries and the whole source price unpaid. No implication
   from F or E to this missing general bound is asserted.

All proved consumers and refutations have author standing. No
equivalence between the sufficient upper estimates F and E is
claimed. The active necessary targets are S and its B instances.

## Exact failures and their scope

The affine frequency recursion maps small frequencies into distant
bands. After j steps it uses all p^j centers k/p^j at sufficiently
large depths. L11391 proves that a fixed finite collection of
shrinking bands cannot close it. A weighted infinite collection,
a broad-band bound, or cancellations between bands are not excluded.

The other recursion is

    S_(L,H)=(2/q)S_(L-1,H/q)+R_(L,H), q divides H.

At H=H_L the inherited bandwidth is smaller than H_(L-1) by
2/q, so its spatial window is wider. An upper bound on all the
required off-diagonal remainders might close this identity, but
one cannot replace that wider term by the diagonal S_(L-1).
[[theory/spine_potential/paid_excursion/L11393_two_unit_fejer_charge/_index|Exact rational counterexamples]]
show both that S_L<=S_(L-1)+2 is false and that R<=kappa is
false at 9/8. They do not refute a larger finite cap, an averaged
charge or a subcritical liminf.

The endpoint repair has a genuinely bounded base and boundary
payment. Its elementary envelope |D_s(X)|<=2^(s+1), however,
requires a truncation depth J of order L log 2/log p to pay an
O(1) tail. Its resolution p^J is then of order 2^L. This is a
specific loss in the absolute tail estimate, not a prohibition
on using the arithmetic of the actual endpoints. Ordinary
discrepancies are not bounded by one: at 9/8,

| s | X | D_s(X) |
| --- | --- | --- |
| 12 | 22856931207 | 82/9 |
| 18 | 3028765045533759 | 288/9 |
| 18 | 17450212996050944 | -1149/9 |

These finite witnesses do not prove asymptotic unboundedness,
and are not substituted for an analysis of the exact telescope
endpoints. The next arithmetic link is a signed estimate at those
endpoints, or on the required off-diagonal remainders. Another
finite count or a residue-density assumption does not pay it.

## First tests and ordinary-source controls

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|rerunnable evidence]]
retains every exact counterexample above and the tested mechanisms.
The unsigned proxy

    sum_(h=1..2^L) product_(i<L)|cos(pi h lambda_i/q^L)|

at 9/8, L=2 through 16, is consistent numerically with growth
of order (4/pi)^L. This is an exploratory comparison, not an
asymptotic theorem or a failure of every counting method.
The phase-preserving masses are also only finite observations;
selected values rounded to three decimal places are:

| p,q,r | S_8 | S_12 | S_16 | S_20 |
| --- | --- | --- | --- | --- |
| 9,8,0 | 3.750 | 8.736 | 11.270 | 4.688 |
| 2187,2048,0 | 2.928 | 2.786 | 1.379 | 1.305 |
| 243,128,106 | 0.276 | 1.252 | 1.305 | 2.648 |

Six unchanged positive finite seeds v_0 are 5545023 and
891711488 at 9/8; 78783585312989 and 647687378931034670733533
at 2187/2048; and 258647 and 6831634 at 243/128. They admit
respectively 14,18,5,8,3,4 steps. All literal parity guards and
terminals are recomputed, together with 50 applicable source-paid
count tests. These are finite witnesses, not infinite realizers.

Translation-uniform counts were first-tested at even L from 4
through 20. At L=20, maximal cyclic interval counts are 8,10,8,
whereas the positive-origin counts are 2,0,1. No uniform constant
or growth rate is inferred. Translation-uniform bounds are stronger
than the required origin assertion and are not imported as a premise.

The negative fixed atom v=-1 at 9/8 remains in the Fejer sum,
as does zero. It fails the strict positive growth used in the
source consumer, and reflection changes the recurrence's sign.
At q=2 the positive 3/2 and 5/2 full-binary ceiling controls have
Y_L=1 and zero lower slope, so the consumer excludes neither.
The 5/2 ceiling control is not the native 5x+1 map. GE keeps its
actual offset 106 and its paid first-block normalization.

The original eleven coefficient optima, selected original mu0
corrections, repeated odd cores and long-original controls remain
in the earlier native-interface evidence. These restricted-language
tests supply no new asymptotic upper bound for Pi_m(H).
