---
name: theory/g0_cycles/L2292_short_circuit_descent_traps/_proof
desc: "Exact neighborhoods of a unit trap and the trap reached by steepest short circuit addition."
tags: []
sources: []
created: 2026-10-26T23:20:00Z
updated: 2026-10-27T00:01:13Z
---

# theory/g0_cycles/L2292_short_circuit_descent_traps/_proof

[[theory/g0_cycles/L2292_short_circuit_descent_traps/_index|..]]

***

## Objects and complete neighborhood

Use W1 and W2 from
`wiki/theory/g0_cycles/L2289_global_lowbit_selector/evidence/assets/refuting_words.json`.
Reconstruct the unique rational source of each exponent word by affine
composition, and every subsequent state by its literal row. Both words
are primitive, have K=306 and E=485, and have minimum above one. Write
x_i=n_i/d in their common reduced denominator, prime to six. Set
H=max floor(log_2 x_i), l_i=2^(H-floor(log_2 x_i)), u_i=l_i*x_i.

For each triple T, order its vertices by u. Its canonical vector R_T is
the primitive reduction of
(l_j-l_k,l_k-l_i,l_i-l_j); if all heights agree use (1,-2,1).
Keep zero coefficients when recording T, but omit them when defining the
coefficient support of a vector. A primitive reduction divides by the
positive gcd; vectors differing by overall sign are identified when
comparing minimizers.

For a nonzero primitive C in ker_Z(1,l), let its neighborhood consist of
the primitive reductions of pC+qR_T, where T contains at least two
vertices from supp(C), 1<=|p|,|q|<=3, and pC+qR_T is not the zero
coefficient vector. It suffices to take p>0 and gcd(p,q)=1, giving
fourteen multiplier pairs. Common factors disappear in primitive
reduction and an overall sign does not change the norm. Values equal to
zero are counted separately and never treated as certificates.

The omitted cases are harmless to nonincreasing descent: q=0 leaves C
up to sign, while p=0 gives a canonical triangle. The replay checks that
every relevant canonical triangle has norm larger than the trap under
consideration. Thus these cases add no escape.

For z!=0 use N(z)=|z||z|_2|z|_3. With U_i=d*u_i,
N(sum C_i*u_i)=strip23(sum C_i*U_i)/d, computed by exact integers.

## The trap reached from the global canonical minimum

Exhaustion of all 4728720 canonical triples on W2 finds a unique minimizing
vertex set {1,7,12}. In increasing temporal-index coordinates put

\[
\begin{aligned}
 C_0&=-e_1+9e_7-8e_{12},\\
 C_1&=-3e_1+29e_7-54e_{12}+28e_{16},\\
 C_2&=-3e_1+29e_7+e_9-61e_{12}+34e_{16}.
\end{aligned}
\]

All three vectors are primitive and annihilate both columns. Their norms
are approximately 1.619073, 1.393989 and 1.020700 respectively. Exact
comparisons, not these decimals, give

\[
 N(C_0\cdot u)>N(C_1\cdot u)>N(C_2\cdot u)>1,
 \qquad 100N(C_2\cdot u)<103.
\]

The complete results are:

| Current vector | Canonical triples T | Nonzero coefficient combinations | Zero values | Unique minimum up to sign |
| --- | ---: | ---: | ---: | --- |
| C_0 | 910 | 12739 | 0 | C_1 |
| C_1 | 1816 | 25424 | 0 | C_2 |
| C_2 | 3020 | 42280 | 0 | C_1 |

For example C_1=3C_0-2R_(12,7,16), where R is written in its increasing-u
order. Also C_2=C_1-R_(12,9,16). These are permitted moves. At C_2 every
nontrivial permitted move has norm at least N(C_1 dot u), strictly larger
than the current norm. There is no nontrivial equal-norm plateau and no
zero value to be mistaken for success. The unique steepest choices from
the unique minimum canonical triangle therefore reach a strict trap
above one. An algorithm that continues uphill cycles between C_1 and
C_2 under the same steepest-choice rule.

The counts describe multiplier presentations, not distinct resulting
vectors. For a support of size s the number of triples is
binom(s,2)(306-s)+binom(s,3). The only zero coefficient presentation in
the first row is C_0-R_T with T={1,7,12}; it is omitted. Exact zero values
of nonzero vectors would instead be retained in the zero-value column.

## A unit trap already in the two-circuit family

On W1 the states at positions 1,2,3 have equal height 126 and the first
two exponents there are 1,2. Their rows imply

\[
 3x_1+x_2-4x_3=-2.
\]

