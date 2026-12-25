---
name: theory/models_computation/tao_power_rate/L14508_backward_sufficiency_and_avoidance
desc: |
  A residue graph and the least root of a finite walk characterize
  backward sufficiency. More than a third of all positive integers,
  in lower density, admit an aperiodic walk avoiding 4 modulo 13.
tags: []
sources:
  - "K. Monks, K. G. Monks, K. M. Monks and M. Monks, Strongly sufficient sets and the distribution of arithmetic sequences in the 3x+1 graph, Discrete Math. 313 (2013), 468–489, arXiv:1204.3904v2, Sections 5 and 6 (uniqueness and backward sufficiency)"
  - "R. B. Banerji, Some properties of the 3n+1 function, Cybernetics and Systems 27 (1996), 473–486, pp. 480 and 483 (least odd predecessor)"
id: L14508
statement: |
  An inverse walk consists of positive integers prime to three
  with T(x_i)=x_(i-1), i>=1, for shortcut T. Its steps are
  D(x)=2x and O(x)=(2x-1)/3 when allowed. It is aperiodic if the
  word in D,O is not eventually periodic. For d>=2 a set A mod d
  is backward sufficient if every aperiodic walk meets A.

  Write d=2^a q with q odd, P=ord_q(2) (1 for q=1), c=1+v_3(P),
  M=lcm(d,3^c), h=a+P-1. On the residues r mod M prime to three
  outside A put edges D to s=2r mod M and O to 3s=2r-1 mod M.
  If r lies on both a cycle of D edges and a closed walk with an
  O edge, every positive root in r starts uncountably many aperiodic
  walks avoiding A with a uniform bound on runs of D.
  Otherwise let b_n be the least root x_0 of an n-step inverse walk
  avoiding A with x_i>x_0 for all 1<=i<=n and no h successive D
  steps, or infinity if none. Then b_n is computable and nondecreasing,
  and A is backward sufficient iff b_n tends to infinity. For d odd
  and 2A=A, backward sufficiency is equivalent to the absence of a
  cycle with an O edge.

  For k>=1 the classes 0 mod 2^k, 2^k and -1/3 mod 2^(k+1),
  0 mod 2^(k-1) with 1 mod 3, and 0 mod 2^k with 2 mod 3 have
  the same backward sufficiency. It holds for k=1 and fails for
  k>=4. Failure at k=2 is equivalent to an unbounded orbit under
  Banerji's least odd predecessor map.
  The roots of aperiodic walks avoiding 4 mod 13 include 5 and have
  lower density at least 2340691/(13*3^12)>1/3 among all positive
  integers. Such walks have no run of eleven doublings.
status: proved
tier: 0
depends_on: []
created: 2026-12-23T21:17:53Z
updated: 2026-12-23T21:29:43Z
---

# theory/models_computation/tao_power_rate/L14508_backward_sufficiency_and_avoidance

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14508_backward_sufficiency_and_avoidance/_proof|_proof]]: A cycle of doublings supplies the missing ternary digits. Without
a return by an odd edge, take the least site on a tail. A finite
set of classes gives paths avoiding 4 modulo 13.

[[theory/models_computation/tao_power_rate/L14508_backward_sufficiency_and_avoidance/evidence/_index|evidence/]]: Exact counts and a move for every lift of every surviving class
modulo thirteen times the twelfth power of three.

***

For the shortcut map $T$, set $U_3=\{x\ge1:3\nmid x\}$.
Every inverse step within $U_3$ either doubles the current integer
or moves to its odd predecessor $(2x-1)/3$. The latter is allowed
exactly at $2,8\bmod9$. An infinite walk is *aperiodic* when the
sequence of step types is not eventually periodic. A set of classes
$A\bmod d$ is *backward sufficient* if every such walk meets $A$.
This is the definition in [Monks et al., §6](https://arxiv.org/pdf/1204.3904v2#page=16).
It implies infinitely many visits, by considering tails.

## A criterion for every modulus

Write $d=2^a q$ with $q$ odd, set $P$ equal to the order of two
modulo $q$ (one for $q=1$), and put

$$
c=1+\nu_3(P),\qquad M=\operatorname{lcm}(d,3^c),
\qquad h=a+P-1.
$$

Keep the classes modulo $M$ prime to three whose reductions modulo
$d$ lie outside $A$. From $r$ draw the two kinds of edges to $s$

$$
D:\quad s\equiv2r\bmod M,\qquad
O:\quad 3s\equiv2r-1\bmod M.
$$

If a vertex on a doubling cycle admits a return using an odd step,
every positive lift starts uncountably many aperiodic walks avoiding
$A$. All can have the same bound on runs of doublings.

Otherwise compute $b_n$ for $n\ge1$. It is the least possible root
of an inverse walk in $U_3$ of length $n$ avoiding $A$ with no run
of $h$ doublings and every later site strictly above the root.
An empty level gives infinity. Each term is computable from the
finite graph. Then

$$
A\text{ is backward sufficient}\quad\Longleftrightarrow\quad
b_n\longrightarrow\infty .
$$

A bounded sequence gives a walk with distinct sites. In particular
if any aperiodic walk avoids $A$, some aperiodic walk avoiding $A$
has bounded runs of doublings. The criterion need not give a finite
decision. When $d$ is odd and $2A=A$, it suffices to check whether
a directed cycle contains an odd step. Such a cycle exists exactly
when $A$ fails to be backward sufficient.

## Examples

Avoidance of $0\bmod 4$ by an aperiodic walk is equivalent to
the existence of an unbounded orbit of
[[../library/banerji_1996_some_properties_3n1_function/_index|Banerji's map]]
on positive odd integers, stopping at multiples of three. A periodic
orbit does not give such a walk.
The proof gives five equivalent classes for each power of two.

The class $4\bmod13$ is avoidable from $5$. In fact the lower
density of the roots admitting an aperiodic avoiding walk is at
least $2\,340\,691/(13\cdot3^{12})>1/3$, with all positive
integers as the denominator. The [finite check](evidence/_index.md)
verifies closure under at least one move for every integer in
each of the retained classes. The proof removes the periodic roots
at a cost of density zero.
