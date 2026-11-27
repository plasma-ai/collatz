---
name: research/models_computation/moving_scale_hubs/pair_repair
title: "Complete incoming paths and the remaining masked pair count"
desc: "Exact cap, branching, residue, ancestry and mask tests identify the complete joint cut estimate still needed for boundedness."
created: "2026-10-26T21:01:45Z"
updated: 2026-10-26T23:13:37Z
---

# Complete incoming paths and the remaining masked pair count

***

The
[[research/models_computation/moving_scale_hubs/_index|whole-target sketch]]
reduces boundedness to a complete upper-exit count. The useful new object is
the sum of costs on the two paths before their first common odd vertex,
with the common suffix removed. This page records exactly which simpler
counts fail and which repaired count remains open.

## Unit entrances after the chain cap

In \([A/2,2A)\), each odd first-boundary class is a chain. For every
integer cap \(h\ge1\), its total excess satisfies
\(\sum_b(w_A(b)-h)_+\le2^h((3A/4)/3^h+1)\).
This permits all excess to be concentrated at one future exit and still
gives the subcritical cap bound of
[[theory/models_computation/moving_scale_hubs/L5416_unit_entrance_cap/_index|L5416]].
The remaining sources are actual distinct lower endpoints, each counted once.
No arbitrary supported test vector is substituted for the full source set.

At \(A=131072\), the selected \(3x+1\) population has excess masses
\(978,70,4\) above caps \(1,2,3\). For all odd annular sources the
excess at the proof's logarithmic cap is \(21\). Thus the finite cap
tests include nonzero residuals; they do not merely check empty tails.

## A wider strip branches on the actual support

At \(A=128\), selected starts \(145,129\) first dip at \(41,55\).
The two paths

\[
41,62,31,47,\qquad 55,83,125,188,94,47
\]

first meet at \(47\) and share the first upper exit \(350\) at
boundary \(256\). In the wider strip \([16,256)\), the compressed
odd predecessors \(31,125\) enter \(47\) with inverse exponents
\(1,3\). Both carry actual source mass. The degree-one premise
needed to repeat the original cap is false.

The exact next first-dip split remains valid. At \(A=2048\), cutting
at \(A/8\) splits \(J=2220\) into diagonal \(154\) and cross term
\(2066\), with \(43\) of \(56\) surviving endpoints dipping below
that cutoff. Cutting at \(A/32\) still leaves cross term \(1486\).
A smaller lower cutoff does not change the final upper boundary.
The repair must count branching and the complete future label.

A larger-first descent also leaves a terminal term: \(55\) reaches
\(350\) without falling below \(41\), although \(41\)'s path merges
with its already traversed stem at \(47\). An exited stem cannot be
discarded. Separately, the component with upper label \(350\) has
minimum \(27\), yet \(97\) reaches \(350\) without visiting \(27\).
The whole component is not its least point's boxed predecessor tree.

## Shared root residues are not independent

Two inverse odd words of lengths \(h,l\) constrain a single common
root modulo \(3^{\max(h,l)}\) when compatible. Their moduli do not
multiply. The actual \(41,55\) example has

\[
b=(8v-7)/9,\qquad c=(32v-19)/27.
\]

Both are integral exactly when \(v\equiv20\pmod{27}\); among odd roots,
\(v\equiv47\pmod{54}\). The family \(v=54t+47\), \(t\ge0\),
gives \(b=48t+41\), \(c=64t+55\), with disjoint incoming paths
before \(v\). Thus the joint density among odd roots is \(1/27\),
not \(1/243\). The evidence checks fifty members and the exact residue
condition. A joint congruence estimate remains possible; a product of
independent branch densities is ruled out.

## Complete distance retains both ancestry and long arms

Let \(Z\) be the ordered-pair distance of
[[theory/models_computation/moving_scale_hubs/L5418_exit_pair_distance/_index|L5418]].
With \(h(v)\) the arriving source count and \(g(v)\) its component's
total source count,

\[
Z=2\sum_v\omega(v)h(v)(g(v)-h(v)).
\]

An equivalent expansion charges the complete incoming length at the first
meeting. If \(s(v)\) is the unit source indicator and
\(\ell(v)\) is total length before \(v\), then

\[
\begin{aligned}
h(v)&=s(v)+\sum_{u\to v}h(u),\\
\ell(v)&=\sum_{u\to v}(\ell(u)+h(u)\omega(u)),\\
Z&=2\sum_v\sum_{u\to v}
   (h(v)-h(u))(\ell(u)+h(u)\omega(u)).
\end{aligned}
\]

The source term handles ancestry pairs. At \(A=128\), the occupied
edge \(55\to83\) has a positive cut term \(1/8\), although \(83\)
has no other occupied child and is not a source. The accumulated-length
formula carries the length to the later merger at \(47\); it cannot
be replaced by an immediate-sibling count.

The following exact values use selected \(3x+1\) sources. The last three
columns count unordered distinct pairs; \(J\) counts both orientations
and includes the diagonal.

