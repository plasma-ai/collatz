---
name: research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/quadratic_specialization
title: Seed floors and linear specialization of the quadratic certificate
desc: |
  The quadratic sign-cone floor has a square-root ceiling and loses
  height arrival at its stated data horizon on the sparse face. Setting its leading evaluation
  to zero gives a linear certificate, but a coefficientwise positive
  selector is infeasible at the tested H1-word levels. Normalizing the
  remaining evaluation exposes a residue-dependent height cost.
  Nonvanishing on actual H1 words remains unproved.
tags: []
sources: []
created: 2026-10-21T16:13:22Z
updated: 2026-10-21T16:13:22Z
---

# Seed floors and linear specialization of the quadratic certificate

***

The [[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/quadratic_certificate|quadratic
construction]] proves that many kernel vectors are affordable on words
of regular even density. It does not prove that one of them is nonzero
at the actual seed. This page attempts two ways to select such a vector:
the sign cone, and a linear specialization with prescribed signs or a
small evaluation. The first has a precise timing limitation. The two
linear selectors have the finite failures and remaining obligations
below. None supplies the missing TENDING-specific demand.

All arguments here are author-recorded by Plasma AI, tier 0. The finite
checks in [evidence/main.py](evidence/main.py), leg 22, test the stated
identities and witnesses. They establish no asymptotic supply of
certificates.

## The finite floor and its timing ceiling

Keep `N=x_0+1`, `q0=2/3`, `M=L+K`, `c_n=2^E_n-2^E_(n-1)`,
`f=sum c_n q^n`, and the quadratic kernel of Lemma Q1. Write

    p=M+1+beta_(L,K),
    (a,b,c)=3^L(A(q0),-B(q0),C(q0)).

When `a,b,c` are nonnegative integers and not all zero, every positive
realizer satisfies

    a N^2+b N+c >= 2^p.                                    (F1)

This follows because the left side is a positive integer divisible by
`2^p`, by Lemma Q1. Define the finite seed floor

    Psi_N = min{u>=1 : a u^2+b u+c >= 2^p}.

If `a=b=0`, existence of a finite positive realizer forces `c>=2^p`,
so the floor is just one. The floor for the original seed `x_0` is
`Psi_N-1`. A sign certificate alone therefore does not imply a growing
floor: the constant term can already pay the entire modulus.

**Proposition Q5 (quadratic timing ceiling).** If `a>=1`, then

    Psi_N <= ceil(2^(p/2)).                                (F2)

Consequently, if `E_n=o(n)`, the homogeneous clock has
already reached this floor's scale by the certificate's stated data
horizon `t_M`, for every admissible choice of `L,K` with sufficiently
large `M`. More specifically, at `K=L+1`, if
`E_n=kappa n+o(n)` with fixed

    0<=kappa<(4 log2(3)-6)/5,

the same comparison holds. It does not determine whether a particular
witness could have been certified from less prefix data.

*Proof.* At `u=ceil(2^(p/2))`, the term `a u^2` alone is at least
`2^p`; this proves (F2). The coefficient data through odd index `M`
are available by time `t_M=M+E_M`. The homogeneous clock there obeys

    log2 P_(t_M)=M log2(3)-M-E_M.

In the sparse case, `beta<=E_K<=E_M=o(M)`, so (F2) gives
`log2 Psi_N<=M/2+o(M)`, whereas
`log2 P_(t_M)=(log2(3)-1)M+o(M)`. The latter coefficient is larger
because `9>8`. Thus changing the ratio of constraints to degree
does not repair this timing comparison on the sparse face.

For `K=L+1`, regularity gives
`beta_(L,L+1)=kappa L+o(L)`: this follows directly by taking the
minimum in its definition, with uniform `o(L)` error over indices at
most `L+1`. Hence

    log2 Psi_N <= (1+kappa/2)L+o(L),
    log2 P_(t_M)=2(log2(3)-1-kappa)L+o(L).

The second coefficient exceeds the first in the displayed range of
`kappa`. Thus `P_(t_M)>Psi_N`. When `Psi_N>1`, for any positive integer scale
`k<=floor(log2(Psi_N-1))`, its first height arrival `n*(k)` is at
most `t_M`. At `K=L+1` in the sparse case the positive margin is
`(2 log2(3)-3)L+o(L)`, with `2 log2(3)-3>0` because `9>8`. ∎

This is a limitation of the **finite sign-cone floor using Q1's
modulus**, not a disproof of (BalQ), of a direct asymptotic exclusion,
or of all quadratic instruments. Extra precision beyond `p`, or a
specialization with `a=0`, changes the calculation. For any nonnegative
integer polynomial of seed degree `D>=2`, the analogous floor from a
modulus `2^p` is at most `ceil(2^(p/D))`; increasing the seed degree
alone cannot repair this sparse-face arrival loss. The word's
subsequent extension is not needed for this finite timing comparison.

