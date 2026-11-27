---
name: research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/mixed_pell_balance
desc: |
  Positive balance replaces the sign-changing Pell exception; exact junction searches and complete conditional cones isolate the remaining cyclic realization.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T05:21:12Z
---

# research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/mixed_pell_balance

***

The target remains exclusion of every nontrivial positive ordinary unit-3 cycle.
This branch tests whether literal Pell deflation supplies a useful new balance
inside the support fixed from such a source. Every result here is author-recorded.
The exact finite rows and certificates are rebuilt by
`wiki/theory/g0_cycles/unit_support/L7890_positive_mixed_pell_balance/evidence/main.py`.
The earlier [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/augmentation_constraints|augmentation analysis]]
supplies the two full characters and the formal junction question. The literal
fixed-seed alternative is developed in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/fixed_seed_integrality|the separate integrality sketch]].

## The mixed-index link

For a hypothetical pairwise-coprime source whose full Pell indices are all odd
and greater than one, write

\[
 n_i=u_iW_{j_i}(6u_i+1)^2,
 \qquad n_{i+1}=v_iV_{j_i}(6u_i+1)^2,
 \qquad3u_i+1=2^{a_i}v_i.
\]

[[theory/g0_cycles/unit_support/L7890_positive_mixed_pell_balance/_index|L7890 excludes every opposite-sign junction in a dependence]].
Every surviving relation gives positive rational multiplicities
$\lambda_{i-1}\operatorname{val}(v_{i-1})=
\lambda_i\operatorname{val}(u_i)$, hence actual nonnegative integer balance
after clearing coefficients. The formal pattern
$N=(3,4,4),U=(1,4,0),V=(1,0,2)$ with $N=U+2V$ is excluded by growth
of literal Pell factors. It remains a valid formal-vector relation, not an
ordinary source.

For $\lambda_i/\lambda_{i-1}=r/s$ reduced, the remaining endpoints have
$u_i=g^s,v_{i-1}=g^r$, with $r,s$ odd and $g>1$. They must obey

