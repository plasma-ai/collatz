---
name: theory/models_computation/pair_trace/L6040_dense_boundary_joins/_proof
desc: "Explicit whole-head affine equations give two smaller-source families; complete first-hit and cycle enumeration limits the doubled-source repair."
tags: []
sources: []
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:50:00Z
---

# theory/models_computation/pair_trace/L6040_dense_boundary_joins/_proof

## Actual doubled tail

Let $w=1^d01$, $v=1^{d+1}00$, $d\geq2$. Their counts are
$d+1$, lengths $d+2,d+3$, and carries

\[
 C_w=3^{d+1}-2^d,\qquad C_v=3^{d+1}-2^{d+1}.
\]

It follows exactly that $F_v(2n+1)=F_w(n)$. If $w$ is actual
from positive integer $n$, the left endpoint is integral and positive.
The integer start $2n+1$ and integral endpoint force every intermediate
parity of $v$: a wrong parity introduces a binary denominator that
subsequent odd numerators cannot cancel. Its relative clock is $1/2$.
Thus any actual head into $2n+1$ with clock above two gives a gain.

## Four extra odd symbols

The word $b=11110$ has length five, count four and carry 65.
Its source into $2n+1$ is

\[
 m=\frac{64n-33}{81}.
\]

This is a positive integer precisely for positive $n=60\pmod{81}$;
it is smaller than $n$. The full head $bv$ has length $d+8$,
count $d+5$, and relative clock $81/64$. Its whole equation is

\[
 2^{d+8}F_w(n)-C_{bv}=3^{d+5}m,
 \qquad C_{bv}=97\cdot3^{d+1}-2^{d+6}.
\]

More generally, prepending $1^k0$, $k\geq4$, requires the entire
guard $3^k\mid4n+3$ and gives
$m=2^k(4n+3)/3^k-1$ with relative clock $3^k/2^{k+2}>1$.
The concrete member $n=303,d=4,m=239$ satisfies
$T^6(303)=1154=T^{12}(239)$.

## Six extra odd symbols

The word $b=11110110$ has length eight, count six and carry 745.
Its source is $m=(512n-489)/729$, integral exactly for
$n=159\pmod{729}$, again positive and smaller. The full head has
length $d+11$, count $d+7$, relative clock $729/512$, and

\[
 C_{bv}=1001\cdot3^{d+1}-2^{d+9},
\]
\[
 2^{d+11}F_w(n)-C_{bv}
 =3^{d+1}(512n-489)=3^{d+7}m.
\]

At $n=159,d=5,m=111$, this is $T^7(159)=911=T^{16}(111)$.
The source is not required to be a unit. Both constructions permit an
early source bit to change and use no independent noncontraction oracle.
The original prefixes in these examples are noncontracting directly
from their positive carry and prefix clocks above one.

## Limits of doubled boundaries

The bound $\kappa(2n+1)\leq2\kappa(n)$ is false at $n=45$:
divisibility by three gives $\kappa(45)=1$, while source 27 reaches
91 in eleven symbols with eight odd symbols, clock $6561/2048>2$.
The dense actual example $n=159$ also refutes it using the head
from 111 to 319. The version with $2n+5$ fails at $n=15$:
two odd steps from 15 reach 35 with clock $9/4$. That last offset
is not asserted reachable at discrepancy one in a dense word.

Conversely, it is false that every $n$ has some $j\geq1$ with
$\kappa(2^j(n+1)-1)>2^j$. For $n=27$, positive carry would
restrict such a gaining source to

\[
 m<\frac{2^j(28)-1}{2^j}<28.
\]

The complete trajectories of $1,\ldots,27$ have maximum 4616
and meet only the eventual cycle $1,2$, of clock $3/4$.
The [evidence](evidence/_index.md) checks every first occurrence
of each state and finds no clock exceeding the required $2^j$.
Only $j\leq7$ can meet that height, and later returns lower the
clock. This is an all-length conclusion from a finite complete pool,
not a cutoff on incoming head count. The same check is negative at
7 and 31 and positive at 159; only the 27 counterexample is needed.

## Source guard, controls and remaining gap

No statement makes every original occupy either successful ternary
class. Reapplying a local family at $x_s$ divides its local relative
gain by the original $A_s$. For instance $81/64$ must beat $A_s$
unless a further full-prefix construction pays the missing factor.
The original clock and conductor cannot be reset at that point.

For multiplier $a$, the proposed doubled-tail discrepancy is

\[
 2C_w(a)-C_v(a)-a^{d+1}
 =(a-3)\frac{2^{d+1}-a^{d+1}}{a-2}.
\]

At $a=5$ it is nonzero modulo five, so the same tail fails its first
ternary-analogue guard. Reflection for $3x-1$ changes $2n+1$ to
$2n-1$; the construction gives no exclusion of its $5,7,10$ cycle.
The stopped annular weights and cutoffs play no role in these local
identities, and no signed CUT estimate is inferred. This is an
author proof with finite exact source-pool evidence, not independent review.
