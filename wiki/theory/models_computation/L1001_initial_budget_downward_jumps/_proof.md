---
name: theory/models_computation/L1001_initial_budget_downward_jumps/_proof
desc: "An expanding return gives a contracting inverse selector for regular initial budgets, contradicting the quadratic cost of explicit outward prefixes."
tags: []
sources: []
created: 2026-10-24T16:31:00Z
updated: 2026-10-24T16:31:00Z
---

# theory/models_computation/L1001_initial_budget_downward_jumps/_proof

Use the notation and uniform constants of the [claim card](_index.md).
The proof uses only finite prefixes of positive integer trajectories.
Different prefixes may have different starts; none is treated as one
infinite exceptional orbit.

## A quadratic lower bound on initial budgets

For an integer L>=2 start at X_0=2^L-1 and Y_0=2^L. For 0<=t<=L,

~~~text
X_t=3^t*2^(L-t)-1,   Y_t=2^(L-t),   d_t=t.        (O)
~~~

For t<L the first endpoint is odd and the second is even, so induction
proves all three identities. The endpoints never meet on this prefix:
at t>=1 equality would require (3^t-1)*2^(L-t)=1. The first endpoint
stays above 1 and the second first reaches 1 at t=L. Thus every displayed
configuration is active, including the final one.

Telescoping the upper drift and applying coercivity at t=L gives

~~~text
f(2^L-1) >= a*L^2-K*L-B.                         (QL)
~~~

This conclusion requires no convergence assumption or estimate on the
remaining trajectory after L.

## An expanding adjacent return

Set

~~~text
u=1817598, v=2072698, M=4194304=2^22,
A=4782969=3^14, C=10623730.
~~~

The following parity words are obtained by literal iteration:

~~~text
u:   0111111111001101101000,
u+1: 1111111111011000000011.
~~~

Both have length 22 and 14 ones. For a parity word of length h and
weight b, the iterate has the form (3^b*n+rho)/2^h; appending a zero
leaves rho unchanged, and appending a one at position h replaces rho
by 3*rho+2^h. The two displayed words give rho=C and
rho=C+M-A=10035065 respectively. Since first h parities depend only
on the residue modulo 2^h, for every integer j>=0 the positive starts

~~~text
n_j=u+M*j,   m_j=v+A*j
~~~

satisfy

~~~text
T^22(n_j)=m_j,   T^22(n_j+1)=m_j+1,   d_22=0.    (ER)
~~~

The identity A*u+C=M*v verifies the intercept. Both final endpoints
exceed 2. Therefore neither trajectory has visited 1 on this prefix,
since an orbit visiting 1 subsequently stays in {1,2}. They cannot have
met either, because their final endpoints differ. The return is active
throughout. Stationarity and the uniform drift give

~~~text
f(m_j) <= f(n_j)+22*K.                           (RB)
~~~

This is the expanding return retained with
[[theory/models_computation/pair_trace/L1401_discounted_potential_obstruction/return_witnesses|L1401's
arithmetic witnesses]]. Its multiplier A/M is greater than one. No claim
that one positive integer follows the return forever is used.

## A bounded downward increment forces logarithmic growth

Suppose, for a contradiction, that some D>=0 bounds
f(n)-f(n+1) for every n>=1. Summing these unit inequalities gives

~~~text
f(x) <= f(y)+D*(y-x),   1<=x<=y.                 (REG)
~~~

For each integer x>=2^27 choose

~~~text
j=ceil((x-v)/A),   m=v+A*j,   n=u+M*j.
~~~

Here j>=0, x<=m<x+A, and

~~~text
n < (M/A)*x+M <= (15/16)*x.                     (INV)
~~~

For the first bound use j<(x-v)/A+1 and
u-(M/A)*v=-C/A<0. For the second, M/x<=1/32 and
32*M<=29*A, so M/A+1/32<=15/16. All these constants are exact
integers. Combining (REG) and (RB) therefore gives

~~~text
f(x) <= f(n)+22*K+D*(A-1),   1<=n<=(15/16)*x.   (DESC)
~~~

Iterate this integer selector until the argument is below 2^27.
There are at most O(log x) steps, because each large argument shrinks
by at least the fixed factor 15/16. The maximum of f on the finite
terminal set is finite. Hence there are constants C_0,C_1, depending
on f,D,K but not x, such that

~~~text
f(x) <= C_0+C_1*log x,   x>=1.                  (LOG)
~~~

Applying (LOG) to x=2^L-1 contradicts (QL), since a>0. Thus no finite
upper bound D on f(n)-f(n+1) exists. Eventual bounds give the same
contradiction: enlarge D to cover the finitely many omitted differences.
In particular an eventually nondecreasing f is impossible.

## Relation to the whole-conjecture argument

The potential hypotheses without (REG) would already imply convergence.
If b were the least positive start not reaching 1, then b-1 reaches 1.
Every iterate of b is at least 3, so, with q=A_H(b),

~~~text
3 <= T^H(b) <= b*(5/3)^q*(1/2)^(H-q).
~~~

Thus A_H(b)>=tau*H-O_b(1), where
tau=log(2)/log(10/3)>1/2, whereas A_H(b-1)=H/2+O_b(1).
The adjacent pair b-1,b remains active forever and has discrepancy
of magnitude at least (tau-1/2)*H-O_b(1). The lower bound on Phi is
quadratic in H, while its telescoped upper drift is at most f(b-1)+K*H.
This is a contradiction. This is the same fixed-integer implication as
the [[research/spine_potential/adjacent_pair_trace/quadratic_trace|quadratic
trace argument]], with a particular proposed supplier.

Conversely, conditional on universal convergence, the function

~~~text
Phi(d,X,Y)=sup_(t>=0) [d+A_t(X)-A_t(Y)]^2
~~~

is finite for every positive X,Y and integer d. After both trajectories
reach {1,2}, their odd-count difference stays bounded. This function
dominates d^2 and is nonincreasing under the pair transition, since the
future set after one step is a subset of the original future set.
It therefore satisfies a=1,B=K=0. Its finiteness is conditional on the
conjecture, so this formula is not a construction proving it.

The existence of an unrestricted stationary potential of this kind is
therefore C-equivalent. The theorem forces any such construction to have
unbounded downward jumps in its initial adjacent budget. It does not
preclude a nonmonotone arithmetic budget, dependence on the original
annulus, absolute odd counts or elapsed time, or an estimate obtained
only after signed averaging. Taking a monotone upper envelope of f does
not preserve (RB) and is not a repair.

## Controls and standing

The holding-clock identity and most parity algebra also hold for the
control maps. For 3x-1 the reversed outward pair 2^L,2^L+1 has discrepancy
-L after L steps. For 5x+1, the adjacent starts 12,13 enter cycles with
odd frequencies 2/5 and 3/7. For 3x-1, adjacent starts 4,5 have odd
frequencies 1 and 2/3. These explicit controls already forbid a universal
quadratically coercive bounded-drift potential on their active pairs.
The supplied argument does not certify either control map's convergence.

The proof is author-recorded. The full finite evidence reconstructs the
two displayed return words, their intercepts, the selector inequalities,
and bounded fixtures for the outward and holding-clock identities.
It provides no independent review or proof of an infinite orbit claim.
