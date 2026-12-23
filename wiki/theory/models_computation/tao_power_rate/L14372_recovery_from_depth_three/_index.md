---
name: theory/models_computation/tao_power_rate/L14372_recovery_from_depth_three
desc: |
  For maps F halving evens with F(x)>x on odd x, parity
  agreement at dates i with 9 times 2^i at most the input
  and equal predecessor counts at depth three alone force
  the shortcut rule. Any larger constant can fail even
  with counts at every depth. This identifies the map
  without deciding convergence.
tags: []
sources: []
id: L14372
statement: |
  Let T(2x)=x, T(2x+1)=3x+2 on the positive integers.
  Let F map positive integers to positive integers, halve
  evens and satisfy F(x)>x on odds. For real c>0 require
  F^i(x)=T^i(x) mod 2 for every integer i>=0 and every
  positive x>=c 2^i. At c=3 this forces F=T if on odds
  F(x)<=T(x) and F(x)=2 mod 3. Without the two additional
  restrictions, at c=9 it suffices that for every y the
  numbers of positive x with F^3(x)=y and with T^3(x)=y
  agree. For every c>9 there is an F distinct from T
  passing the parity test and agreeing in these counts
  at every exact depth. At c=4 agreement at depths one
  and two and the parity test allow a cycle of least
  period nine avoiding one. [map: shortcut T and modified maps]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:46:15Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14372_recovery_from_depth_three

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14372_recovery_from_depth_three/_proof|_proof]]: The third inverse count first determines the odd image
set with multiplicities. Two injections between the
residue changes of the resulting permutation force it
to be the identity. Two swaps test the cutoffs.

***

**Counts at depth three recover the shortcut rule at the sharp
parity cutoff, even when the odd image set is unknown.**

## Statement

Let $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. Suppose
$F$ is a self-map of the positive integers with $F(2x)=x$ and
$F(x)>x$ on odd inputs. For a real $c>0$ the parity test requires
$$
 F^i(x)\equiv T^i(x)\pmod2
 \quad\text{for every integer }i\ge0\text{ and every }x\ge c2^i.
$$
Let $b_j^F(y)$ count all positive $x$ with $F^j(x)=y$.
Earlier visits are allowed. Define $b_j^T$ in the same way.

* At $c=3$ the parity test forces $F=T$ if $F(x)\le T(x)$
  and $F(x)\equiv2\bmod3$ for every odd $x$.
* With only the original hypotheses on $F$, at $c=9$ the
  parity test and $b_3^F=b_3^T$ force $F=T$.
* For every $c>9$ there is an $F\ne T$ passing the parity test
  with $b_j^F=b_j^T$ for every $j\ge1$.
* At $c=4$ some $F$ passes the parity test and has
  $b_j^F=b_j^T$ for $j=1,2$ but has a cycle of least period
  nine disjoint from one.

## What it says

Increasing $c$ removes tests. Thus the depth-three assertion
also holds for smaller $c$, and the example at $4$ rules out
substituting just the first two depths at $9$. The proof first
recovers the odd image set and its multiplicities. It then
rules out permutations of the odd inputs by following two
different kinds of decreasing chains.

## What it does not give

The count at depth three must agree at every target. The
argument gives no tolerance for exceptional targets and no
conclusion about convergence of the ordinary shortcut.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13873_exact_depth_predecessors/_index|L13873]]
studies counts through several depths, allowing sparse errors
under an odd bijection and the identity $F(4x+1)=4F(x)$ on
odd $x$. Its finite cutoff also uses a displacement bound.
Here the single exact depth suffices with no lift identity or
displacement bound, and the odd bijection is a conclusion.
L14086 concerns agreement of equal-date meeting tests up to a
different time limit.

**The search behind "new".** A search on 2026-12-23 of the ledger,
theory, research and library cards included “exact-depth
predecessor”, “depth-three counts”, “parity windows”, “parity
cutoff” and the two integers in the nine-cycle construction.
This is a corpus comparison. No external literature search was
made.

## Standing

Author-recorded at tier 0. The statement and argument come from
working notes on parity observations and inverse counts. Two
Astra readers independent of the writers and the card author
checked the argument by derivation and by challenge, including
the two injections and the swaps. The card author derived all
steps here, including the ordinary depth table. No independent
verification record is filed.

**Dependency roles.** The proof is elementary. The other claims
are comparisons only.

## How to verify

In the [[theory/models_computation/tao_power_rate/L14372_recovery_from_depth_three/_proof|proof of recovery]],
derive the table using the ordinary odd parent. Check that only
the depth-three counts are assumed in recovering the odd
bijection. Reverse the two decreasing chains to check injectivity.
For the final swap the nine successive values are given explicitly.

## Roadmap

One can ask how frequently the depth-three counts must differ
when the parity test holds at $9$ and the odd rule changes on
infinitely many inputs. The proof here only forces some difference.
