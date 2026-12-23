---
name: theory/g0_cycles/L14470_ramified_cyclic_norms
desc: |
  A prime dividing the source gcd and K+1 contributes a
  forced extra power to the cyclic norm gcd if a power
  remains in the denominator. Four primitive words disprove
  exact equality even at minimum three. The strict size
  estimate remains open.
tags: []
sources: []
id: L14470
statement: |
  For a cyclic word of K>=1 positive integers e_j of sum E
  put D=2^E-3^K>0, S_(j,i)=sum_(0<=h<i)e_(j+h) and
  P_j(X)=sum_(0<=i<K) 2^S_(j,i) X^(K-1-i).
  Set F=X^(K+1)-3*2^E, g=gcd(D,P_0(3)), R_j=Res(F,P_j)
  and C the odd part of gcd_j |R_j|. For every prime p
  dividing g, write a=v_p(D), b=v_p(g), s=v_p(K+1).
  Then v_p(R_j)>=min(a,b+s) at every phase, so
  p^min(a-b,s) divides C/g. There are primitive words
  with min_j P_j(3)/D>=3 and (K,E,g,C) equal to
  (48,81,7,49), (49,83,5,25), (51,84,13,169) and
  (74,118,5,125). The last minimum exceeds 27.
  [map: odd returns with 3y+1=2^e y_next]
status: proved
tier: 0
depends_on:
  - L2487
created: 2026-12-23T04:43:39Z
updated: 2026-12-23T04:56:43Z
---

# theory/g0_cycles/L14470_ramified_cyclic_norms

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14470_ramified_cyclic_norms/_proof|_proof]]: A coefficient of the resultant vanishes when a specified
initial segment of the shifted polynomial vanishes. This
gives the prime power at every phase. A few determinants
then suffice to compute the gcd in each example.

[[theory/g0_cycles/L14470_ramified_cyclic_norms/evidence/_index|evidence/]]: Test all rotations and compute an upper bound matching
the forced prime power in each of four words.

***

**A prime shared by the source gcd, the reduced denominator and
$K+1$ forces surplus divisibility in every phase of the cyclic norm.**

## Statement

Let $e_j$ be a cyclic list of $K\ge1$ positive integers of sum $E$.
Suppose $D=2^E-3^K>0$. Put
$$
 S_{j,i}=\sum_{0\le h<i}e_{j+h},\qquad
 P_j(X)=\sum_{i=0}^{K-1}2^{S_{j,i}}X^{K-1-i},\qquad
 F(X)=X^{K+1}-3\cdot2^E.
$$
Write $g=\gcd(D,P_0(3))$, $R_j=\operatorname{Res}(F,P_j)$
and $C$ for the odd part of $\gcd_j |R_j|$. For every prime $p\mid g$
put $a=v_p(D)$, $b=v_p(g)$ and $s=v_p(K+1)$. Then
$$
 v_p(R_j)\ge\min(a,b+s)\quad\text{for every }j,\qquad
 p^{\min(a-b,s)}\mid C/g.
$$

For each of the following rows there exists a word fixed by no
nonidentity rotation with $y_j=P_j(3)/D$ and the indicated data.

| $K$ | $E$ | $g$ | $C$ | $\lfloor\min_j y_j\rfloor$ |
| --- | --- | --- | --- | --- |
| 48 | 81 | 7 | 49 | 3 |
| 49 | 83 | 5 | 25 | 3 |
| 51 | 84 | 13 | 169 | 3 |
| 74 | 118 | 5 | 125 | 27 |

The last minimum is strictly greater than $27$.

## What it says

In particular, if $D/g$ divides $K+1$ and all its prime divisors
divide $g$, then $D\mid C$. Each row instead has $g<C<D$.
Even a phase with a simple zero of $P_j$ at three modulo $p$
obeys the lower bound.

## What it does not give

The examples leave the strict bound $C<D$ of
[[theory/g0_cycles/L2490_strict_cyclic_norm_supplier/_index|L2490]]
open. They give no sequence with the minima tending to infinity.
The bound does not control primes outside $g$.

## What was on file and what is new

[[theory/g0_cycles/L2491_cyclic_norm_exact_gcd/_index|L2491]]
refutes $C=g$ with minimum $143/125$. The four words refute
the restriction to minimum at least three.
[[theory/g0_cycles/L2489_literal_phase_derivative_forcing/_index|L2489]]
forces a simple phase for $p\mid\gcd(g,K+1)$.
The [[research/g0_cycles/shared_integer_values/cyclic_norms/failed_variants|examples of surplus]]
show why that simple phase can still contribute an extra power.
Here the exponents $a,b,s$ force a common lower bound.

**The search behind "new".** The ledger, cycle theory and cycle
research pages were searched on 2026-12-23 for L2491, ramified
closure, cyclic norm gcd and minimum-three exact identification.
The comparison concerns the corpus only.

## Standing

Proved at tier 0. The bound and four words come from working
notes on the cyclic norm. A separate GPT-6.2-Astra referee
checked the argument there and computed the exact cyclic gcds.
Independence from the writer of those notes is unconfirmed.
The referee was distinct from the card author and did not
review this version. The card author derived the coefficient
proof below and recomputed the four gcds. No claim uses the
notes' criterion for equality at a simple phase.

**Dependency roles.** The tier 0
[[theory/g0_cycles/L2487_cyclic_added_norm_consumer/_index|L2487]]
gives nonvanishing, phase transport and $g\mid C$.

## How to verify

Check the divisibility of each coefficient in the [proof](_proof.md).
The [integer checks](evidence/_index.md) pair a lower bound valid
at all phases with an upper bound from at most five phases per row.

## Roadmap

The strict estimate needs an upper bound accounting for both the
forced powers and other common factors of the resultants.
