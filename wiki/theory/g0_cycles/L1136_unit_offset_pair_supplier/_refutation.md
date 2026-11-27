---
name: theory/g0_cycles/L1136_unit_offset_pair_supplier/_refutation
desc: >-
  The normalized bipartite reduction, every infinite weight tail, and the surviving positive four-sum on an exact five-swap word.
tags: []
sources: []
created: 2026-10-24T20:05:22Z
updated: 2026-10-24T20:05:22Z
---

# theory/g0_cycles/L1136_unit_offset_pair_supplier/_refutation

***

Put $D=2^{485}-3^{306}$ and let $p_6(n)$ be the absolute integer with
all factors of 2 and 3 removed. All words below are reconstructed by
zero-based swaps of
[L1057's exact canonical input](../L1057_uniform_weighted_pair_certificate/evidence/assets/word.json).
They satisfy the full source-one recurrence
$2^{e_i}\rho_{i+1}=3\rho_i+D$ and have $x_i=\rho_i/D$.
Let $P$ denote an unshifted weighted pair and $U$ a state, literal
anchor, or shifted weighted pair, each nonzero with $H<1$.
For every nonzero integer numerator, $H(n/D)=p_6(n)/D$.

The all-weight reduction below consumes only the published estimates
and their elementary constants identified in
[[theory/g0_cycles/L1057_uniform_weighted_pair_certificate/_refutation|L1057's source specialization]].
Explicitly these are Bugeaud–Laurent Theorem 3 at the two rational
$p$-adic places with height allowances $(2,512)$, and Matveev
Corollary 2.3, display (2.6), on $(2,3,c/r)$ with allowances $(1,2,512)$.
The consumed numerical bounds are
$v_p(c-\varepsilon q^t r)<300000(\log t+12)^2$ and the real-logarithm
cutoff $t<10^{20}$ under the displayed size conditions. The necessary
large-axis valuations are 80 at 3 and 96 at 2. These statements are
conditional on those source theorems, whose proofs are not reproduced.
All word-dependent hypotheses and finite remainders are recomputed.

## Fixed inputs and counterexample

Let W be the canonical L1057 asset with, in order, the four swaps

    (155,147), (149,145), (185,135), (154,183).

Let Z additionally swap (184,173). These swaps are disjoint. Both words
have K=306,A=485,m=110 and the full conductor D defined by D=2^485-3^306;
gcd(A,K)=1 proves primitivity. The defining rotated sums were checked
independently of the recurrence implementation. Both words are positive
rational cycles, not integer counterexamples to L526.

W first refutes using normalization without further rescaling: every
nonzero c_i^eta +/- rho_j has p6 numerator at least

    121607796645701494575257999818586446035732088826180483992701515173090254665084041281687761637038349293500724688796362383382667114336712325990595 > D.

It nevertheless has the exact U certificate

    R=x_183-(8192/81)x_170-1,
    H(R)=74004638076617247054641408072040467742441687511457724305227184419216178591819037392287847746954800529692340312747213376397633292998961823189167/D <1.

The original-state P family was checked absent for all weights, with
spread bound 2^24, axis least positive residues
2076633104662309431844142956523015 and 19863449722696661129648,
real reduction eta>3823151/10^12 and cutoff 70. These statements retain
the published-source qualification.

Z defeats the unrestricted U repair as well. Precisely, for every i,j,
eta,epsilon in {-1,1}, a,b in Z, every nonzero value among

    x_i, x_i+eta, x_i-epsilon 2^a3^b x_j+eta

has H at least one, conditional on the published logarithm bounds used
below. Z also has no P certificate for any weights. This refutes
P-failure => U, and therefore the universal P-or-U supplier, even with
arbitrary signed weights, repeated indices and both literal offsets.
It does not refute P-or-Q-or-U or a family with further offsets or support.

### Why the affine check covers every weight

There are 355 distinct cores c_i^eta. Every core and original rho_j
exceeds D and is prime to 6. Their union has maximum below 2^510,
and maximum/minimum below 2^28. There is no equality c_i^eta=rho_j
in this example. Equality would be harmless in general: a nonzero
c(1-epsilon u) has H>=c>D because 1-epsilon u is an S-integer.

For each anchor, division by its signed smooth part maps the full U
weight set bijectively onto comparisons

    (c-epsilon 2^a3^b r)/D, c in the core set, r in the rho set. (13)

This proves the bipartite reduction; no pair of anchors is substituted
for an allowed anchor/original pair. The source argument is applied to
every unequal cross ratio and to both orientations, not only to the
original rotation set.

For a=b=0, exhaustive signed cross comparisons have minimum numerator

    133211981739530765138363523056285802759650590261124341128361283807464196688380532367404346620775273850168471788462348272888228330216499822748857 > D.

For a nonzero pure axis, clearing denominators gives both c +/- q^t r
and q^t c +/- r. All t<=128 for q=2 and all t<=64 for q=3 were checked;
the minimum H is exactly one on each axis. The heights still allow
log A1=2, log A2=512 in the same Bugeaud-Laurent specialization. The
bound 300000(log t+12)^2 again excludes t>=10^12. The spread 2^28
is well below both large-axis half-power thresholds, so every remaining
possible 2-axis certificate requires valuation at least 80 at 3, and
every remaining 3-axis certificate requires valuation at least 96 at 2.

The exact cross ratios, signs and both orientations have no corresponding
discrete-log residue in [129,10^12) or [65,10^12), respectively. Their
least positive residues are

    976658333950343421486089310035361,
    27592402028974079898643.

Both modular periods exceed 10^12. This excludes every pure-axis tail.
All unequal cross ratios are multiplicatively independent of the axis
prime: their numerator and denominator are 6-units, so dependence on 2
or on 3 would force ratio one, already separated above.

For same-sign mixed exponents, the cleared numerator is a 6-unit. A
certificate would require its absolute value below D, and the larger
weight must be below 2^29. The full 28-by-28 positive rectangle in both
orientations covers this possibility; its minimum H is exactly one.
Positive signed sums cannot certify because each summand already exceeds D.

For opposite mixed signs write the positive exponents as a,t. Both
orientations have |a-t log2 3|<29 and a<2t+29. Matveev with the unchanged
height allowance gives the same t<10^20 cutoff; log(2*10^20+29)<62.
With the rational approximation p=3864812267597295609689840565, q=2438425051595107335801557824, every unequal cross
ratio mu=log2(c/r) has certified margin

    ||q mu|| - 10^20 |q log2 3-p| > 277961/10^12.

This works for the reversed ratio too since the distance is even in mu.
The displayed margin gives 3^73 eta>3q, excluding all t>=73. Every
t=1,...,72 and a<=2t+29 was checked in both orientations. The minimum
H is exactly one. Together these cases exhaust Z^2 and both signs in
(13). They prove the stated qualified all-weight absence, not merely a
finite exponent search.

The original P set was checked separately with spread bound 2^24.
Its axis least positive residues are
53167837843210573438497499649752 and 1208179730439932625250287;
eta>3987647/10^12 and cutoff 70 close its real tail. All finite
remainders were rerun. No logarithm source theorem is claimed to have
been independently proved or audited here.

### The surviving positive certificate

Z has a Q certificate at phases (151,159,169,170) and M=41472=2^9 3^4.
Writing N for the sum of their four numerators, N is positive,
M divides N and N<MD. Its full smooth factor is 13436928, and

    H(N/D)=268124177920396996330638212627666303310735654197456461436487715594090343333294147049452893648335056140162531688114506786452149984469627839009/D <1.

This lies strictly between 0.00262698 and 0.00262699. The local forward/backward CRT residues agree
with every exact phase residue; the complete lifted one-state transfer
also agrees. The global retained envelope, combined by the minimum-pair
table without supplied witness indices, finds this quartet with upper sum

    3175868684684980133056967736248282114464159842320998628075010457433120387891200/
    89907201863535854420702290135762284537312963394702682637089810488324824507
      <41472.

Thus even the positive-envelope mechanism passes this new hard instance.
It has not acquired a uniform selection proof from that success.

## Integrality, controls and remaining selection

Every expression in the statement, when evaluated on one integer orbit,
is in $\mathbb Z[1/6]$. Every nonzero such expression has positive
integer norm, independently of signs or positivity. This explains both
the integer consumer and preservation of the eight control cycles:
positive trivial $3x+1$, negative $3x+1$ through $-1,-5,-17$, positive
$3x-1$ through $5,17$, and positive $5x+1$ through $13,17$.
The evidence also checks the affine identities with their actual
multipliers and offsets. Zero expressions are excluded throughout.

Failure of both $P$ and $U$ implies only a lower separation statement:
if a nonzero cleared weighted (possibly unit-shifted) numerator $N$
is divisible by a smooth $M$, then $|N|\ge MD$. For unweighted
comparisons this applies to the zero and $\pm1$ shifted residue classes.
No implication from that separation to a positive four-sum below its
modulus has been proved. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/complementary_transfer/_index|uniform residue-height selector]]
is still missing. Restricting a certificate supplier to hypothetical
nontrivial positive integer cycles is target-equivalent, not a proved
strictly weaker keystone.
