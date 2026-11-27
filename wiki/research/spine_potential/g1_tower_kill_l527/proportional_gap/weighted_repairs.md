---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/weighted_repairs
desc: Exact failure points for the unweighted price model, centered congruence simplification
  and combined-source interpolation repair.
tags: []
sources: []
created: '2026-10-27T16:00:00Z'
updated: '2026-10-27T16:00:00Z'
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/weighted_repairs

***

The [[research/spine_potential/g1_tower_kill_l527/proportional_gap/weighted_escape|weighted source construction]]
keeps the same two root windows while changing the norm and using only
five descent conditions. It therefore needs no general inference that a
negative unweighted price forces a different auxiliary family.

## The unweighted price has limited scope

Put $\alpha=\log_2 3$, $\beta=\alpha-13/10$. For $m=\mu h+O(1)$,
$\mu\ge2$, the unweighted count with five equations gives the sufficient
margin coefficient

$$F(\mu)=\frac{13}{20}(\mu+1)^2-\frac{13}{5}(\mu+1)
-\beta(2\mu+1)-\alpha\max(0,\mu^2/2-2\mu)
-\frac\alpha{11}(2\mu-1).$$

It is convex on $[2,4]$, with $F(4)>F(2)$, and is a concave quadratic
on $[4,\infty)$ with derivative already negative at four. The bounds
$19/12<\alpha<8/5$ verify these comparisons. Thus
$\max F=299/20-(106/11)\log_2 3<0$.
The four-grid over-annihilation count, before any descent cost, is

$$F_4(\mu)=\frac{13}{20}(\mu+1)^2-\frac{26}{5}(\mu+1)
-2\beta(2\mu+1)-\alpha\max(0,\mu^2/2-4\mu),\qquad\mu\ge4.$$

It is convex on $[4,8]$, with $F_4(8)>F_4(4)$, and concave thereafter,
with right derivative $117/10-8\alpha<0$ at eight. Thus its maximum is
$1001/20-34\log_2 3<0$ at $\mu=8$. These statements optimize the
specified sufficient counts. They are not lower bounds on every
input norm, nor on the actual shortest vector after output cancellation.
L3667 supplies a positive weighted nonzero-input budget in the same
family, with escape still open. No conclusion about all growing input
degrees or all source multiplicities follows from the counts.

## Centered constraints exceed one value congruence

Use the centered primitive lower-value-aligned generators from
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/residue_escape|the centered residue lattice]],
at shifts $c+10s$, $c=0,-n,-2n,-3n$, $0\le s\le n$.
Construct the integer lattice before computing Taylor minima at its
compatible bank. Exact determinant calculations give:

| $n$ | alignment $K$ | $v_2(\det)$ | sum of Taylor minima | excess over Taylor sum | non-$\{2,3\}$ determinant bits |
|---:|---:|---:|---:|---:|---:|
| 2 | 1614 | 2268 | 2161 | 107 | 16 |
| 4 | 12066 | 28965 | 25304 | 3661 | 158 |
| 6 | 39384 | 134514 | 112411 | 22103 | 991 |
| 8 | 91594 | 406416 | 331431 | 74985 | 2814 |

At $n=8$ the minima are
$(91596,72832,56463,42380,30363,20436,12073,5288,0)$.
Already $n=2$ has dyadic index excess $654$ over the single evaluation
congruence. Even all separate Taylor minima miss additional index.
This refutes the tested single-congruence saturation model; no
asymptotic index or favorable ordinary norm follows from the four rows.

Nonintegrality alone also does not imply a balanced affine basis.
For $\rho=2$, $M=1$, the lattice
$\{(c_1,c_0):c_0+2c_1\equiv0\pmod{2^K}\}$ has the fixed short
vector $(1,-2)$. Every independent vector has norm of order $2^K$,
by the determinant, although $\rho\ne M$. A source-dependent size
proof is not circular merely because its conclusion would imply
nonintegrality; circularity would require assuming that conclusion.

## Combined-source interpolant

[[theory/g1_tower/L3671_proportional_gap_coupled_interpolant/_index|L3671 gives a closed Vandermonde-sum formula]]
for $P(x_k)=A_kP(x_k/c)$ and exact three-content. Its first tests are:

| $N$ | $m$ | full primitive field coefficient norm bits | three-content | other odd content bits |
|---:|---:|---:|---:|---:|
| 2 | 8 | 125 | 20 | 1 |
| 4 | 12 | 321 | 148 | 1 |
| 6 | 16 | 598 | 440 | 1 |
| 8 | 20 | 971 | 952 | 1 |
| 10 | 24 | 1449 | 1740 | 3 |

These are norms of an interpolating field polynomial, not margins of
descended affine bank forms. The missing link is a complete ordinary
height estimate after useful descent and integer escape. The formula
and these tables prove neither a positive nor a negative cofinal rate.

A separate direct coupled Pade test cancels $N$ combined-source
coefficients, takes degree $N+1$ and imposes the five descent equations.
Its integer input kernel has rank $35$ at $(N,m)=(2,8),(4,12)$;
its best tested escaping margins are $-52,-83$. At $(2,8)$ the
$3x-1$ and $5x+1$ controls have margins $-52,-164$ respectively.
Only these bounded tests are asserted. The explicit formula avoids
relying on ever larger dense kernel calculations. The weighted
root-window construction has the stronger tested continuation.

## Exact remaining alternatives

The centered height problem remains open. The combined-source formula
provides another possible input for a source-sensitive height theorem.
The leading live attempt is ordinary basis reduction after the explicit
local saturation of the actual source connection, as described in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/source_connection|the connection analysis]].
None of the failed sufficient estimates or finite negative margins
refutes the fixed tape or closes these cofinal questions.
