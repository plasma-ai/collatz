---
name: research/g0_cycles/corner_slice_2e58_l369
desc: |
  Corner-cell exclusion interfaces: L369's candidate partition and
  certificate coverage, L620's conditional firing rule and finite-band
  counts, and L3's product identity. Records the remaining coverage and
  verification obligations. The bounded-start threshold supplement is
  author-recorded; the repaired L620 phase law remains provisional.
tags: []
sources: []
created: 2026-09-04T00:00:00Z
updated: 2026-10-07T21:20:27Z
---

# research/g0_cycles/corner_slice_2e58_l369

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/corner_slice_2e58_l369/doors/_index|doors/]]: Open extensions of L369: complete coverage at 2^60 and exclusion
through the closing ceiling. The exact finite-band firing implication,
bounded-start threshold supplement, Haar versus finite-count distinction,
and endpoint-based census specify what the two extensions still need.

***

These approaches concern [[theory/g0_cycles/L369_corner_slice_2e58/_index|L369]].
The claim card owns its precise statement, proof or refutation, evidence, and
verification standing. This collection retains useful observations, candidate
constructions, and obstructions; each entry states its own support and limits.

## The exclusion being composed

Fix the shortcut map `T(x)=x/2` for even x and `(3x+1)/2` for odd x, and
the cell

    K = 205632218873398596256,
    A = 325919355854421968365,
    Delta = 2^A - 3^K > 0,
    N = 3^K - 2^K,    F = N/Delta.

Here K counts odd steps, A counts all shortcut steps, and F is L369's
rational floor `T'`. The held exclusion is exactly
`x_min not in (F,F+2^58]`, supplied by
[[theory/g0_cycles/L369_corner_slice_2e58/_index|L369 at tier 0]].
The program decision is to retain that boundary. The candidate-accounting
interface, the cycle-identity correspondence and the bounded-start firing
supplement supply no complete certificate coverage for a larger slice.
The interfaces below identify what such coverage or a stronger implication
must establish. The accompanying
[[research/g0_cycles/corner_slice_2e58_l369/doors/_index|door analysis separates
finite-band firing from Haar probability and fixes the scale of the remaining
window]]. This composition is author-recorded; L620's repaired statement is a
provisional tier-0 input, whereas L2 and L3 retain their existing standing.

## Candidate partition and certificate coverage

Put `f=floor(F)=11235001691093021257301`. For `H=2^h`, `h>=1`, the integers of
`(F,F+H]` are precisely `f+1,...,f+H`; exactly `2^(h-1)` are odd.
A positive cycle minimum is odd, by
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2's minimum
normalization]]. Thus the finite task is to account for these odd integers,
not just those encountered by a scanner.

For an odd x set `z=v_2(x+1)`. The exact-z classes
`x = 2^z-1 mod 2^(z+1)` are disjoint. With L369's certified
`T_LO/2^400 <= F`, the safe candidate test is

    3^z (x 2^400 - T_LO)(2^90+1) >= 2^z T_LO 2^90.

Its direction matters: `(x 2^400-T_LO)/T_LO >= (x-F)/F`. Consequently
failure excludes x by the first crossing, while passing retains a superset
of possible cycle minima. No equality between passing this test and cycle
realizability is used.

The heights used here are `h=50,54,58,60`, all with `f+H<=b_1`;
the band argument also applies to an integer top at most b_1. The band
description uses `b_r=floor(F(1+(2/3)^r))`. L369's certified
sandwich encloses both F and the analytic floor `T=1/(exp(Lambda)-1)`, so
the tie-audited integers `b_r`, for `1 <= r <= 200`, also equal its printed
analytic band edges. A band is `(b_(r+1),b_r]`, intersected with the slice;
its candidates satisfy `x=-1 mod 2^(r+1)`. Empty intersections contribute
zero. Counting a residue `a mod M` in an integer interval `(l,u]` uses

    C(l,u;M,a) = floor((u-a)/M) - floor((l-a)/M)    (l < u),
    C(l,u;M,a) = 0                               (l >= u).

The conversion between the two enumeration geometries is itself checkable.
Writing `Q=2^90`, the least integer allowed by the safe keep inequality is

    theta_z = ceil(T_LO (3^z(Q+1)+2^z Q)/(2^400 3^z(Q+1))).

For these certified constants, `theta_z=b_z+1` for every `1 <= z <= 200`.
Within band r, `x >= theta_z` therefore holds exactly when `z >= r+1`.
All integers under consideration have `x+1 < 2^201`, so no larger z is
omitted. This gives pointwise agreement, rather than an inference from
matching totals alone. The arithmetic replay on the
[[research/g0_cycles/corner_slice_2e58_l369/doors/_index|door analysis]] checks
all 200 thresholds.

The complete partition is

    odd slice = pinch-excluded noncandidates disjoint-union candidates,
    candidates = certified candidates disjoint-union unresolved candidates.

At height `2^h`, the first line must account for `2^(h-1)` integers.
The second line needs an exhaustive enumeration or an equivalent coverage
certificate. A checksum of a printed total cannot establish either line.

