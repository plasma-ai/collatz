---
name: theory/models_computation/tao_power_rate/L1159_stationary_collision_growth/_proof
title: Proof of stationary collision growth
desc: Self-similarity forces overlap of branch supports, preventing an L2 density and giving positive collision increments.
tags: []
sources: []
created: '2026-10-24T15:42:17Z'
updated: '2026-10-24T15:42:17Z'
---

# Proof of stationary collision growth

***

Let `S_a(x)=2^(-a)(1+3x)`. Independence of the first increment gives

    mu=sum_(a>=1) 2^(-a) (S_a)_*mu.                    (1)

Each `S_a` maps `Z_3` onto `2^(-a)+3Z_3` and multiplies Haar measure
by `1/3`.

## No square-integrable density

Suppose `mu=f lambda` with `f in L2`. Since `f` is a probability density,
it is nonnegative and nonzero. The branch density is

    g_a(x)=3 f(S_a^(-1)x) 1_(x in 2^(-a)+3Z_3),
    ||g_a||_2^2=3||f||_2^2.

The series in (1) converges absolutely in L2. Expanding its squared norm,
using nonnegative cross products and `sum_a 4^(-a)=1/3`, yields

    ||f||_2^2=||f||_2^2
                +sum_(a!=b)2^(-a-b) integral g_a g_b.

All cross products must vanish. But if `E={f>0}`, each set `S_a(E)`
has the same positive Haar measure `lambda(E)/3`. For infinitely many
even `a`, these sets lie in `1+3Z_3`. They cannot be pairwise essentially
disjoint in a space of finite measure. This contradiction proves the
no-L2 assertion.

## Absolute continuity and the exact increment

Let `f_n` be the density constant on each coset modulo `3^n`, with value
`3^n mu(r+3^n Z_3)` on that coset. The projections are consistent because
all later summands in `X` vanish modulo `3^n`. Tao's Proposition 1.14 gives

    ||f_n-f_m||_1 <= C_A m^(-A),        n>=m>=1.

Thus `f_n` is Cauchy in L1 and converges to a density `f` of `mu`.
Indeed integration over any fixed coset passes to the limit and gives its
original `mu` mass. This derives the only use of the source theorem.

Parseval or direct counting gives `T_n=||f_n||_2^2`. Conditional on equal
first increments `a_1=aprime_1=a`, equality modulo `3^n` is equivalent to
equality of the two fresh tails modulo `3^(n-1)`. Its contribution to
`T_n` is

    3^n sum_a 4^(-a) P(Xtail=Xtailprime mod 3^(n-1))
       =T_(n-1).

Subtracting proves the stated increment identity. Equivalently, it is
the sum of squared Fourier coefficients of exact level `n`.

## Positive lower limit of the increments

Now use the L1 density and its branch densities `g_a`, without assuming
they lie in L2. The same support argument supplies distinct even integers
`a,b` such that `integral g_a g_b>0`, possibly infinite. Let `E_n` denote
conditional expectation onto cosets modulo `3^n`. Martingale convergence
gives `E_n g_a -> g_a` and `E_n g_b -> g_b` almost everywhere. Fatou gives

    liminf_n integral (E_n g_a)(E_n g_b)
          >= integral g_a g_b >0.

The left side, multiplied by `2^(-a-b)`, is one nonnegative off-diagonal
term in `T_n-T_(n-1)`. Hence its lower limit is strictly positive.
For sufficiently large `n` the increment is bounded below by a fixed
positive constant; summing and absorbing finitely many levels proves
`T_n>=c n-C`.

The equal-letter calculation is critical at base three: its coefficient
is `3 sum_a 4^(-a)=1`. Replacing three by five changes that coefficient
and does not reproduce the same increment identity. Nothing in the proof
asserts exponential L1 mixing or a bound for a single integer orbit.
