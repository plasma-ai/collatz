---
name: theory/g2_divergence/native_remainder/L9160_bounded_run_ancestor_price/_proof
title: Proof of L9160
desc: A sharp one-run height ceiling and its iterates price delayed inverse attempts; ternary bridge congruences do not bound the number of runs needed.
tags: []
sources: []
created: 2026-10-28T20:43:00Z
updated: 2026-10-28T20:43:00Z
---

# Proof of L9160

Write a starting integer as $u=2^k v$, with $v$ odd.
Its even-run peak is $3^k v$. If $u\le B$ and
$d=\lfloor\log_2 B\rfloor$, then $k\le d$ and
$$
v\le2^{d-k+1}-1\le3^{d-k}.
$$
The last inequality follows by induction on $d-k$ (it is equality for
zero and one). Hence the peak is at most $3^d$.
The start $u=2^d$ attains this bound. Odd steps decrease every integer
at least two, so permitting odd steps before or after this run cannot
increase the maximum. This proves the sharp $H_1$ formula with $B=r-1$.

After a completed run, zero steps decrease the value before the next run.
Applying the same peak bound with $B=H_m$ proves the iterative ceiling.
The ceiling is a bound for each fixed number of runs. It does not bound
the union over an unbounded number of runs.

## Exact inverse price

An inverse zero step sends $x$ to $2x-1$; $\ell$ such steps give
$A=2^\ell(x-1)+1$. Then $k$ inverse one steps give
$u=2^k A/3^k$. Divisibility by $3^k$ is necessary and sufficient.
The intermediate one steps are integral and have the required even
parities. If $\ell\ge1$, $A$ is odd and the forward zero segment
has the prescribed odd parities; for $\ell=0$ there is no such guard.
The integer ancestor is at least two.

The complete price relative to the fixed source is
$$
\frac{u}{r}=\frac{x}{r}\,2^\ell\left(\frac23\right)^k
\left(1-\frac{1-2^{-\ell}}x\right).
$$
A net inverse multiplier less than one does not pay the factor $x/r$.
For multiple inverse blocks every such factor and parity guard must
remain in the composition.

If $x\equiv1\pmod3$, then $A\equiv1\pmod3$ for every $\ell$.
Otherwise $x-1$ is a unit modulo $3^k$.
The element 2 generates those units: its order is two modulo 3, and
$$
v_3\!\left(2^{2\cdot3^{k-1}}-1\right)=k
$$
follows inductively by expanding a cube of $1+3^k a$, $3\nmid a$.
The order is therefore $2\cdot3^{k-1}$.
The desired congruence has one exponent in each full period, giving
the least $\ell$ and the stated unique three-way lift.
This constructs congruence solutions, not necessarily affordable ones.

## Retained delayed controls

For $r=448$, the endpoint $x=1535$ is outside the complete smaller bank.
The successive legal bridges $(\ell,k)=(1,2),(1,3)$ give
$1535\to1364\to808$ in inverse direction. Both ancestors exceed 448,
and $808\equiv1\pmod3$ blocks every further inverse one after zeros.
At the later actual source time 39, $x=693$ has $(\ell,k)=(0,2)$
and ancestor 308; the source descends to 347 at time 40.
This is the delayed witness of
[[theory/g2_divergence/native_remainder/L9153_native_payment_counterexamples/_index|L9153]],
used here as a replayed control rather than a universal merger premise.

The short bridges afforded by a binary source's own deposits retrace
its past. For a block 0 endpoint, $(\ell,k)=(1,3)$ gives
$(9z+4)/8$, the actual 110 prefix. For a block 1 endpoint,
$(\ell,k)=(1,2)$ gives $(27z+8)/16$, the actual 1110 prefix.
Both exceed $z$.

For $r=28$ the first three ceilings are $81,729,19683$; for $r=448$
they are $6561,531441,1162261467$. Their complete smaller banks happen
to have maximum $H_1$. That equality is not general: for the even
original $r=30$, the smaller start 28 reaches 4617 at time 45,
while $H_1(30)=81$. Its complete smaller bank has 94 values.
Thus replacing an entire smaller bank by the one-run ceiling is false.

The evidence checks the sharp peak formula for $2\le B\le1024$,
the complete banks at $r=28,29,30,448$, ternary lifts through $k=10$,
and the eight three-symbol retracing controls. The analytic argument
proves the ceiling for all $r$, without a finite reduction assumption.

The exact open supplier is a later source endpoint and a legal inverse
word whose full price is below one. A least-H2 forward floor and shallow
pd times have not bounded its number of alternations or paid their
costs. The ternary congruences and the height ceilings do not give that
missing event. The signed-three and plus-five maps have different
inverse constants or multipliers; this result asserts no exclusions
for them.
