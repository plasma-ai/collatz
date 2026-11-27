---
name: theory/spine_potential/L1561_original_source_record_cuts/_proof
desc: "Finite interval exits, original-source minima and closed record graphs prove the cut equivalence and explicit proper ranks."
tags: []
sources: []
created: 2026-10-27T15:48:00Z
updated: 2026-10-27T15:48:00Z
---

# theory/spine_potential/L1561_original_source_record_cuts/_proof

***

Use the definitions in the [statement](_index.md). A bounded orbit is
eventually periodic. An unbounded orbit has no repeated value, since a
repeat would make its future periodic and its entire orbit bounded.
It therefore visits each finite interval only finitely often and tends
to infinity. Thus absence of divergence here is equivalent to boundedness
of every positive orbit; it does not exclude nontrivial cycles.

## Deciding a record edge and its minimum source

Starting at $n$, follow the orbit inside $[1,n]$. Within at most $n+1$
visited values it exits or repeats. This decides $S(n)$ without any
convergence hypothesis. At an exit the previous value is at most $n$;
only an odd step can exit, so $S(n)\le(3n+1)/2$.

There is also an increasing-order computation. For odd $n$, set
$S(n)=(3n+1)/2$. For even $n$, start at $n/2$ and repeatedly take already
computed record successors while the current vertex lies in $(0,n)$.
Stop at zero, at $n$, or above $n$. The first two cases give $S(n)=0$;
the last gives that exit vertex. Each nonzero successor strictly increases,
and no intervening value exceeds its previous record, so this skips no
possible exit. In the return case the actual orbit has returned to $n$.

Any source having record $z$ is at most $z$. There are finitely many such
sources, and $y=z$ is always one. A noninitial record $z$ has a preceding
record $n<z$ in the same original orbit, with $S(n)=z$. Conversely, every
source having record $n$ has record $S(n)$ when this is nonzero. Therefore

$$
R(z)=\min\bigl(J(z),\min_{n<z,\ S(n)=z} R(n)\bigr).
$$

This computes $R$ in increasing order. It uses an attained ordinary
integer source, not a changing residue representative. Along any infinite
record path $R$ is a nonincreasing positive integer and eventually constant.
An attaining source at the first stabilized vertex witnesses its entire
later record path by deterministic continuation. This observation does
not rule out an infinite constant-label path.

## Properness and the boundary certificate

The inequality $J(y)\ge y+1$ makes
$P_B=\{y>0:J(y)\le B\}$ finite. Explicitly it is the set of
$y=2^d q-1>0$ with $q$ positive odd and $2^d q^9\le B$.
If $y$ diverges, it has unbounded records $z$ with $R(z)\le J(y)$,
so $R$ is not proper. Conversely, if all orbits are bounded, the finitely
many sources in $P_B$ have a common finite peak. Above that peak no record
can have $R\le B$. This proves the first equivalence.

Suppose $N$ contains $P_B$. An orbit in this pool escaping above $N$
has a first crossing record edge $n\to S(n)>N$ with $n\le N$ and
$R(n)\le B$. Conversely, any such boundary edge has an attaining source
in $P_B$, whose orbit escapes. Hence the stated boundary is empty
exactly when every source in the pool stays below $N$. No low-rank birth
is omitted above $N$, because the whole source pool lies below it.

## A globally proper function on each certified cohort

Given an empty cut, let $V$ be the union of the complete record paths
of $P_B$. Each nonzero successor is larger and belongs to $V$; every
path ends at zero. Let $d(0)=0$ and $d(v)=1+d(S(v))$ on $V$.
Choose a power of two $M>N$. Define a table on residues modulo $M$ by
$f(v)=d(v)-v$ for $v\in V$ and zero on other residues. The representatives
in $V$ are distinct because $V\subseteq[1,N]$.

For $n>0$ put $W_B(n)=n+N+f(n\bmod M)$ and set $W_B(0)=0$.
Since every table entry is at least $-N$, $W_B(n)\ge n$, so the
function is globally proper and positive. On $V$, its value is
$N+d(v)$, decreasing by one on a nonzero edge and dropping to zero
at the cemetery edge. The monotonicity is required on this cohort's
record paths only, not on every positive record edge.

Conversely, any globally proper function nonincreasing on all record
paths of a finite cohort confines each such path to a finite sublevel.
It bounds all its records and hence its entire ordinary orbit. The
cohort therefore has a finite common cut. Under no divergence, simulate
the finite cohort to observed repeats, then construct the finite graph
and table above. This is a total program under that hypothesis. A total
program returning valid certificates for every $B$ conversely bounds every
source, by choosing $B\ge J(y)$. No termination claim is inferred from
running this semidecision procedure on selected inputs.

## Exact finite instances

The retained input trajectories in
[[research/spine_potential/source_record_rank/evidence/_index|the executable evidence]]
start at every source in the stated pools, consist of distinct positive
integers, obey every literal transition and end at an explicitly repeated
value. Their full record graph is therefore closed. The exact maxima
are global maxima of these complete $R$-sublevels, not maxima in an
endpoint window. The checker reconstructs the sparse tables from those
graphs and obtains the dimensions stated on the card.

For comparison, source 31 has the complete record path

$$
31,47,71,107,161,242,350,395,593,890,1079,1619,2429,3644,4616,0.
$$

Every nonzero vertex has $R=32$. The complete smaller source pool is
$\{1,3,7,15\}$ and contributes none of these records. Strict decrease
of $R$ on every terminating record path is therefore false.

For $3x-1$, the positive cycle $5\to7\to10\to5$ has a terminating
record path. This makes explicit the separate need for cycle exclusion.
For $5x+1$, $7\to18$ exceeds the native exit envelope. No finite control
trajectory is a claim about divergence of that map.