| \(A\) | \(J\) | \(Z\) | Ancestry pairs | Branch pairs | Pairs with an arm beyond \(\lfloor\log_3(2A)\rfloor\) |
|---:|---:|---:|---:|---:|---:|
| 128 | 9 | \(5/8\) | 1 | 2 | 0 |
| 512 | 102 | \(815/64\) | 35 | 10 | 30 |
| 2048 | 2220 | \(88617/256\) | 313 | 769 | 875 |
| 32768 | 2450 | \(165259/16384\) | 471 | 583 | 484 |
| 131072 | 7360 | \(677867/65536\) | 1555 | 1488 | 1090 |

At \(A=2048\), \(153\) pairs have both arms beyond that depth;
at \(A=131072\), \(108\) do. The largest incoming arm lengths are
\(41,44\), respectively. A logarithmic root-cylinder cutoff leaves
these actual pairs uncounted.

## What integer spacing supplies, and what it does not

L5418 proves

\[
J\le\frac{3A}{4}(1+4A\eta)(1+2A\eta)+\frac Z\eta
\quad(0<\eta\le1/4),
\qquad
J\le\frac{25}{4}A(1+Z)^{2/3}.
\]

Short distance makes the multiplicative error on the two incoming paths
small; ordinary integer spacing then counts the possible other endpoint.
The complement is bounded by \(Z/\eta\), so no long-time term is omitted.
This would consume an exponent below \(27/64\) for \(Z\). The
constant-one guess \(Z\le A^{3/8}\) fails at \(A=512,2048\);
an eventual version with an unspecified constant is not refuted.

The
[[theory/models_computation/moving_scale_hubs/L5419_branched_distance_floor/_index|three-branch lower bound]]
is a better consumer: it needs only an upper exponent below \(41/32\).
The concrete masked target \(Z=O(A^{163/128})\) is implied by the
earlier \(J=O(A^{81/64})\) target through \(Z=O(J\log A)\).
No converse or strict separation is known.

## The upper-exit mask cannot be deleted

For \(w=1\), the distinct odd inverse roots \(5,341,21845\) are all
\(2\pmod3\) and reach \(1\) by disjoint odd arms. The same boxed
construction gives an unmasked pair-distance lower bound of order
\(A^{41/32}/(\log A)^2\) at adjacent heights inside this known
bounded basin. Those terms are correctly killed by the original upper mask.
Thus no subcritical power estimate can hold for the nonnegative extension
that includes them. The proof is the final part of L5419.

This refutes mask removal, not the masked target. A repaired upper proof
must retain the common future reaching \(2A\) while controlling the
two incoming arms. The open count is

\[
\sum_{r=0}^{\log_2(2A)-1}2^{-r}C_A(r),
\qquad
C_A(r)=2\sum_{\substack{2^r\le v<2^{r+1}\\v\ {\rm odd,\ upper\!-\!exiting}}}
 h(v)(g(v)-h(v)).
\]

## First tests, next link, and controls

The
[[research/models_computation/moving_scale_hubs/evidence/_index|evidence]]
checks 72 complete finite graphs: twelve dyadic heights \(2^6\) through
\(2^{17}\), three maps \(3x+1,3x-1,5x+1\), and selected versus
all-annular-odd sources. Both distance identities, direct pair enumeration,
several rational spacing thresholds and the optimized bound are checked.
The selected \(3x+1\) probes \(J^{64}\le A^{81}\),
\(Z^{128}\le A^{163}\), \(Z\le A\), and
\(C_A(r)^{64}\le A^{81}2^{64r}\) pass on this finite range.

The selected \(5x+1\) set is empty; the all-annular control keeps its
identities nonvacuous. At \(A=131072\), selected \(3x-1\) gives
\(J=6836,\ Z=525953/65536\), while all-annular \(5x+1\) gives
\(J=28307,\ Z=8816511/4096\). No trace is called divergent.

Separate explicit integer tests use six Mersenne prefixes with
\(t=128,160,200,240,300,400\) to check three disjoint cones and
finite upper exits. Four tests at \(A=2^{80},2^{96},2^{128},2^{160}\)
check the three bounded roots and their cycle mask. These sample paths
validate the construction, not the asymptotic floor cardinality.

The next link is the joint cut estimate with its mask intact, or the
equivalent accumulated-length estimate at first meeting. Per-band control
\(C_A(r)\le C A^{81/64}2^r\) is a concrete sufficient version
whose finite first test survives. The fixed roots in the bounded-basin
obstruction and the rare Mersenne fibres remain necessary stress tests.
No argument so far supplies this upper bound, and no exact obstruction
refutes it.


## Separate sufficient branching consumers

The [[research/models_computation/moving_scale_hubs/branching_repair|branching repair]]
defines two different observables with their own lower consumers. One removes
source-ancestry pairs while retaining every branch arm length. The other uses
a constructive short fertile boxed subset to justify a finite arm cutoff and
weights the first meeting itself. These do not delete terms from the original
distance identity. The complete upper-exit mask remains in both; their upper
estimates, as well as the original masked cut estimate, remain open.
