---
name: theory/g1_tower/L3461_projective_source_quotient/_proof
desc: Rational attainment and homogeneous full-content cancellation give the exact quotient norm, with independent precision and complete prefix prices.
tags: []
sources: []
created: 2026-10-27T14:58:22Z
updated: 2026-10-27T14:58:22Z
---

# theory/g1_tower/L3461_projective_source_quotient/_proof

## The homogeneous certificate and its precision warrant

Let $K\subseteq\mathbb Z^m$ be an integer lattice, let
$\mathcal E:K\to\mathbb Z^2$ be an integer linear map, and let
$C(u)=\sum_i w_i|u_i|$, with $w_i>0$ rational. Fix a nonzero
integer vector $v$ in $\mathcal E(K\otimes\mathbb Q)$ and a
rational preimage $u$. Choose a positive integer $\mu$ clearing its
coordinates in an integer basis of $K$. Then $\mu u\in K$ and
$\mathcal E(\mu u)=\mu v$. For a full integral kernel of rational
homogeneous equations, clearing the coefficient coordinates suffices.

Suppose $W_v(Z)$ is an integer linear bank polynomial, homogeneous in
$v$, with content $g>0$. Keep a separate proof that
$2^p\mid W_v(M)$ at the one original positive integer $M$. Also
keep a guard ensuring $W_v(M)\ne0$ and a homogeneous coefficient
certificate $|W_v(M)|\le M C(u)$. These hypotheses, including the
precision, are not consequences of rational lift existence.

Homogeneity gives

$$
 W_{\mu v}=\mu W_v,\qquad
 \operatorname{content}(W_{\mu v})=\mu g,\qquad
 C(\mu u)=\mu C(u).
$$

The independently known precision transports to $p+v_2(\mu)$.
Dividing by full content leaves the same primitive polynomial $W_v/g$,
with valuation at least $p-v_2(g)$, and yields

$$
 \frac{2^{p+v_2(\mu)}\operatorname{odd}(\mu g)}{C(\mu u)}
   =\frac{2^p\operatorname{odd}(g)}{C(u)}. \tag{1}
$$

All multiplier costs cancel. The integer norm inequality then gives
$M\ge2^p\operatorname{odd}(g)/C(u)$. If $p-v_2(g)<0$, this
is merely a weaker bound than the primitive integer's absolute value
being at least one. No source pair divided by $g$ is asserted integral.

Let $\Lambda=\mathcal E(K)$ and let $k(v)$ be the least positive
integer such that $k(v)v\in\Lambda$. Every allowed clearing is a
multiple of $k(v)$; it can be computed from rational coordinates in an
image basis. If the only information is that integral contact vectors
have source precision $e_\Lambda$, then $\mu v\in\Lambda$
implies only precision $e_\Lambda-v_2(\mu)$ for $v$. It does not
permit adding $e_\Lambda$ to an independently unproved precision.

## Exact rational attainment

Define the real quotient norm

$$
 C_{\mathbb R}(v)=\min\{C(u):u\in K\otimes\mathbb R,
                                  \ \mathcal E(u)=v\}.
$$

The affine fiber is nonempty and closed, and $C$ is coercive, so the
minimum is attained. Its defining linear equations have rational
coefficients. Split every coordinate into positive and negative parts,
so that the problem has rational equality constraints, nonnegative
variables, and a rational linear objective. Among optimal solutions
choose one with minimal support. A linear dependence among its active
constraint columns permits a small perturbation in either direction.
A nonzero objective derivative contradicts optimality. If the derivative
is zero, move until a positive coordinate becomes zero, contradicting
minimal support. Hence its active columns are independent; solving this
rational full-column-rank system gives a rational optimum.

Clearing that optimum into $K$ proves

$$
 C_{\mathbb R}(v)=
 \min_{\substack{\mu\ge1\text{ integer}\,,\ \mu v\in\Lambda}}
 \frac{\min\{C(w):w\in K,\ \mathcal E(w)=\mu v\}}{\mu}. \tag{2}
$$

Every term on the right is at least the left, by division by $\mu$.
The cleared rational optimum gives equality, so this is an attained
minimum. Combining (1) and (2) removes the integral-fiber phase from
the enlarged full-content family, conditional on the separate precision
and guard. It does not change the least cost within the original fiber.

## An explicit rational lift within a dimension factor

Let $B_0$ be a row basis of $K$, let $V$ be the matrix of its evaluated
rows, and let $W=\operatorname{diag}(w_i)$. Assume $V$ has rank two.
Put

$$
 H_0=B_0W^2B_0^t,\qquad
 H=(V^tH_0^{-1}V)^{-1},\qquad
 c=H_0^{-1}VH v.
$$

Both Gram matrices are positive definite on their respective spaces.
The rational coefficient row $u=c^tB_0$ evaluates to $v$ and is
weighted orthogonal to the real evaluation kernel: if $V^tz=0$,
then $c^tH_0z=v^tHV^tz=0$. Its squared weighted norm is
$c^tH_0c=v^tHv$. Pythagoras proves least Euclidean norm on the fiber.
Consequently

$$
 C_{\mathbb R}(v)\le C(u)
 \le\sqrt m\sqrt{v^tHv}\le\sqrt m\,C_{\mathbb R}(v). \tag{3}
$$

All quantities and the actual lift are rational. If evaluation is
injective, the rational preimage is unique. For $v\in\Lambda$ it was
already integral, so this construction removes no phase of that fiber.
At the retained rectangular burst cut, the source rank is nine and the
evaluation-kernel rank is seven; that freedom supplies the finite repair.

## Original-source specialization

At a reset with complete original prefix $(S,T,E_0,d)$, retain

