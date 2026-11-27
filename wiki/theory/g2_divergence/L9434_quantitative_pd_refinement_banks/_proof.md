---
name: theory/g2_divergence/L9434_quantitative_pd_refinement_banks/_proof
title: "Proof: Quantitative actual-pd refinement banks"
desc: "A computable span and four adjacent refinements give full digit parity rank near every sufficiently late shallow pd endpoint without finite deposits."
tags: []
sources: []
created: 2026-10-28T03:48:09Z
updated: 2026-10-28T03:48:09Z
---

# Proof: Quantitative actual-pd refinement banks

***

Use the positive shortcut map x -> (3x+1)/2 at odd x and x/2 at
even x, on one fixed positive integer x_0. Put z_t=x_t+1 and z_0=x_0+1.
Let O(t) count odd steps before t and define E_t by

    2^t z_t=3^O(t) z_0+E_t.

Write c_t=E_t/3^O(t), w_t=(3^O(t)+E_t)/2^t,
ell_t=floor(log_3 w_t), theta_t=log_3 w_t-ell_t,
k_t=O(t)-ell_t, rho=log_3 2 and K_s=ceil(s rho).
Under DIV (x_t tends to infinity), w_t tends to infinity,
R_t=z_t/w_t=(z_0+c_t)/(1+c_t) tends to R in [1,z_0], and

    theta_(t+1)=theta_t-rho+b_t mod 1, b_t>=0, b_t -> 0.

These are the deposit-free normalization conclusions of L4358.
A time t is pd when 3v_2(z_t)-2t dominates the same score at every u>=t.
H2 says some fixed V bounds the depths at cofinally many such times.
All other pd starts, including deep interior ones, remain eligible.

At legal refinement h>=0, a_t=ell_t-h lies in [0,O(t)],
u_t^h=floor(z_t/3^a_t), and the complete original pair is

    p_t^h=(3^(h+k_t), 2^t u_t^h-3^(h+k_t)z_0).

Both adjacent levels must exist before using
p_t^(h+1)-3p_t^h=(0,2^t d_t^h), d_t^h in {0,1,2}.
The aligned window of rows 0,...,M is

    W_s^h(t)=3^(K_s-k_(t+s)+k_t) u_(t+s)^h,
    D^h(t)=W^(h+1)(t)-3W^h(t).

A clean phase window has clocks and floors equal to the limiting formulas
at theta=theta_t. On a clock sector put

    a_s=ceil(s rho-theta), n_s=3^a_s 2^(M-s),
    y=3^h R 3^theta/2^M.

Then the unaligned quotient is floor(n_s y), and its aligned multiplier
is 3^(K_s-a_s), either one or three. Parity is unchanged. Increasing h
by one replaces y by 3y. Equivalently, the row-s digit parities are
those of floor(3^(h+j+1)R 3^phi)-3floor(3^(h+j)R 3^phi),
where phi is the fractional part of theta-s rho. Endpoint choices
have zero measure.

## Late phase blocks

Write rho=log_3 2 and theta_(t+1)=theta_t-rho+b_t mod 1, where b_t>=0
and b_t tends to zero under DIV. For a nonzero integer j put
lambda=exp(-2 pi i j rho). Comparing the sum of exp(2 pi i j theta_t)
on a block of N terms with its one-step shift gives

    |(1-lambda) S/N| <= 2/N + 2 pi |j| sup_(t>=b) b_t.

Thus every such Fourier average tends to zero when b,N both tend to
infinity. Equivalently, every fixed finite partition into phase intervals
has its Haar frequencies on all sufficiently long sufficiently late blocks.
This also follows by dividing into fixed rotation-net blocks. No limit of
Q_t itself is needed. The convergence is not a quantitative bound on the
first suitable onset.

There is a useful fully finite version. If gcd(p,q)=1 and
|rho-p/q|<1/q^2, a q-term rotation block differs pointwise, on the circle,
from the translated rational q-grid by less than 1/q. An interval count
therefore differs from q times its length by at most four. For a union of
at most J intervals the error is at most 4J. Such coprime p,q exist with
arbitrarily large q: use the elementary continued-fraction convergents.
The condition may be certified by rational bounds for logarithms, or by
3^(pq-1)<2^(q^2)<3^(pq+1). A finite algorithm searches until the desired
lower bound on q is met. This is computability, not a polynomial span bound.

