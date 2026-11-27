---
name: theory/g2_divergence/L8788_paid_pure_insertion_deadline/_proof
title: "Paid pure insertions have an integer mismatch deadline \u2014 argument"
desc: "Exact argument, scope and controls at author standing."
tags: []
sources: []
created: 2026-10-28T06:49:18Z
updated: 2026-10-28T06:49:18Z
---

# Paid pure insertions have an integer mismatch deadline — argument

***

During matched branches and extra output halvings, strict order $0<y<x$
is preserved. Immediately after an insertion, or initially, write the
integer states as $x_r>z>0$. During $h$ subsequent matching parity steps,
their difference is $3^O(x_r-z)/2^h$. Integrality forces
$2^h\mid x_r-z$, so $h\le v_2(x_r-z)<\log_2 x_r$.
The first parity mismatch occurs at exactly that valuation. Only an odd
input with even output can be repaired by further pure insertion.

Partition the matched prefix into its at most $j(t)+1$ such intervals.
Each interval has length strictly less than $M(t)$, including a final
partial interval, proving the first inequality. Matched prefixes have
equal odd counts, so $P_m(\sigma(t))=P_n(t)2^{-j(t)}$. If the left side
is at least one, positive input carry gives
$$
j(t)\le\log_2P_n(t)\le\log_2(x_t/n)\le M(t).
$$
This proves the second inequality and the stated asymptotic obstruction.
It does not assert that such a divergent coasting input exists.

The same integer rigidity explains original-source locking. If $2^H\ge n$,
a length-$H$ parity word identifies at most one source in $[1,n)$, since
equal prefixes mean congruence modulo $2^H$. Once that prefix identifies
$m$, a changed later bit cannot be repaired by any later compensation
within the paid interval. A nonlocal procedure may still read the future
before choosing $m$; the lemma does not prohibit that choice.

A paid entire pure insertion must have infinitely many insertions. Otherwise
strictly ordered integers eventually share an entire parity tape, contradicting
the same binary rigidity. Directly, inserting one zero at input time $a$
and keeping the entire suffix changes the inverse source to
$2n+C_a/3^{O_a}=n+x_a/P_n(a)>n$, where
$2^a x_a=3^{O_a}n+C_a$. Finite prefix congruences must not be substituted
for this entire-tail identity.

The mismatch argument also holds for $5x+1$ and supplies no special ternary
selector. The multiplier inequality uses positive carry. Signed-cycle
controls cannot use the positive-carry divergence implication.