$$
 f=\Phi_2(2/3)=-3^d(3^SM+E_0)/2^T.
$$

Take $K(D,L)$ to be the full integral module of pairs of degrees at
most $D$ with $Q\Phi-P=O(X^L)$, and put
$v=(A,B)=(3^DP(2/3),3^DQ(2/3))$. For an integer vector in its
rational image, independently warrant
$A-fB\equiv0\pmod{2^t}$. Integral source coefficients through degree
$N\ge t-1$ determine $f\bmod2^t$, so direct membership in
$\Gamma_t(f)$ is sufficient, including outside the old integer image.

The original-bank polynomial, precision, and positive weights are

$$
 \begin{aligned}
 W_v(Z)&=2^TA+3^dE_0B+3^{S+d}BZ, &p&=t+T,\\
 C(P,Q)&=\sum_{j=0}^D2^j3^{D-j}
       \bigl(2^T|p_j|+3^d(E_0+3^S)|q_j|\bigr).
 \end{aligned}
$$

The triangle inequality and $M\ge1$ give $|W_v(M)|\le MC(P,Q)$,
also for rational coefficient pairs. The content in (1) is that of this
complete original-bank polynomial. A root guard may be a sign certificate
or the exact assertion that $W_v$ has no positive integer root. A family
with no common bank root also suffices if every member meets the cost bound.
Neither a finite positive realizer nor a rational bank substitutes for
one fixed positive integer in the cofinal contradiction.

## Finite same-bank repairs and precision controls

The input source is the exact finite positive burst realizer retained
with L3456. Its original bank has 384 bits, initial depth 3, and known
source coefficients through degree 306. All the following rows use this
same bank and charge the full coefficient cost. At $(D,L)=(80,153)$:

| Evaluated direction | Independent precision t | Clearing bit length | v2 of clearing | Certified paid gain |
| --- | ---: | ---: | ---: | ---: |
| First L3456 obstructed image | 179 | 2646 | 6 | more than 56 bits |
| Second L3456 obstructed image | 181 | 2644 | 4 | more than 57 bits |
| First quotient-metric image | 179 | 2646 | 6 | more than 58 bits |
| Second quotient-metric image | 179 | 2644 | 6 | more than 60 bits |

The two original integral fibers still have all-lift lower costs above
$2^{240}$ and $2^{242}$. The new integral pairs evaluate to multiples
of those images. Their primitive polynomials are unchanged, and the
driver checks both nonzero evaluation and the full integer norm inequality.

The retained quotient-metric pairs at eight further cuts have the following
exact lower bounds on their gains, expressed in bits:

| D,L | First row | Second row |
| --- | ---: | ---: |
| 40,73 | greater than 35 | greater than 24 |
| 60,113 | greater than 44 | greater than 37 |
| 80,145 | greater than 57 | greater than 52 |
| 80,158 | greater than 61 | greater than 59 |
| 80,160 | greater than 61 | greater than 62 |
| 96,172 | greater than 73 | greater than 66 |
| 96,184 | greater than 77 | greater than 76 |
| 112,206 | greater than 86 | greater than 88 |

At the first depth-33 reset of that same finite orbit,
$(S,T,E_0)=(37,77,16809932868825737)$. The local bank is
$(3^{37}M+E_0)/2^{77}$, an integer. With weights
$2^{77}$ and $3^{33}(E_0+3^{37})$, the two rows at $(48,87)$
have local precisions 103 and 140 and original-bank gains above 12
and 32 bits. No restart cost is omitted; no assertion that this anchor
is pd for the complete orbit is used.

The necessity of the precision warrant is explicit. At $(80,153)$,
$v=(1,0)$ has actual precision zero and polynomial 1. Its least
image multiplier has valuation 179, and its least-squares lift clears
with valuation 185. The cleared value has precision 185, not
$179+185$. Primitive division leaves 1 at precision zero and gives
negative paid gain. The vector $(1-27M,1)$ also has value one at the
same original $M$, precision zero, and negative gain.

The constant-bank controls are
$\Phi=1/(1-2X)$ for $3x+1$,
$\Phi=-1/(1-2X^2)$ for $3x-1$, and
$\Phi=7/(1-8X^2)$ evaluated at $2/5$ for $5x+1$.
Their dyadic values are $-3,-9,-25$, respectively. At $(12,13)$
each first quotient-metric row is captured at bank one; its usable
second row has paid ratio at most one. The bounded-digit source of
value $-243$ at $(40,73)$ has the same behavior. Full-family gcd one
therefore remains compatible with capture of all genuinely short vectors.
The control $\Delta(s)=9(s-7)/4096$ is unchanged.

## A fixed direction cannot supply new primitive precision

Fix $v$, the actual source $f$, and finite $t=v_2(A-fB)$. Every
multiple $\mu v$ has exact source precision $t+v_2(\mu)$ and content
$\mu g$. The primitive polynomial and its exact precision
$t+T-v_2(g)$ are unchanged. If a later contact image has common
precision $e'$ and contains $\mu v$, necessarily
$e'-v_2(\mu)\le t$.

Different lifts can lower the coefficient certificate toward (2), but
cannot produce unbounded gain on this fixed nonzero primitive form:
its exact coefficient norm gives a positive fixed lower bound for the
normalized source cost. For the retained L3456 positive row,
$t=179$ and $g=6912=2^8\cdot27$, so primitive precision is 171.
As contact grows from 153 through 160, the least image multiplier
valuations are $0,1,2,3,4,5,12,14$, exactly matching common precision
$179,180,181,182,183,184,191,193$ after subtracting 171 and 8.
These exact multiplier checks are retained in L3459's evidence.
Fresh directions, independently warranted at fresh precision, remain
necessary for the proposed cofinal supplier.