\[
 \begin{aligned}
 r>s:&\quad W_j(6g^s+1)=g^{(r-s)/2}V_J(2^{a'+1}g^r-1),\\
 s>r:&\quad g^{(s-r)/2}W_j(6g^s+1)=V_J(2^{a'+1}g^r-1).
 \end{aligned}
\]

They also obey $(r-s)v_p(g)=2(v_p(j)-v_p(J))$, the associated index
divisibilities, $g\le\max(j,J)$, all literal successor equations and cyclic
coefficient return. At least two unequal ratios, in opposite directions, are
required. A matched endpoint has unequal indices and
$2u\mid j-(-1)^{(J-1)/2}J$. None of these necessary conditions supplies a
cycle. Simultaneous compatibility is **open**, not refuted.

Both scalar characters remain necessary. If the deflated balance has mean
$\mu=\sum\lambda_i a_i/\sum\lambda_i$, its aggregate full ratio vector
belongs to the old span exactly when $\mu=A/k$. A changed mean raises a full
ratio direction even though it is balanced away from 2 and 3. Merely changing
the mean does not ensure an integral normalization or the direction of a
descent contradiction.

## Exact first tests and their limits

The inverse inequality
$(2X-1)^H\le V_{2H+1}(X)<(2X)^H$ recovers a candidate $X$ from an
integer root; every surviving candidate is checked in the full recurrence.
For odd $j,J\le1001$ prime to 3, the matched-junction divisibility leaves
167,568 candidates. For odd $5\le g\le1001$ prime to 3 and unequal coprime
odd $r,s\le9$, the proportional divisibilities and congruences leave
516,213 candidates. Of the combined domain, 430 pass the required incoming
power-of-two parameter test and none passes the exact factor equality.
There are 4,851 planted inverse checks. This is a finite exclusion only.

A second exact test takes every odd $u\le20000$ prime to 3 and eligible odd
$J\le61$, and separately every such $u\le50,J\le301$. It asks whether
the lifted output $vV_J(6u+1)^2$ is itself an eligible odd lifted input.
The target equation is $6n'+1=T_j(6u'+1)$. For $y\ge7,j\ge2$,
$(2y-1)^j<2T_j(y)<(2y)^j$: the lower bound follows from
$y+\sqrt{y^2-1}>2y-1$, and the upper follows by induction from the
Chebyshev recurrence. Thus the tested neighboring integer roots include every
candidate. The bound $j\le\operatorname{bitlength}(6n'+1)$ follows from
$T_j(y)>2^j$. The two domains make 722,189 and 20,437 exact equality tests,
with no hit; 500 planted inverse instances pass. Inputs are not assumed
fundamental, so the searches include the fundamental subdomain. No unbounded
conclusion follows.

The helper also rebuilds 1,596 literal lifts, 18,480 equal-index comparisons,
and all 48 opposite-sign dependent pairs in the retained three-coordinate
valuation box. Their growth inequality fails by a factor at least 68. These
checks support the proof; they do not replace it.

## Primitive loss primes can overlap

Existence of a primitive prime in one loss factor does not imply disjoint loss
sets. Set

\[
 g=7,\quad s=3,\quad r=1,\quad j=65,\quad J=77,\quad a'=4,
 \qquad W=W_{65}(2059),\quad Z=V_{77}(223).
\]

The fundamental ordinary rows are $343\to515$ with exponent 1 and
$37\to7$ with exponent 4. At retained prime 7, $v_7(j)=0$ and
$v_7(J)=1$, as required. The necessary endpoint congruence holds.
Prime 131 divides both factors. Its first odd $W$ index is 65; its first
odd $V$ index is 11, which divides 77. Both lifted ordinary equations and
fundamentality of the two bases are checked exactly by the shared padding
evidence. However $Z\ne7W$: the proposed junction states differ.
This refutes only primitive-prime-existence-to-disjointness reasoning.
A theorem controlling all factors remains unproved.

## Exact local separation limits

[[theory/g0_cycles/unit_support/L10153_local_pell_screening/_index|Fixed congruences and fixed relative-height accuracy admit arbitrarily large unequal literal junctions]].
The same claim has a common prime 181 primitive at both full indices 13 and 91,
with the retained-prime and endpoint conditions satisfied but the full equality
false. [[theory/g0_cycles/unit_support/L10154_pell_quartic_denominators/_index|The norm and quartic reduction preserves the exponential-precision target]],
while its tested rational correspondence leaks denominator primes. The
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_separation|exact-junction analysis]]
retains the complete system and the limits of each local repair. None of these
controls refutes simultaneous compatibility on the unknown periodic source.

## Full nonnegative cones on the indicated finite closures

The signed product/deflation procedure tests integer membership in the actual
ratio-generator lattice, accepts literal eligible unit rows and adjoins
literal Pell reductions. Every adjoined column in these tests raises rank;
an unhandled dependent lattice refinement is rejected. Support-universe
completeness remains conditional on L7856 section 3, distinct from its
separate counting injection. Every displayed finite-list cone has exact
rational certificates independent of that completeness premise.

| Original inputs | Final signed rows | Positive balance means | Negative balance means |
| --- | ---: | --- | --- |
| multiplier 3, positive 1 | 2 | 2 | 1 |
| multiplier 3, negative 5,7 | 2 | no rows | 3/2 |
| multiplier 3, negative 17,25,37,55,41,61,91 | 13 | none | 11/7 |
| multiplier 5, positive 1,3 | 3 | 5/2 | 2 |
| multiplier 5, positive 13,33,83 | 3 | 7/3 | no rows |
| multiplier 5, positive 17,43,27 | 3 | 7/3 | no rows |
| multiplier 3, positive 65,49 | 3 | none | none |
| multiplier 3, positive 13,5 | 4 | 2 | 1 |
| multiplier 3, positive 31,47,71,107 | 4 | none | no rows |
| multiplier 3, positive 7,11,17,13,5 | 21 | [21/13,2] | [1,3/2] |

Here "none" means no nonzero nonnegative balance, while intervals describe
all means of rational or real normalized occupations. For a finite row list,
let $B$ be its matrix of away-prime output-minus-input valuations. A positive
separator $wB_j\ge1$ excludes nonzero nonnegative balance. Otherwise, for
each extremum, the retained rational primal vector $x\ge0$ satisfies
$Bx=0,\mathbf1x=1$; a rational dual vector gives the matching objective
bound on every column. These inequalities are checked exactly. Convexity
supplies the interval between the extrema. No integral cycles are inferred.

The five inputs from 7 specify exactly the path ending at 1. Its initial
product coset has eight rows. Splitting $5\to1$ adds the positive fixed row;
splitting that adds the negative fixed row. The successive ranks are 5,6,7.
The final 21 rows are the entire eligible set on $\{2,3,5,7,11,13,17\}$,
conditionally. This is later-generation occupation in the trivial basin.
On the full negative-17 support beyond its generated closure, negative means
range from 1 to $30/19$. The two negative-5 rows have changed mean defect
$7\cdot3-11\cdot2=-1$, but neither is generated by the closed negative-17
operation. Availability, generation and occupation are different claims.

The shared-prime eight-row set consists of positive multiplier-3 inputs
$2375,3563,5345,4009,3007,4511,6767,3214483$. The last gives
$3214483\to4821725$ by the retained five-factor identity. All full Pell
indices are 1, scalar rank is 7, and the support has 15 primes. In prime order
$(5,7,13,19,31,67,97,101,211,347,509,1069,10151)$ the functional
$(0,0,4,-1,3,5,0,0,3,0,0,1,6)$ is at least 1 on every output-minus-input
column. No nonzero nonnegative balance exists on this exact eight-row set.
It is not asserted to exhaust every accepted product.

## Consequence for the sketch

Growth eliminates the formal sign-changing route. Proportional mixed-index
junctions survive as a precise open condition; the primitive overlap prevents
one proposed shortcut. Neither finite closure saturation nor the eight-row
separator refutes a periodic-source theorem. The literal fixed seed supplies a
positive charged balance without first forcing a nonfundamental parent, so it
moves the active gap to normalization integrality. The broader accepted-pair
count supplier and the shared-prime/later-generation branches remain open.
