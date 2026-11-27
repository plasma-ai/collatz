---
name: theory/g1_tower/L12557_selected_quadratic_certificates/_proof
title: Finite certificate reduction and coverage
desc: |
  Exact sources, saturated integer kernels, selected cosets, boundary periods and finite control domains for the retained witnesses.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Finite certificate reduction and coverage

***

The assertion is finite and is proved by the retained exact inputs and
the explicit replay below. It has author standing. No independent
examination or asymptotic conclusion is inferred from running the code.

## Sources and coverage

The full normal space is A=P0+P1 X+P2 X^2 with deg P0<=m-1,
deg P1,P2<=m-2 and contact 2m-2 against the complete source F. Every
form retains all 3m coefficient slots, with its two forbidden top
coefficients zero. Norms use weight rho^a, rho=2/3.

The unit and primitive sources are the fixed positive integers `exit`
in [sources.json](evidence/assets/sources.json), plus their complete
alternating even/odd block lengths. Their names `unit327` and
`primitive5152` refer to the binary lengths of these starts. Every
prescribed parity and the source identity are checked through the entire
listed word, not just the coefficients needed for a chosen form. The
series coefficients below odd index 140 include every even letter in
each block. Each start remains unchanged across both m values.

The other four sources are determined without stored coefficient tables:

- Half-clock: R_j=j(j+3)/2, E_j=1+floor(R_j/2), E_-1=0,
  c_(R_j)=2^E_j-2^E_(j-1), with other coefficients zero.
- Unit resets: c_(R_j)=2^j, with other coefficients zero.
- Actual x0=27: follow the positive shortcut map and deposit 2^E at
  odd index O for every even input; C=28.
- Bounded nonliteral source three: y0=-3, c_k=1 for odd y_k and 2
  otherwise, y_(k+1)=3(y_k-c_k)/2; C=3 in its dyadic value identity.

Only the two formal words have no actual integer source assumed. The
bounded digit word is not literal. The finite actual prefixes do not
establish an infinite actual H1 orbit.

## Full lattice and selected classes

Eliminate P0 by exact integral low-coefficient completion. The high
matrix M has rows m<=ell<=2m-3 and columns (j,a), j=1,2,
0<=a<=m-2, with entries [z^(ell-a)]F^j. Compute H=U M^t with U
unimodular. The zero rows of H give the whole integer kernel: every
integer relation transports by U^(-1), and independent nonzero HNF
rows force its remaining coefficients to vanish. The replay checks
U M^t=H and det U=+/-1 before using those kernel rows. No rational
nullspace is silently cleared to a proper sublattice.

The head ideal is the gcd of h(A)=-[z^(m-1)]P0 on that entire basis.
The congruence I_A=-2^(m-1)h(A) modulo three holds for every integer
C because all positive-X terms have smaller z-degree. In the primitive
source the head is zero modulo three. Its entire source-image ideal
has ternary valuation one; I_A/3 modulo three is the selected repair.
For all other ternary fixtures the selected character is the head.

| Source | Head ideals, m=33,43 | First binary image valuations, m=33,43 |
| --- | --- | --- |
| Unit source | 4, 8 | 70, 92 |
| Primitive source | 12, 12 | 68, 88 |
| Half-clock | 64, 256 | 83, 109 |
| Unit resets | 8, 16 | 73, 95 |
| Actual x0=27 | 16, 32 | 81, 107 |
| Bounded nonliteral source three | 1, 1 | 64, 84 |

For a literal prefix of length L=140, the omitted tail has valuation
at least L+E_<(L). The bounded digits use precision L. Evaluate the
whole integer basis at the prefix residue; the minimum valuation is
strictly below that precision in every case, proving the displayed
infinite-word character. For the fixed sources it is also checked
directly at -C. Every escaped coefficient through k_m participates
in the checked jet formula. The coefficientwise minima for half-clock
are 78 and 102, strictly below its image valuations 83 and 109; the
first possible coefficient shell is therefore identically zero on
the whole lattice.

For each q=3 or 2, a stored integral selected primal P and a rational
weighted dual d are verified against a newly reconstructed whole basis:
<d,A>=chi(A)/q modulo Z for every basis member. Thus every coset
element has norm at least 1/(q||P||_2), while this d supplies the
upper bound. The exact norm squares, not their printed logarithms,
certify 1/(q^2 p)<=delta^2<=s. The checker retains all head costs,
verifies full primitive content and evaluates at the unchanged source.
These bounds do not claim primal or dual optimality.

## Boundary and alternative construction certificates

The four boundary cases are half-clock and bounded nonliteral source
three at m=33,43. They retain an exact integer extension and rational
contact multiplier for the original dual; the replay checks both
endpoint difference identities and each full constant staircase block.
It then checks the complete low-head freeze and its squared norm loss.

For the tail matrix T, the retained H and reduced left inverse L
satisfy T=BH with B integral, LB=I and LT=H. These are both inclusions
needed for the full period lattice; merely taking integer periods
would be insufficient. The indices are 2^276 and 2^500 for half-clock
and one for the bounded digits. The projector I-BL has its exact
idempotence, contact, selected completed row and maximum weighted row
norm checked. Expensive unreduced selected row witnesses are retained
as well, with their complete content. The reduced rows are primitive;
the unreduced bounded-digit m43 row has content 298926099850252187.
No content division is applied to the projector identity itself.

The split-ray domain is half-clock, unit resets, unit source, x0=27
and the greedy 0/1 digit control at m=33,43,56. The latter uses
y0=-3, c_k=y_k mod 2, y_(k+1)=3(y_k-c_k)/2; no infinite-gap or H1
claim is made for it. Four deepest eligible truncations below m/2
are used, except the unit source at m33, where only three exist.
For each certificate the full integer lift into products
(X-p_i)(X-p_j) is multiplied out. Its evaluated weights are a positive
last-coordinate ray, all other weights zero; its full normal contact,
content and primitive polynomial are checked. The half-clock
representation, zero-polynomial and true form ranks are also recomputed.
The monomial-determinant domain replaces the greedy digits by bounded
1/2 digits and keeps the other sources and orders. Each full determinant
is a nonzero integer times z^(2m-2), all three rows fit the caps, and
their specialized images have rank three. Neither construction's large
upper price is a lower bound for the full normal lattice.

Finally the whole normal kernels at m=8 are evaluated at the native,
signed and quinary rational source roots. Each source image is zero.
They therefore admit no first nonzero binary source character. The
negative quinary closing margin and Delta(M)=9(M-7)/4096 are unchanged.

## Replay and limitations

Run [evidence/main.py](evidence/main.py) with the command on the claim
card. It uses only Python integers, rational arithmetic, python-flint
integer HNF and exact polynomial arithmetic; floating logarithms only
check the displayed diagnostics. It performs no lattice reduction or
optimization and reads no private paths. A failed obligation exits
nonzero even under `python -O`. [The evidence page](evidence/_index.md)
documents input provenance and storage.

The file set is sufficient for a fresh clone to check every retained
selected vector and dual. It gives no all-order head presence, no
cofinal selected price, no integer realization of the infinite formal
words, and no proof or refutation of L527.
