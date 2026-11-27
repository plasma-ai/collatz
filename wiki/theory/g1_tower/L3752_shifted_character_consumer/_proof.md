---
name: theory/g1_tower/L3752_shifted_character_consumer/_proof
title: The shifted character criterion
desc: Exact block residuals, a countable-parameter integer-Hardy quotient, and even-arrival affine separation prove the boundedness criterion.
tags: []
sources: []
created: 2026-10-28T19:54:03Z
updated: 2026-10-28T19:54:03Z
---

# The shifted character criterion

All integrals are normalized Haar integrals. Write alpha=c/(a-2) and
r=a/2. The shifted branches are y -> r y on odd states and
y -> (y+alpha)/2 on even states. Thus a represented block beginning at
tau with length L contributes c_tau D_L(w) to Z_N, where
c_tau=s^tau chi(y_tau) and D_L=1+w+...+w^(L-1). Multiplication by
A=1-w proves the stated residual identity. For a full block L is its
odd-run depth plus one; the terminal block may be truncated, and always
has L=N-tau. Its terminal monomial is included.

## Full norms and the run-variable restriction

Distinct time rows are orthogonal. At a shared block boundary the negative
virtual endpoint and the next positive head have different rational labels:
(y+alpha)/2 != a y/2, since (a-1)x+c>0 on the positive domain.
There are consequently exactly 2B_N distinct unit-coefficient terms in R_N.
This proves ||R_N||^2=2B_N and ||A||^2+||R_N||^2=2+2B_N.

Change the time coordinate to w=s chi(r), preserving product Haar measure,
and set Q_b=y_(tau_b) r^(-tau_b). This coordinate is constant on odd
steps and its ratio across an even step is

    Q_next/Q=(y+alpha)/(a y),

strictly between zero and one. The Q_b are therefore distinct. Conditional
on w their rational characters are orthogonal, regardless of any higher
multiplicative relations. Hence

    ||A k||^2+||k R_N||^2
      =||(1-w)k||^2+sum_b ||(1-w^(L_b))k||^2.

For k(0)=1 each summand has constant coefficient one and norm square at
least one. This proves the degree-independent lower bound B_N+1. The
result does not apply to arbitrary full-character multipliers.

## Residual mass and graph mass

Let M_Z=integral log(1+|Z_N|^2) and M_R=integral log(1+|R_N|^2).
Since integral log|1-w|^2=0,

    M_Z=integral log(|A|^2+|R_N|^2).

The boundary zero set of A has measure zero and log|A| is integrable.
Because |A|^2<=4, M_Z<=M_R+log4. Conversely the pointwise logarithmic
ratio is at most max(0,-log|A|^2). Its mean equals the mean of
max(0,log|A|^2), which is at most log4. Thus M_R<=M_Z+log4.

## Bounded mass forces rationality

Every coefficient chi(y_t) is one integer Laurent monomial in finitely
many prime variables. Suppose M_Z is bounded by C on cofinal cuts. For
each parameter take the time outer function with boundary modulus squared
(1+|Z_N|^2)^(-1). Its two complete Hardy norms sum to one, and its
time-zero coefficient is exp(-m_N/2), where m_N is the time logarithmic
mean. Weak compactness gives limits h,g with g=h Z coefficientwise.
Each fixed coefficient equation has only finitely many bounded monomial
multipliers, so it passes to the weak limit. Lower semicontinuity of
the convex functional integral -log on the time-zero coefficients gives
integral -log h_0<=C/2. Thus h_0 is nonzero almost everywhere with finite
logarithmic mean.

The integer-Hardy quotient lemma proved in
[[theory/g1_tower/L3710_depth_multiplier_criterion/_proof|L3710's determinant argument]]
now applies. Its countable-parameter scope is essential: each finite
Hankel determinant still uses finitely many variables and has nonnegative
logarithmic mean if it is a nonzero integer Laurent polynomial. Filtered
Hankel nuclear norms tend to zero after division by matrix size, forcing
all sufficiently large leading determinants to vanish. The resulting
finite recurrence is over the fraction field of the rational-character
ring. Therefore Z is rational in time.

## Rationality contradicts escape at even arrivals

Use v_t=(a-2)x_t+c, a positive integer. Multiplication of the coefficient
series by the fixed character chi(a-2) preserves rationality and mass.
The branches for v are v -> a v/2 and v -> (v+c)/2. Composing a
length-j word with o odd steps gives

    v_t=(a^o v_(t-j)+c C_word)/2^j,                     (1)

where C_word is a nonnegative integer, positive exactly when the word
contains an even step. Each inserted toll contributes with a positive
coefficient, so this assertion holds for both signs of c.

Clear denominators of a rational recurrence. For all sufficiently late t
it has the form sum_(j=0)^q P_j chi(v_(t-j))=0, with P_0 a nonzero
finite Laurent polynomial. Choose one nonzero monomial of P_0. Its
character in the current row must be cancelled by a past row; distinct
monomials of P_0 cannot cancel one another. Thus for at least one lag
1<=j<=q, v_t/v_(t-j) must belong to a fixed finite set of rational ratios
read from these coefficient polynomials. The order-zero case is already
impossible.

Take t immediately after an even step. Every lag window has an even step,
so for each candidate ratio rho, (1) implies

    (2^j rho-a^o)v_(t-j)=c C_word !=0.                 (2)

For each of the finitely many words and candidate ratios this is impossible
or specifies just one prior state. An unbounded deterministic orbit of
positive integers has no repetitions, and therefore escapes every finite
set. Eventually none of these finitely many states can occur, contradicting
the recurrence.

There are infinitely many even steps: an all-odd tail would make
v_(t+k)=a^k v_t/2^k integral for all k. Since a is odd this forces v_t=0,
contrary to the positive shifted domain. This proves that bounded cofinal
mass implies boundedness. This is where a single actual integer orbit is
used; distinct formal monomials or changing finite realizers do not suffice.

## Converse, controls and standing

A bounded positive integer orbit eventually repeats. If K is its preperiod
and p a period, h=1-s^p cancels every internal periodic row of h Z_N.
The initial and final rows give complete energy at most 2+2K+2p, including
short prefixes. Its logarithmic mean is zero, so Jensen bounds M_Z by
the logarithm of this energy. The mass comparison proves the residual
equivalence too.

No ternary-specific estimate has been used. In particular the positive
3x-1 and 5x+1 cycles are consistent with this criterion. Distinct
monomials alone would be insufficient: the non-orbit sequence y_t=2^(t+1)
has the bounded multiplier 1-s chi(2). The even-arrival argument prevents
that counterexample from being imported into the actual integer setting.
The proof and its use of L3710 remain author-recorded.
