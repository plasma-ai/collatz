---
name: theory/models_computation/L14001_small_universal_maps/derivation/reset10/powers
title: Starting at exact powers of 2 and 5
desc: |
  Powers of 5 enter the first increment loop. Powers of 2 enter at the
  end of division by five. The two progressions of possible entries
  force both primes for the full sets.
tags: []
sources: []
created: 2026-12-17T20:40:35Z
updated: 2026-12-17T20:40:35Z
---

# Starting at exact powers of 2 and 5

***

In
[[theory/models_computation/L14001_small_universal_maps/derivation/reset10/_index|the modulus-10 theorem]]
we can choose the translation so that, separately for $b=2$ and $b=5$,
$$
 \{n\ge1:\exists j\ge0,\ f^j(b^n)=1\}
$$
is computably enumerable complete. Divergence on each of these two families is
its complement. The construction keeps 1 fixed and all the strict inequalities.
There is one map for both bases.

Use the letters of the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset10/rows|scalar construction]].
The decision-point marker for the positive program integer $X$ is
$$
 m=-C V^{X-r}\pmod E,\qquad E=5^{K+1},\quad V=1+q5^{K-1}.
$$
At working exponent $x$ and scratch $v$, the scalar before translation has form
$y=o+2^x5^v\mu$ with marker $m=2^{x-v}\mu\bmod E$. Thus to prescribe a marker
$m$ on a displacement of 5-order $v$ we require
$$
 y-o\equiv10^v m\pmod {5^v E}.                                  \tag{1}
$$

The initial label of the program is a first test, with underlying digit zero and
the next digit also zero. Its data are divisible by 25. Thus $X\equiv1\bmod25$
and the first operation is the wide floor B, called C in the arithmetic program.
Its marker just inside the loop is the constant
$$
 m_B=-C V^{1-r+c_B-L_B}g^{-2}\pmod E,
$$
since $V^{25}\equiv1\bmod E$. All the instances can be assumed to have
$UX+\delta_B\ge2$. Choose the translation $J$ large enough as before, subject to
$$
 J\equiv o_B+10^{h_B}m_B\pmod {5^{h_B} E},\qquad
 J\equiv o_B-1\pmod4 .
$$
These imply $J\equiv6\bmod10$ since $o_B$ is odd and 1 modulo 5. Take $J$ larger
than all centers as well.

## Powers of 5

At $x=UX+\delta_B$ choose an arbitrarily large $n$ satisfying
$$
 5^n\equiv o_B-J+2^x\pmod {2^{x+1}} .
$$
The target is 1 modulo 4. The powers of 5 run through that subgroup since
$v_2(5^{2^j}-1)=j+2$, by repeated squaring. Take $n\ge h_B+K+1$. Then $y=J+5^n$
has displacement from $o_B$ of working order exactly $x$, scratch $h_B$ and
marker $m_B$ by (1). We have entered the first B loop directly. The rest of the
computation is the same.

## Powers of 2

Enter at H exhaustion, as if the preceding program operation had divided $5X$ by
five. At this point the working exponent is zero, scratch $v=h_H+sUX$, and the
required marker is $m=-CV^{X-r}$, since no subsequent transfer changes it.
Choose $n\ge1$ such that
$$
 2^n\equiv o_H-J+10^v m\pmod {5^v E}.
$$
The target is 3 modulo 5. The powers of 2 run through all units at this
precision, since the order modulo 5 is 4 and $v_5(2^{4\cdot5^j}-1)=j+1$ by the
binomial expansion. For $y=J+2^n$ the displacement from $o_H$ is odd, and (1)
gives the required scratch and marker. The H exit returns to the decision point
for $X$.

In each case the exponent is computable by finite search. The integer supplied
to $f$ is exactly $b^n$. The
[[theory/models_computation/L14001_small_universal_maps/evidence/_index|small scalar check]]
lifts the exponents one digit at a time and tests representatives congruent to
these powers at the required precisions.

## Both primes are necessary on the full decision set

Apply the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/separation|absent-prime separation theorem]].
The two reductions above give entire progressions of interchangeable inputs with
opposite answers for arbitrarily large $X$.

* For the B entry, keep $y-o_B\equiv 2^x\bmod 2^{x+1}$ and the one fixed
  congruence modulo $5^{h_B}E$. The translated inputs converge to $o_B-J$ at 2
  with the same fixed residue at 5. This forces 2.
* For H exhaustion use the single odd residue for $y-o_H$ and (1) at the varying
  precision $5^v E$. The translated inputs converge to $o_H-J$ at 5 with a fixed
  residue at 2. This forces 5.

Thus any residue-affine map on the **same inputs** realizing the full
reachability set or its complement by either orbit question has modulus
divisible by 10. Indeed the unbounded codes in either answer class give
arbitrarily large initial $X$. Along each family, lifting the two required
residues preserves the full simulation. The same argument in the separation
proof allows a fixed residue-affine recoding and errors on a set of natural
density zero. The bound concerns the full sets of starting values. It leaves
open a smaller modulus with a different computable encoding.