For each candidate, walk the forced odd orbit
`y_0=x`, `y_n=(3y_(n-1)+1)/2^a_n`, where
`a_n=v_2(3y_(n-1)+1)`, and set `c_n=sum_(i<=n) a_i`, `d_n=c_n-n`.
The two sufficient exclusions are those in
[[theory/g0_cycles/L369_corner_slice_2e58/_proof|L369's certificate proof]]:

**DIP** exhibits `y_n<x` at a legal proper prefix `n<K`.

**BUDGET** uses `W_0=0`, `W_n=3W_(n-1)+2^c_n-2^n` and
`T_LO220=floor(F 2^220)`, with the strict integer inequality

    (W_n 2^100 + (2^d_n-1)(2^100-1)2^(n+1)) T_LO220
      > 3^(n+1) 2^100 (x 2^220-T_LO220).

For BUDGET the tail estimate requires `n <= K-172`. The reference scan
uses `n <= 3000`, which is safely within that range at this cell. A checker
must reconstruct the forced prefix and the certified constants, enforce the
range and depth, and verify the strict inequality or actual dip. DIP and
BUDGET may both apply; their label split is not a mathematical invariant.
A candidate surviving a depth cap remains unresolved.

The retained
[[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/_index|bounded
scanner supplies complete witnesses and a separate certificate checker]] for
the `2^50` and `2^54` slices. Its checker reconstructs the expected candidate
stream and rejects omissions, duplicates, out-of-range records and invalid
certificates. The retained pairs certify all 332 and 581,384 candidates,
respectively, with zero survivors and maximum certificate depths 67 and 138.
The complete accounting is
`562949953421312 = 562949953420980 + 332` and
`9007199254740992 = 9007199254159608 + 581384`, separating pinch-excluded
integers from certified candidates. The implementation separation shares the
certified-constant derivation and remains an author check, without a tier
change. A different certificate choice need not reproduce the depths or
DIP/BUDGET split. These retained finite products do not replay the `2^58`
record or establish the `2^60` exclusion.

## The product identity and the additive equation

[[theory/g0_cycles/L3_cycle_product_identity/_index|L3(i), the kernel-checked
product identity]], is about a nonzero-integer shortcut traversal
`x_0,...,x_n=x_0`, not necessarily a primitive cycle. Nonzero inputs remain
nonzero under T: an even nonzero integer has nonzero half, and `3x+1=0`
has no integer solution. Thus every denominator in the telescoping product
is legitimate, including on negative cycles. At an even step the ratio
`x_(j+1)/x_j` is `1/2`; at an odd step it is
`(3/2)(1+1/(3x_j))`. Multiplication yields

    1 = product_(j<n) x_(j+1)/x_j
      = (3^k/2^n) product_(j<n, x_j odd) (1+1/(3x_j)),

where k is the number of odd positions, counted with traversal
multiplicity. The equality is rational. No positivity, least-element
rotation, or minimality of n is needed. At `n=0` it extends to the empty
product identity; an actual cycle traversal still has positive length.

The corresponding additive expansion is
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2's cycle
equation (tier 1)]],

    x_0 (2^n-3^k) = rho_n,
    rho_n = sum_(i=1)^k 3^(k-i) 2^q_i,

where the q_i are the increasing odd-step positions. For an odd-start
corner traversal, compressing the even stretches gives letters a_i and
partial sums c_i. Every shortcut step contributes one halving, so
`n=A`, `k=K`, `q_i=c_(i-1)` and

    rho_A = sum_(j=0)^(K-1) 3^(K-1-j) 2^c_j = S(w).

L2 is therefore precisely the equation `x Delta=S(w)` consumed by L369.
L3(i) is the multiplicative telescoping of the same traversal. The latter
identity does not supply the candidate partition, integrality, minimum
order, or the crossing-prefix inequalities needed to exclude a candidate.
Formalizing it cannot by itself increase L369's exclusion height.

The retained
[L3 Lean construction](../../../../lean/Collatz/G0Cycles/L3_CycleProductIdentity/README.md)
preserves this domain and counting convention for positive-length traversals.
It proves the rational product over odd positions, with explicit nonzero and
return hypotheses and a bridge to L2's integer iterates and odd-step count.
The existing L2 definitions `Collatz.collatzTZ`, `oddStepsZ` and
`oddPositions` describe integer traversals; L1's positive finite-set cycle
encoding is not a replacement for the negative part of L3(i). The same
construction also proves L3's positive logarithmic bound (ii), approximation
form (iii), convergent window (iv) and negative-cycle flip (v), assembled as
`Collatz.L3.claim`. L3 stands at tier 0, kernel-checked and author-recorded:
its tier-2 promotion decision of 2026-09-14 no longer holds, because the Lean
subtree has changed since. None of the five clauses supplies the candidate
partition or crossing inequalities above.

## What an extension still needs

The next census, at `2^60`, has 47,934,314,122 first-order candidates.
An exclusion requires coverage of every one, together with the noncandidate
partition. L369 already covers the 1,042,488,102 candidates below `F+2^58`,
so it can be reused while certifying the 46,891,826,020 additional candidates
above that slice. The
[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/_index|rung record]]
describes an unscanned interval of 1,073,741,855 integers. Its length alone
does not specify the interval, and a count is not the surviving scan record.
Finishing only that gap would suffice only with its exact endpoints and
recoverable, checked coverage of the remainder. Otherwise new certificates
must cover the portion not already discharged by L369. No small-case scanner run
discharges this obligation.

A finite-band extension using crossings instead needs the precise firing
implication, a described finite family of phase cylinders, and integer
counts with endpoints accounted for. Every remaining integer must then be
excluded by further certificates or a new proved implication. The
[[research/g0_cycles/corner_slice_2e58_l369/doors/_index|bounded-start
threshold calculation]] simplifies the firing test when
`6 j_nu+150<=K-r`, uniformly through crossing depth 85 in its stated
domain; a deeper finite-cylinder cut must justify its position bound.
The threshold calculation supplies neither the cylinder census nor an
empty residual. The repaired whole statement of
[[theory/g0_cycles/L620_corner_crossing_survival_density/_index|L620 has two
examiner reports with mixed scope findings and no accepted grade]]. A whole-window or m = 92 conclusion also
needs the explicit window hypotheses; it does not follow from the
unconditional fixed-cell statement of L369 alone.