### The four schedule checks

Leg 22 uses exactly these finite prescriptions, each with a final even
letter: backward separation with depths `i` and gaps `2i`, `1<=i<=34`;
forward separation with depth `i` at odd `i` and depth one at even `i`,
all gaps one, `1<=i<=49`; escape depths `2,...,35`, all gaps one; and
the nine-run staircase starting at depth three and applying
`d' = ceil(d log2(3))` eight times, all gaps one. These are the
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|door's
mandatory schedule types]]. Positive seeds are obtained by the affine
parity lift and the entire prescribed prefix is checked, including
the exact final depth. Their seed bit lengths are respectively
1785, 695, 663 and 369.

One exact sign-cone witness for each row is retained in
[quadratic_schedule_witnesses.json](evidence/assets/quadratic_schedule_witnesses.json).
The floors are for `N`; the timing scale is
`k=floor(log2(Psi_N-1))`. A dash means that the clock has not reached
`2^k` by `t_M`, not that it never reaches it.

| Schedule | `L` | `Psi_N` | `t_M` | `k` | First arrival by `t_M` |
| --- | ---: | ---: | ---: | ---: | ---: |
| Backward separation | 20 | 1753 | 113 | 10 | — |
| Backward separation | 40 | 9130438 | 237 | 23 | — |
| Forward separation | 20 | 16480 | 52 | 14 | — |
| Forward separation | 40 | 1970493 | 97 | 20 | 67 |
| Escape | 20 | 3253 | 48 | 11 | 36 |
| Escape | 40 | 618257 | 92 | 19 | 55 |
| Staircase | 20 | 1885 | 45 | 10 | 26 |
| Staircase | 40 | 374454 | 86 | 18 | 42 |

Every floor is below its actual finite positive seed; no finite
staircase is excluded. For the formal zero-tail continuation used in
the schedule check, backward separation has clearance zero at its
late anchors, while its prefixes admit certificates and floors anyway.
Thus neither possession of a sign certificate nor growth over these
two levels is a TENDING test. The forward word retains its shallow
non-pd anchors; they are not discarded from the matrices. The escape
word's finite floors grow, while their arrival is already late.
These checks calibrate the algebra and its horizon. The formal
continuations do not determine the positive prefix realizers' whole-future
pd predicates. The checks do not pass the door's demand-law bar or
prove an infinite-word statement.

## Linear specialization and an attempted sign selector

To avoid the square-root ceiling, impose `A(q0)=0`. Gauss's lemma
gives `A=(2-3q)U` with `U` integral and `deg U<=L-1`. Keep `deg B<=L`
and the same kernel equations and truncation `C`. Let `W` be the
actual orbit-value series, so `(2-3q)W=N+f`.

**Proposition Q6 (specialization identity).** For any such `U,B`, with
`C=-[(2-3q)U f^2+B f]_(<=L)`,

    I_N=-2^(L+1) [U f^2+B W]_L.                            (F3)

The identity itself needs no kernel equations. When the equations
hold, Q1's congruence also holds. In particular, if the coefficients
of `U` and `B` are nonnegative and `B` is nonzero, then `I_N<0` on
every positive realizer: every coefficient of `W` is positive. If
`B=0`, the same strict conclusion needs `[U f^2]_L>0`.

*Proof.* Put `Z=U f^2+B W`. Then
`(2-3q)Z=(2-3q)U f^2+Bf+NB`. Truncation at degree `L`, followed by
evaluation at `q0`, gives
`3^L(NB(q0)-C(q0))=2^(L+1)Z_L`. Since `A(q0)=0`, negating this
identity is exactly (F3). ∎

This is a concrete nonvanishing selector, using positivity of the
actual orbit values rather than formal irreducibility. Its feasibility
was tested before any height theorem was assumed. The constraint
matrix on the `2L+1` coefficients of `(U,B)` has rows

    T_(n,i)=2[f^2]_(n-i)-3[f^2]_(n-i-1),   0<=i<L,
    T_(n,L+i)=c_(n-i),                     0<=i<=L,
    L<n<=2L+1.                                             (F4)

At `L=10,20,40`, on both the escape word and the dense H1 word
`1^(4s)0(10)^(3s-ceil(sqrt(s)))`, there is **no nonzero nonnegative
real vector** in this kernel. Exact integer vectors `lambda` retained
in leg 22 prove this: every coordinate of `lambda^t T` is positive.
If `Tv=0` and `v>=0` were nonzero, then
`0=lambda^t Tv>0`, a contradiction. For example, at `L=10` on escape,

    lambda=(12,29,22,21,8,0,-7,-10,-9,-6,-3),

and the least coordinate of `lambda^t T` is eight. The full six
witnesses are checked with integers, without an optimization solver.

