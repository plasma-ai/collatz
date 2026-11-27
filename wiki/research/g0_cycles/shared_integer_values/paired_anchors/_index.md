---
name: research/g0_cycles/shared_integer_values/paired_anchors
desc: >-
  Opposite-degree and coupled-state certificates that retain full closure divisors, with the primitive unit-entry bound open.
tags: []
sources: []
created: 2026-10-27T17:23:50Z
updated: 2026-10-27T19:34:58Z
---

# research/g0_cycles/shared_integer_values/paired_anchors

[[research/g0_cycles/shared_integer_values/_index|..]]

[[research/g0_cycles/shared_integer_values/paired_anchors/coupled_states|coupled_states]]: Two stable observations repair a primitive neutral-zero fixture; a stable-box relaxation fails exactly.

[[research/g0_cycles/shared_integer_values/paired_anchors/evidence/_index|evidence/]]: Exact witnesses, complete small necklace and rational-box tests, and deterministic primitive block perturbations.

[[research/g0_cycles/shared_integer_values/paired_anchors/repairs|repairs]]: Exact failures from wrong roots, repeated words and unrelated residue roots, with a full-divisor block perturbation identity.

***

A nontrivial positive shortcut-Collatz cycle would supply one primitive
cyclic list of odd integers y_i>=3 with

```text
3*y_i+1=2^e_i*y_(i+1), e_i>=1,
K=len(e), E=sum(e), Q=2^E, D=Q-3^K>0.
```

The list is connected and the last row returns to the first value.
For a positive rational unit source, put S_i=sum_(j<i)e_j,
N=sum_i 2^S_i*3^(K-1-i), and g=gcd(D,N). Then y_0=N/D;
ordinary integrality at every phase is equivalent to g=D. The
minimum-three hypothesis gives Q*3^K<=10^K and E<2K.
There is no such one-vertex source, so K>=2 suffices.

Rotate at a minimum of KS_i-Ei and set

```text
T_i=ceil(Ei/K), epsilon_i=T_(i+1)-T_i in {1,2},
q_i=S_i-T_i>=0, f_i=2^q_i, x_i=f_i*y_i,
(Mx)_i=2^epsilon_i*x_(i+1)-3*x_i=f_i.
```

Here f_0=1 and N=P_f(3), where
P_a(X)=sum_i a_i*2^T_i*X^(K-1-i). The same balanced matching
is used at every row. The
[[theory/g0_cycles/L2494_balanced_closure_stabilization/_index|stabilization theorem]]
constructs h_t=sigma(2^t f), with an integral odometer subtracting
from the actual quotient. Thus g divides P_(h_t)(3), with all
prime powers retained. These are operations on a source, not on
independent local congruences.

Define core(n) by taking the absolute value and removing only
factors two and three; core(0)=0. The three polynomials are

```text
F_0=X^K-Q, F_+=X^(K+1)-3Q, F_-=3X^(K-1)-Q,
B(a)=core Res(F_0,P_a), A_+(a)=core Res(F_+,P_a),
A_-(a)=core Res(F_-,P_a).
```

The [[theory/g0_cycles/L2507_opposite_anchor_consumer/_index|opposite-anchor consumer]]
proves A_+(a),A_-(a)>0 for nonzero a>=0. Every one of these
norm cores at the actual entry or its stabilized states is divisible
by g. Consequently the positive certificates

```text
C_2 = gcd(A_+(f), B(h_0), A_+(h_0), B(h_1), A_+(h_1)),
C_pm = gcd(A_+(f), A_-(f)),
C_pm0 = gcd(C_pm, B(h_0), A_+(h_0), A_-(h_0))
```

are multiples of g. A strict bound C<D excludes an integer source.
The neutral terms may vanish; the anchors keep the certificate positive.

## Whole-target argument and its gap

1. A hypothetical nontrivial integer cycle supplies the above primitive
   normalized minimum-three unit source with g=D. This is the ordinary
   integer step; a rational source only gives g dividing D.
