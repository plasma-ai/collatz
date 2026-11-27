---
name: research/g0_cycles/shared_integer_values/residual_shadows
desc: >-
  Exact cyclic factors, unbounded denominator shadows and literal carries in the open strict shared-value certificate bound.
tags: []
sources: []
created: 2026-10-27T19:34:58Z
updated: 2026-10-27T21:41:37Z
---

# research/g0_cycles/shared_integer_values/residual_shadows

[[research/g0_cycles/shared_integer_values/_index|..]]

[[research/g0_cycles/shared_integer_values/residual_shadows/coupled_carries|coupled_carries]]: Exact two-state denominator shadows after maximal factor removal, and a finite carry construction retaining their closing dependence.

[[research/g0_cycles/shared_integer_values/residual_shadows/denominator_shadows|denominator_shadows]]: An infinite family with unbounded full-power certificate surplus, and a strict bound for its single minus-three residual evaluation.

[[research/g0_cycles/shared_integer_values/residual_shadows/evidence/_index|evidence/]]: Exact source constructors, full resultants, modular prime-power witnesses and finite carry checks for residual shadows.

[[research/g0_cycles/shared_integer_values/residual_shadows/periodic_lanes|periodic_lanes]]: A primitive literal family with an exact cyclic factor, a smaller residual polynomial and arbitrarily high source values.

[[research/g0_cycles/shared_integer_values/residual_shadows/rotation_and_zeros|rotation_and_zeros]]: In-domain ramified rotation surplus, a complete zero-block multiplicity classification and the limits of normalization repairs.

***

The target is that every positive shortcut-Collatz periodic point is one
or two. The [[research/g0_cycles/shared_integer_values/paired_anchors/_index|paired-anchor sketch]]
reduces its proposed exclusion to a positive strict certificate below the
closing denominator. The two sufficient suppliers
[[theory/g0_cycles/L2508_primitive_opposite_anchor_supplier/_index|L2508]]
and [[theory/g0_cycles/L2509_two_state_unit_supplier/_index|L2509]] remain
open. Neither is claimed to be strictly weaker than the target.

The concrete progress is an exact reduction to smaller residual
polynomials, followed by an infinite construction showing that the
residual common divisor can contain arbitrarily large powers absent
from the true source content. Exact-content equality and a uniform
constant loss are therefore unavailable, even at arbitrarily large
source heights. A source-sensitive bound does control the single
evaluation at minus three. It does not yet control common resultants
whose roots change between observations.

## Source and certificate conventions

For a positive cyclic label word e of length K and sum E, set

```text
S_i=sum_(j<i)e_j, Q=2^E, D=Q-3^K>0,
P_e(X)=sum_i 2^S_i X^(K-1-i), N_i=P_(rot_i e)(3),
y_i=N_i/D, g=gcd(D,N_0).
```

The identities 2^e_i*y_(i+1)=3*y_i+1 include the closing edge.
Rotate at a minimum of KS_i-Ei; on the minimum-three domain set

```text
T_i=ceil(Ei/K), epsilon_i=T_(i+1)-T_i in {1,2},
q_i=S_i-T_i>=0, f_i=2^q_i, x_i=f_i*y_i,
(Mx)_i=2^epsilon_i*x_(i+1)-3*x_i=f_i.
```

Let sigma denote the legal stabilization of
[[theory/g0_cycles/L2494_balanced_closure_stabilization/_index|L2494]],
which subtracts M times a nonnegative integral odometer. Put
h_0=sigma(f), h_1=sigma(2h_0), and for a nonnegative vector a define

```text
P_a(X)=sum_i a_i 2^T_i X^(K-1-i),
F_0=X^K-Q, F_+=X^(K+1)-3Q, F_-=3X^(K-1)-Q,
B(a)=core Res(F_0,P_a), A_+(a)=core Res(F_+,P_a),
A_-(a)=core Res(F_-,P_a),
C_pm=gcd(A_+(f),A_-(f)),
C_pm0=gcd(C_pm,B(h_0),A_+(h_0),A_-(h_0)),
C_2=gcd(A_+(f),B(h_0),A_+(h_0),B(h_1),A_+(h_1)).
```

Here core removes only factors two and three from the absolute integer,
with core(0)=0. The
[[theory/g0_cycles/L2507_opposite_anchor_consumer/_index|nonvanishing and full-divisor consumer]]
proves that all three certificates are positive multiples of g.

## Whole argument and exact gap

1. A hypothetical nontrivial positive integer cycle supplies one
   primitive normalized literal unit source with minimum at least three.
   It has g=D, retaining every prime power.
2. The positive certificate consumer is proved. Either C_pm0<D or
   C_2<D would contradict that integer source.
3. The [[research/g0_cycles/shared_integer_values/residual_shadows/periodic_lanes|periodic-lane factorization]] removes a common
   cyclic polynomial H exactly on its stated family. Writing D=H(3)S
   and P_f=HR leaves a lower-degree residual divisor problem, with
   full valuations preserved.
4. **Gap:** bound the full common resultant divisor below S, using the
   literal source and, for the two-state repair, its actual least
   closed carry. No uniform estimate is proved. The
   [[research/g0_cycles/shared_integer_values/residual_shadows/denominator_shadows|infinite denominator-shadow construction]]
   refutes replacement of this gap by equality with true content or
   by a universal constant multiple of it. The
   [[research/g0_cycles/shared_integer_values/residual_shadows/coupled_carries|two-state witnesses]] show that removing the
   maximal exact common polynomial factor does not remove the problem.
5. A separate alternative is a smaller literal recurrent source from
   an integral global odometer, as in the
   [[research/g0_cycles/shared_integer_values/balanced_returns/_index|retained literal-return construction]].
   Its uniform supplier also remains open. A proper-support return
   cannot change a source in that positive-label class.

The [[research/g0_cycles/shared_integer_values/coupled_pencils/_index|coupled-pencil construction]]
retains the persistent carry between marked blocks. Its exact first and
second successor carries give a uniform actual residual pair and a third
observation. Separate resultant divisors still have unbounded five-power
surplus, and a 941 witness refutes confinement to the fixed correction and
period. Coefficient content couples the observations at a common residue
root; three observations recover the full true D-part on the specified
two-mark family. Arbitrary three- or four-state exact-content equality is
false. The general strict coupled-divisor supplier and both original
full-size suppliers remain open; neither follows from local congruences.

## Controls and integrality

Every constructed object is one positive closed rational unit source.
Ordinary integrality is the extra equality g=D, not rational positivity,
an integral matching, or a congruence root. No constructed shadow here
is an integer countercycle. For physical forcing c, use c in every row
and scale the original forcing vector by c before stabilization. The
single-evaluation size estimate scales by c too. Clearing a denominator
therefore does not preserve a literal-unit exclusion hypothesis.

The evidence checks the actual signed cycles through five and seventeen,
the multiplier-five cycles through thirteen and seventeen, and the
offset-five, offset-59 and offset-125 controls. None is excluded.
The ordinary 27 transient lacks a closing row and cannot supply the
cyclic factors used in this argument.

All results here are author-recorded. The
[[research/g0_cycles/shared_integer_values/residual_shadows/rotation_and_zeros|rotation and zero-block failures]] retain the
scope of two other attempted repairs. The
[[research/g0_cycles/shared_integer_values/residual_shadows/evidence/_index|evidence contract]] distinguishes complete integer
resultants, modular lower bounds and finite exploratory searches.