*Post-mortem.* This coefficientwise selector fails before coefficient
height matters at all six tested levels. It is stricter than the
evaluation sign cone. These finite obstructions do not refute an
infinitely-many-level selector, and do not rule out signed `U,B`.
No construction of suitable later levels follows from TENDING.
The proposed repair therefore needs a different sign argument; simply
applying a product bound to this cone supplies nothing.

## Prescribing a small remaining evaluation

The next attempt allows signed coefficients and instead makes the
linear coefficient of the seed small. Let `mathcal B` be the full
integer kernel of (F4), now with `L<n<=M`, and define its evaluation
ideal by

    {3^L B(q0):(U,B) in mathcal B}=g_L Z,

with `g_L>=0`. A primitive kernel basis computes this ideal by a gcd.
This is an image statement, not a height bound for a preimage.

There is no general polynomial-evaluation difficulty in producing
`3^L B(q0)=1` alone: coefficients of absolute value at most two
suffice. Indeed every integer `v` with `|v|<=2^(L+1)` is a sum
`sum_(i=0)^L b_i 2^i 3^(L-i)` with `|b_i|<=2`. For the induction,
choose `b_L` in `{-1,0,1}` so that `v-b_L 2^L` is divisible by three;
its quotient has absolute value at most `2^L`, and the degree-zero
case is immediate. The hard condition is the simultaneous kernel
membership in (F4).

There is a cheap arithmetic lower bound on the cost of that condition.
For the word prefix define

    nu_p = -sum_(n=0)^M c_n 2^n 3^(-n) mod 2^p,
    r_L = min(g_L nu_p mod 2^p, 2^p-(g_L nu_p mod 2^p)).

**Proposition Q7 (normalization cost).** Every vector of `mathcal B`
with `3^L B(q0)=g_L` and coefficient height
`H=max(H((2-3q)U),H(B))` satisfies

    3^L C(q0) = g_L nu_p mod 2^p,
    H >= r_L / (3^(L+1)(S_L^2+S_L)),                       (F5)

when `S_L>0`. The first formula is a congruence. If the denominator
vanishes, the corresponding assertion is simply `r_L=0`.

*Proof.* Terms of `f` after degree `M` have valuation at least
`M+1+E_M>=p` at `q0`; the congruence therefore uses only this prefix.
With `A(q0)=0`, the formal certificate congruence is
`-g_L nu_p+3^L C(q0)=0 mod 2^p`. Hence
`|3^L C(q0)|>=r_L`. The estimate
`|C(q0)|<=3H(S_L^2+S_L)` follows from the coefficient bound in Q1's proof,
including the zero vector.
This gives (F5), without a positive integer realizer. ∎

At `L=20`, `K=38`, the escape word has `g_L=4` and the fluctuating
depth word `d_j=j+4+popcount(j) mod 2`, `j>=0`, has `g_L=1`. In both
cases the lower bound (F5) already exceeds
`3^(M-L)/2^M`. That comparison is exact in leg 22. The latter is the
optimistic height allowance obtained by asking
`3^L H(2/3)^M<1` at the real place, even before paying for the growth
of the tail coefficients. Thus the proposed normalized real-place
construction cannot work at these levels at any height within that
allowance. This is a finite lower bound, not merely a large output
from a lattice reduction algorithm.

*Post-mortem.* A small evaluation ideal does not supply a small lift.
The kernel forces the constant evaluation to follow the actual word's
residue at the full modulus. An extended-gcd representative followed
by reduction in the zero-evaluation lattice did not remove this cost
on the tested words. No bound on that affine lift is supplied by Q2's
homogeneous product bound. Reopening needs an estimate controlling
both that lift and its constant evaluation at infinitely many scales
of the same word. A new name for the original seed's residue is not
such an estimate.

## What survives and what is still owed

The height theorem remains intact at its regular-word scope. Formal
nonalgebraicity also remains intact, but does not solve specialization:
an irreducible polynomial can vanish at `(q0,-N)`, for example
`(z+N)^2+3q-2`. Nor do arbitrarily long zero runs bound the increasing
degree of the auxiliary polynomials. No common polynomial relation,
bounded-degree persistence, or estimate paying the passage between
levels has been proved.

The live certificate obligation is affordable nonvanishing at the
actual positive seed. Rank-three evaluation is sufficient and stronger
than necessary; an affordable sign witness is another sufficient
choice. The full-kernel height, the sign selector, and the normalized
evaluation are distinct conditions. None now has a construction using
the eventual **every** pd-anchor clearance quantifier of H1. In
particular `Q_r<=5d_r` and the interior test `5a>=Q_r` do not imply
zero even density, all-pd anchors, or any of those selection conditions.

There is consequently no whole-H1 `Psi` with proved unboundedness,
no payment in the stretch-exit injection currencies, and no new
inequality to compose with L578 or L579(vi). The separate sustained
margin-count premise F(V) is unchanged. These failures concern the
attempted selectors and the stated quadratic floor; they do not
exhaust all certificates or all routes to L527.