2. Construct C_2 and C_pm0 using the same source and closed matching.
   Their positivity and full g-divisibility are proved at author tier 0.
3. **Open supplier.** Prove C_2<D or C_pm0<D for every source in this
   domain, or prove the disjunction on integer inputs alone. The separate
   uniform statements are
   [[theory/g0_cycles/L2509_two_state_unit_supplier/_index|L2509 for two states]]
   and [[theory/g0_cycles/L2508_primitive_opposite_anchor_supplier/_index|L2508 for opposite degrees]].
   The stronger entry-only bound C_pm<D also survives the stated tests.
4. Either strict bound contradicts D dividing the certificate and proves
   the target. No unconditional conclusion follows while step 3 is open.

The rational uniform suppliers imply the target. Their converse is
unknown; no strict separation or weaker-keystone standing is claimed.
The integer-only certificate-or-smaller-return formulation in
[[research/g0_cycles/shared_integer_values/balanced_returns/_index|the literal-return sketch]]
is target-equivalent by least-maximum descent and vacuity. That equivalence
does not show that every stronger rational estimate is impossible, or
that this family of methods is exhausted.

The [[research/g0_cycles/shared_integer_values/paired_anchors/coupled_states|coupled-state calculation]]
repairs three consecutive neutral zeros in an actual primitive source.
The [[research/g0_cycles/shared_integer_values/paired_anchors/repairs|root and repetition failures]]
show why the original literal word, its normalization and primitivity
must remain in a size argument. The
[[theory/g0_cycles/L2506_two_doubling_canonicalization/_index|sharp two-doubling bound]]
locates the early observations where initial integer height is still
available: h_t for t>=2 is already the greatest stable representative
of its entire quotient coset. It still depends on the full residue
vector and M, not merely on the reduced denominator.

## The exact remaining estimate

The identity 3F_+-X^2 F_-=Q(X^2-9) controls a common root of the
two anchors. A common prime of their two resultants can instead use
two different roots of P_f. The retained primitive six-state example
has precisely that behavior at nineteen. One stable observation removes
that example, but another primitive source has C_pm0=25 and g=5.
The missing theorem bounds the whole common divisor below D while
permitting such surplus, or couples the residues strongly enough to
remove it. Neither identifying g exactly nor bounding individual
conjugates supplies this inequality.

The [[research/g0_cycles/shared_integer_values/residual_shadows/_index|residual-shadow construction]]
removes an exact cyclic factor in a primitive family at arbitrarily
large source heights. It proves that C_pm0/g is unbounded even after
intersecting with D. Actual second-state witnesses retain whole
denominator prime powers after their maximal common polynomial factor
has been removed. A strict bound for the single residual evaluation
at minus three survives, but does not control other resultant roots.
The tested next construction retains the least closed carry between
marked blocks; the proposed uniform background reset is false.

A clustered perturbation of repeated (3,1,1) blocks gives a direct
full-divisor identity, proved on the repairs page. Its defect span is
unbounded in the general problem, and there is no reduction of arbitrary
sources to that block family. It is a test of the proposed mechanism,
not a whole-target supplier.

## Controls and finite scope

Physical offset c changes f to c*f throughout. The offset-five,
offset-47, offset-59 and offset-125 integer controls retain D in every
certificate. Both multiplier-five integer controls use their actual
multiplier and the corresponding anchor mX^(K-1)-Q. The two signed
3x-1 cycles have negative forcing and D and lie outside positive
stabilization. The 27 transient has literal unit edges but no closing
edge, so it supplies no such certificate.

The [[research/g0_cycles/shared_integer_values/paired_anchors/evidence/_index|evidence contract]]
retains the exact witnesses and replays the finite tests. These include
30,424 primitive minimum-three necklaces through length fourteen,
248 rational cycles inside specified finite boxes, and 4,868 admitted
binary-block trials. Each input is tested at one prescribed
minimum-discrepancy cut; the necklace count is not a count of all rooted
rotations. Neither finite coverage nor a failed relaxation proves or
refutes either uniform supplier. All established arguments here are
author-recorded; no independent review of this route is claimed.
