---
name: theory/g2_divergence/L4405_orbit_hardy_interpolation_criterion/_proof
title: Fixed-source compactness, outer factors, and separated orbit exponents
desc: Two compactness constructions feed the integer Hardy quotient criterion; fixed-lag separation rules out a rational marked series for an unbounded shortcut orbit.
tags: []
sources: []
created: 2026-10-26T18:20:00Z
updated: 2026-10-26T18:20:00Z
---

# Fixed-source compactness, outer factors, and separated orbit exponents

We prove the equivalences of
[[theory/g2_divergence/L4405_orbit_hardy_interpolation_criterion/_index|L4405]].
All prefixes are from the same n. Let M_N be the normalized integral
over T^2 of log(1+|F_N|^2).

## Rationality versus actual shortcut dynamics

A bounded positive integer orbit is eventually periodic by
determinism on a finite set. If its preperiod is K and period p,
(1-s^p)F is a polynomial, so F is rational.

Conversely an unbounded deterministic positive integer orbit tends
to infinity: infinitely many visits to a bounded set would repeat
a state and make it eventually periodic. For any fixed j>=1 a
length-j branch composition has the form

$$
x_{t+j}=\frac{a^o}{2^j}x_t+\frac{B_w}{2^j},
\qquad 0\leq o\leq j.
$$

There are finitely many words w. Since a is odd, a^o cannot equal
2^j. Consequently

$$
|x_{t+j}-x_t|\longrightarrow\infty
\quad\hbox{for every fixed }j\geq1.
\tag{1}
$$

A rational F gives, after clearing denominators, a nonzero fixed
polynomial recurrence

$$
\sum_{k=0}^q q_k(u)u^{x_{t-k}}=0
$$

for all sufficiently large t, with q_k in Q[u]. By (1), the finite
exponent supports of the nonzero summands are eventually disjoint.
They cannot cancel. This proves (ii) => (i).

The actual dynamics is essential here: x_t=t+1 has the unbounded
rational graph series u/(1-su), and fails (1).

## Bounded quadratic fits have a nonzero Hardy limit

Assume (iii). Weak compactness in H^2(D^2) gives subsequences
h_j -> h and h_j F_(N_j) -> g weakly, with bounded norms.
Coefficient evaluations are continuous, so h(0,0)=1.
For each time and spatial coefficient the product relation is a
finite sum, and the coefficients of F_(N_j) eventually equal those
of the fixed F. Hence g=hF. Both functions are Hardy and h is
nonzero. By
[[theory/g2_divergence/L4404_integer_hardy_quotient_rationality/_index|L4404's
bidisk implication]], F belongs to Q(u)(s).

If the orbit is bounded, set h=1-s^p. In hF_N, the first p
time rows and the last p rows each have energy at most p.
The other possibly nonzero rows are within the preperiod, at
most K of them, and each is a difference of two unit monomials
of energy at most two. Thus for N>=p,

$$
\|h\|_2^2+\|hF_N\|_2^2\leq2+2K+2p.
\tag{2}
$$

If N<p the two time blocks of the product are disjoint and its
energy is 2N, so (2) still holds. This proves (i) => (iii),
including all terminal coefficients.

## A time outer factor for logarithmic mass

Assume M_(N_j)<=C along a sequence tending to infinity.
For fixed u on the circle define

$$
w_N(\theta,u)=1+|F_N(e^{i\theta},u)|^2,\qquad
m_N(u)=\int_{\mathbb T}\log w_N(\theta,u)\,\frac{d\theta}{2\pi},
$$

and

$$
b_N(s,u)=\exp\left\{-\frac12\int_{\mathbb T}
 \frac{e^{i\theta}+s}{e^{i\theta}-s}
 \log w_N(\theta,u)\,\frac{d\theta}{2\pi}\right\}.
\tag{3}
$$

This is analytic in s and measurable in u. The real part in the
exponent is the Poisson integral. Thus |b_N|<=1, its time-boundary
modulus squared is 1/w_N, and |b_N F_N|<=1 on that boundary and
in the time disk. Also

$$
0<b_N(0,u)=e^{-m_N(u)/2}\leq1,\qquad
\int-\log b_N(0,u)=M_N/2\leq C/2.
\tag{4}
$$

Take weak-star subsequential limits h and g of b_(N_j) and
b_(N_j)F_(N_j) in the unit ball of L-infinity(T^2).
This sequential extraction is available because L1(T^2) is
separable. Nonnegative time frequencies are preserved. Their time
Fourier coefficients h_t(u),g_t(u) are square summable in L2(u).
For fixed t, the product identity involves only the first t+1
coefficients of F_N, which are eventually fixed polynomials.
Multiplication by each of those polynomials preserves weak-star
convergence. Thus g_t=sum_(k<=t)h_k f_(t-k).

The time constant coefficient h_0 is real with 0<=h_0<=1.
The convex functional v -> integral -log v on that interval
is weak-star lower semicontinuous. One direct proof uses

$$
-\log x=\sup_{q>0}(1+\log q-qx)
$$

and then suprema over bounded measurable simple choices of q.
Equation (4) therefore gives integral -log h_0<=C/2.
In particular h_0>0 almost everywhere and has finite log mean.
The parameter version of L4404 applies and proves (iv) => (ii).
There is no use of a trace limit at u=-1 or an assertion that h
is analytic in u.

## Quadratic energy bounds the logarithmic obstruction

For any polynomial h(s,u) with h(0,0)=1, iterated one-variable
Jensen inequalities give integral_(T^2) log|h|>=0. Therefore

$$
\begin{aligned}
\log\bigl(\|h\|_2^2+\|hF_N\|_2^2\bigr)
&=\log\int |h|^2(1+|F_N|^2)\\
&\geq2\int\log|h|+M_N\geq M_N.
\end{aligned}
\tag{5}
$$

The logarithm of a nonzero polynomial is integrable on the
distinguished boundary; the same inequalities follow by regularized
logarithms and radial limits if a boundary zero occurs.
The uniform choice (2) proves (i) => (iv), completing all implications.

## Controls and scope

The positive signed cycle 5,7,10 is accepted by h=1-s^3.
The ordinary seeds 3,21,27 have respectively K=4,5,69 and p=2,
so (2) gives 14,16,144. These are same-source bounds, not
uniform bounds over increasing seeds.

For the translation graph x_t=t+1, h=1-su gives total energy
four and M_N<=log 4, consistently with rationality. For the
doubling graph x_t=2^t,

$$
\int|F_N|^2=N,\qquad \int|F_N|^4=2N^2-N.
$$

Equality of two sums of powers of two forces the same unordered
pair, giving the fourth-moment formula. Cauchy-Schwarz on the set
|F_N|^2>=N/2 gives its measure at least
N^2/(4(2N^2-N))>=1/8. Hence

$$
M_N\geq\frac18\log(1+N/2)\longrightarrow\infty.
$$

That graph is not a shortcut orbit. Quinary finite prefixes may
obey the same fourth-moment identity; this proves no infinite
quinary behavior. The consumer itself does not distinguish three
from five. A ternary-specific input must enter the still-missing
uniform estimate in the application.