Thus C=3e_1+e_2-4e_3 belongs to the same annular kernel and has value
-2^127, of norm one. It is a primitive short combination of two
canonical triangles on {0,1,2,3}; the replay verifies this membership.
There are 910 neighboring triples and 12740 multiplier presentations.
Every value is nonzero and has norm greater than two. The least norm is
approximately 2.360584. Canonical triangles alone also have norm above
one in this neighborhood. Consequently allowing nonincreasing moves or
plateaus does not escape this trap.

The strict certificates retained with L2289 have norms below 3/5 on W1
and below one on W2. They are recomputed here. They show that these are
failures of the specified selection mechanism, not failures of the
larger family to contain a certificate on these two cycles.

## An explicit uphill escape

The W2 trap can be escaped if an increase of the norm is allowed. Put

\[
\begin{aligned}
 D&=3e_1-29e_7+4e_9+40e_{12}-34e_{16}+16e_{25},\\
 E&=9e_1-94e_7+27e_9+120e_{12}-110e_{16}+48e_{25}.
\end{aligned}
\]

Then D=-(C_2+R_(12,9,25)) and E=3D-R_(7,9,16), with each R
written in increasing-u order. Both vectors are primitive and both
steps satisfy the same overlap and multiplier bounds. Their norms obey

\[
 N(D\cdot u)>N(C_2\cdot u),\qquad
 0<N(E\cdot u)<3/50.
\]

The norm of D is about 1.591341. This is an exact positive test of
one uphill step followed by a short addition. It refutes any extension
of the trap to arbitrary nonmonotone paths. It does not prove that a
bounded number of uphill steps, or any particular lookahead potential,
must find a certificate on every cycle.

## What quotienting by zero values supplies

Suppose a four-state set has a repeated height at i,k and at least one
other height. With its remaining vertices j,l, a basis of ker_Z(1,l) is
P=-e_i+e_k and the primitive triangle R on i,j,l. Indeed the two kernel
equations reduce to

\[
 (l_j-l_i)c_j+(l_l-l_i)c_l=0;
\]

their primitive one-dimensional solution fixes the coefficient of R,
and the remaining equal-height difference fixes the coefficient of P.
If A=d(P dot u), B=d(R dot u), the value map has image
(gcd(A,B)/d)Z. Its least nonzero norm is strip23(gcd(A,B))/d. Its
zero-value vectors are the multiples of (B/g,-A/g), g=gcd(A,B).
This gives no bound on the coefficients needed to reach the minimum.

Inside W2, the vertices (0,1,2,4) have heights (125,125,124,124).
Here P=-e_0+e_1 and R=-e_2+e_4 form a basis. The least possible
nonzero norm in their full value ideal is 1/d. Nevertheless every
primitive combination pP+qR with |p|,|q|<=3 has nonzero norm greater
than 27. The four vertices belong to the actual closed cycle, but this
is a statement about this selected four-state subset, not all subsets.
It blocks inferring a short certificate from that subset's value ideal.

There are also exact zero values of genuine annular kernel vectors. On
the first four states of W2, with heights (125,125,124,123),

\[
 (3,-11,24,-16)\cdot u=0.
\]

The vector is primitive and annihilates both columns. It does not
contradict the nonzero assertions for the specific neighborhoods above.

## Constant-exponent blocks and controls

On a block of exponent a in {1,2}, put r=1/(2^a-3), rho=3/2^a.
Then x_(i+j)=r+rho^j(x_i-r). For every integer vector C supported in
the block with sum C_j*l_j=0,

\[
 C\cdot u=(x_i-r)\sum_j C_jl_j\rho^j.
\]

The final factor is in Z[1/2]. If it is nonzero its two-prime norm is
at least one. Moreover the norm of an adjacent pair difference is
N(x_i-r), because rho-1 is a signed power of two for a=1,2. Therefore
if that pair has norm at least one, no nonzero annular-kernel
combination supported entirely in the block can certify, regardless of
its support size or coefficient height. Thus a strict certificate cannot
be confined to one constant exponent-1 or exponent-2 block. Larger
exponents are not excluded by this argument. This proves a restriction
on selection, not existence of a cross-block certificate.

All neighborhood algebra and the constant-block identity also hold for
the appropriate affine controls. The integer cycles of 3x-1 through 5
and 17 and of 5x+1 through 13 and 17 remain literal cycles, and every
nonzero integer combination has norm at least one. The contradiction
for a hypothetical integer 3x+1 cycle would require a new strict
supplier using its full positive-unit dynamics. No such supplier is
claimed here.
