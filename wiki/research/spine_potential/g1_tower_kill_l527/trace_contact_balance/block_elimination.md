---
name: research/spine_potential/g1_tower_kill_l527/trace_contact_balance/block_elimination
desc: The full subfield kernel has exact integral transport, but tested Schur closures accumulate correction rank and odd denominators.
tags: []
sources: []
created: 2026-10-29T06:20:51Z
updated: 2026-10-29T10:08:48Z
---

# research/spine_potential/g1_tower_kill_l527/trace_contact_balance/block_elimination

***

[[theory/g1_tower/L11746_subfield_contact_transport/_index|L11746]] gives the source-specific integer lattice L with
pK_(h,Q) subset F L subset K_(h,Q), p=2^(k-1), and both complete metric
bounds. The test uses E=2F and ED_s=2^k I, which is the same construction
with one extra explicit factor two. [[theory/g1_tower/L11750_proper_subfield_contact_collapse/_index|The full proper-subfield collapse theorem]]
proves F L=pK_(h,Q) and L=D_s K_(h,Q) for k>=7. Its proof uses both
untouched boundary intervals and applies to every proper subfield. Removing
the common scalar returns the original full lattice; it supplies no new
evaluated direction. Quantitative geometry remains a separate question.

## The coupled cuts do not disappear under inversion

With E_I injecting the original input coordinates, the first cut has rational
parameterization z=p^(-1)D_s E_I x. The integral parameterization instead
satisfies

    (pN-2s_c P_c F)D_s E_I x=p C E_I x.

Thus block inversion returns the original contact matrix times p. It proves
no smaller-order height recurrence. A proposed estimate such as

    H(r)<=2^(r/2) H(r/2)+O(2^r sqrt(r))

would be sufficient on a genuinely closed class of induced blocks, with all
contents and metrics included: summing its normalized version would give
H(r)=O(2^r sqrt(r))=o(r2^r). Neither closure nor that estimate is proved.

## Exact Schur witnesses

Group rows and Q columns by residue modulo n=2^k+1. For a square pivot P,
the retained Schur matrix is S=A_rem-A_(rem,piv)P^(-1)A_(piv,rem).
Every rational denominator and full numerator gcd is retained. The result
also agrees exactly with elimination using the combined original pivot.

At T=255, the first pivot uses rows 170,187,204,221,238 and columns
1,18,35,52,69. Its determinant is -16, and its inverse has denominator 2.
On rows 172,189,206,223,240 and columns 86,103,120,137,154 a surviving
block is

    [0 0  0 0 0]
    [0 0  0 0 0]
    [0 0  0 0 0]
    [0 0  0 0 0]
    [0 0 -4 4 0].

Its subtracted correction has rank 5. Closure within scalar multiples of
clean or flipped sign blocks is false for this elimination.

A repair allowing just a rank-two Toeplitz boundary correction also fails.
For adjacent original indices define Delta(S)_(i,j)=S_(i+n,j+n)-S_(i,j).
Successive maximum block displacement ranks are 2,4,5,5,... at T=255 and
2,4,6,8,10,12,14 at T=1023. At the latter seventh step, rows
542+33i (0<=i<14) and columns 33j (0<=j<16) give a rank 14 displacement
matrix in row fiber 14 and column fiber 0. The pivots use row fibers 0,...,6
and column fibers 1,...,7. Every entry and the rank are recomputed exactly.

Odd factors occur in complete Schur denominators: the fourth denominator at
T=255 is 29, and the third at T=1023 is 54. Clean dyadic content alone cannot
be applied to the new matrices. The correction class grows under this pivot
rule; neither unbounded growth at every order nor failure of every pivot rule
is established by these finite witnesses.

## Full lifts and their native prices

All 17 fiber eliminations at T=255 give 58 primitive contact lifts. Each lift
clears its whole coordinate denominator, divides by its whole coefficient gcd,
restores R, and checks every contact equation. Their complete Euclidean norm
logarithms range from 161.85126358 to 169.12359549. The first two have nonzero
cross at both prescribed clocks. Their original-bank margin pairs are
(1251,1251) for either ternary sign and (-3182,-3184) for multiplier 5.

These finite paid lifts are much larger than the full reduced basis. Their
size does not lower-bound the directly reduced output. The open link is a
source-specific lift or recurrence with o(kT) complete height, allowing the
actual growing correction class or a different integral elimination.