For any fixed q and window length M, the actual block through q+M steps
is uniformly close to this rotation after a sufficiently late onset. Also
R_t tends to R in [1,z0], and all the fixed levels eventually exist.
Consequently the actual quotient rows and modified clock rows agree with
their phase formulas outside small neighborhoods of their finitely many
boundaries. Boundary points themselves can be discarded at their counted
cost. The full original pd mask is retained; this is not a depth cutoff.

## Phase measure and the full actual pd mask

For a periodic indicator f of period two and mean p, its integral
primitive after subtracting p has absolute value at most two when
started at an arbitrary point. Integration by parts against dy/y gives

    |integral_A^B (f(y)-p) dy/y| <= 2/A.

L9433 bounds the period probabilities by 1/3 or 8/27. The theta circle has at most M+1 clock sectors. On each, y>=3^h R/2^M
and dtheta=dy/(y ln 3). Therefore each bad-set phase measure is at most its applicable uniform
period upper bound plus

    epsilon_h = 2(M+1)2^M/(3^h R ln 3).

Choose h to be the least integer with

    3^h >= 60(M+1)2^M.                         (H)

Since R>=1 and ln 3>1, epsilon_h<1/30. The two-level common annihilator
set has phase measure less than 11/30. A codimension-three one-digit
set, or a three-digit-layer common annihilator set, has measure less
than 8/27+1/30, also less than 11/30.

A bound on all floor and clock boundaries for rows 0,...,M and the
four refinements is

    J=(M+1)(80*3^h*z0+8).

Indeed each row at refinement h+j has at most 2*3^(h+j)R+2 boundaries,
and sum_(j=0)^3 3^j=40. This deliberately overcounts shared boundaries.
Choose a coprime rational approximant p/q as above with

    q > 1200(J+V+1).                           (Q)

At all sufficiently late onsets, all phase and R errors on q+M steps
are small enough that an actual mismatch is confined to distance less
than 1/q of one of these J ideal boundaries. Such neighborhoods contain
at most 6J rotation points. A bad-set count costs at most 4J more than
its Haar measure. Thus, uniformly for every annihilator or subspace in
question, the total bad-or-dirty starts number at most

    (11/30)q + 10J.

At every sufficiently late original pd endpoint T with depth <=V, the
q-term interval ending at T has at least (2q-3V)/5 ORIGINAL pd
starts, by the score inequality in L4367. (Q) leaves a strict margin
between this lower bound and the preceding upper bound. All actual pd
starts are considered, including arbitrarily large interior depths.
Dirty starts can be given zero coefficients; their entire count was paid.

Consequently, on every such late interval:

1. The joint aligned columns at refinements h,h+1 have full row rank
   M+1 over F_2.
2. The one-layer digit columns D^h have row rank at least M-1. At most
   two of the original full columns complete a parity basis.
3. The three digit layers D^h,D^(h+1),D^(h+2) have full row rank M+1.

This is a deposit-free original-pd extraction with a specified computable
span q and h log_2 3=M+O(log M). It covers both pd alternatives through
the same shallow-endpoint count. The onset is not effective. No short
span proportional to M, no low-weight integral lift and no unbounded
primitive surplus follows just from these ranks.

Take the q starts in (T-q,T], so the suffix-count endpoint convention
is exact. Since q/30>40(J+V+1), the margin exceeds 10J+3V/5.
A deficient joint bank would have a nonzero annihilator containing
every clean pd start, contradicting the bound. A digit space of
codimension at least three similarly contradicts its subspace bound;
the three-layer annihilator estimate gives full rank. Because the joint
full columns span, at most two of them extend a basis of the one-layer
digit space. No coefficient estimate follows from this extension.

The boundary bound counts each floor's entire circle partition, including
clock reset, without another factor for the clock sectors. Every start
retains its full original prefix. Only vanishing phase increments,
convergence of R_t and existence of fixed refinements are used:
c_t need not tend to a finite value.
