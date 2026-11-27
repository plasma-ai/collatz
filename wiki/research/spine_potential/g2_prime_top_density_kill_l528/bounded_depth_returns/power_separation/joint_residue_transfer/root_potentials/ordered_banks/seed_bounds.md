---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/seed_bounds
title: "Seed heights, logarithmic consumers and short runs"
desc: "Exact HG/LOG implication directions, a charged two-coordinate Subspace estimate and sharper zero-constant short-run bounds."
tags: []
sources: []
created: 2026-10-27T19:15:26Z
updated: 2026-10-27T19:15:26Z
---

# Seed heights, logarithmic consumers and short runs

***

Use the [[theory/g2_divergence/L4762_moving_centre_envelope/_index|attained envelope and forward drift of L4762]]. All sources and cuts are ordinary and positive.

## Exact height and implication directions

**Standing.** Author-recorded identities and sufficient implications. Put
L=log_2(3), a0=(7/10)L-1, and let a greedy suffix attaining H_(3/5)(z)
start at u. Write u+4=3^m h, 3 not dividing h. Its counts are
T=3k2+4k3 and O=2k2+3k3. In 2^T z=3^O u+E put delta=E/3^O.
For the empty word delta=0; otherwise 0<delta<4. Since u>=4,

    theta=log_2((u+4)/(u+delta)) lies in [0,1],
    log_2 z=L(O+m)+log_2 h-T-theta,
    H_(3/5)(z)-(7/10)log_2 z
      = alpha2*k2+alpha3*k3-a0*m-(7/10)log_2 h+(7/10)theta,       (1)
    alpha2=23/10-(7/5)L, alpha3=17/5-(21/10)L.

Numerically alpha2 is about 0.08105 and alpha3 about 0.07158. The bounded
theta term must be kept or absorbed into a changed additive constant. Dropping theta gives a sufficient estimate after adjusting the constant; it does not preserve an exact equivalence with the same constant.

Since alpha2/3>alpha3/4>0 and

    a0*m+(7/10)log_2 h >= (7/10-1/L)log_2(u+4),

a uniform bound T(u)<=(5/2)log_2(u+4)+C_T on accepted futures implies HG
with a changed fixed additive constant. The required strict coefficient
comparison is 70L^2-73L-60>0. It follows from 3^53>2^84: that polynomial
is increasing here, and at 84/53 its value is 384/2809.

Conversely the held envelope drift proves

    HG => T(R)<=(0.7/gamma)log_2(R+4)+C',
    gamma=(34-21L)/40>0,

with numerical coefficient about 39.12. This does not prove that LOG(K)
for an arbitrary finite K implies HG. Nor does qualitative finiteness of
every future give a uniform logarithmic bound. The Cantor reformulation
does not repair these directions. HG and LOG(K) for some finite K remain distinct open sufficient inputs.

For a violation with trial constant C=0, (1) implies

    a0*m < (alpha2/3)T+0.7,
    log_2 h < ((alpha2/3)T+0.7)/0.7.

The small-core localization is valid with these constants. Failure of a
sufficient inequality alone is not a counterexample to HG.

## Pure runs and the first moving coefficient

For an accepted pure run d^n from x to y, put

    F_2(x)=x+4, F_3(x)=11x+8,
    2^((d+1)n)F_d(y)=3^(dn)F_d(x).

Every accepted endpoint is a multiple of four. Hence

    2^((d+1)n) divides F_d(x)/4,
    (d+1)n <= log_2(F_d(x)/4) < log_2(x+4)+2.                  (2)

These positive forms rule out an infinite final pure run. For at most s
runs, eta=(3L-4)/4 and A=log_2(R+4)+2, real growth and (2) give

    T_s <= A*((1+eta)^s-1)/eta.                              (3)

This proves LOG(K_s) for each fixed run count uniformly over all ordinary
sources, without an S-unit theorem or nondegeneracy casework. Its
coefficient grows with s and gives no arbitrary-switch bound.

An initial depth-two run from u=3^m h-4 can be followed by depth three
only when the remaining 2-adic valuation of h is exactly two. Otherwise it exits D. In the surviving case write
u=4*3^M h0-4 with h0 odd and prime to three. For n accepted threes,

    11y+8=4*3^(3n)*(11*3^M h0-9)/2^(4n),
    2^(4n) divides 11*3^M h0-9.                              (4)

Divisibility by 2^(4n-2) would only ensure an integral endpoint; (4) uses its required membership in D. After n>=1, v_3(y+4)=2 exactly.

The [[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud--Laurent Theorem 3 specialization]] is valid for M>=1 with
alpha_1=3, alpha_2=9/(11h0), b_1=M, b_2=1, D=f=g=1,
log A_1=log 3, log A_2=log(11h0). Independence follows from the nonzero
11-adic valuation of alpha_2. It gives

    v_2(11h0*3^M-9)
      <= [48 log 3/(log 2)^4] log(11h0)
         *max{log(M/log(11h0)+1/log 3)+log log 2+0.4,10}^2.

For M=0 use the height of 11h0-9 directly. The correct shorthand is
O(log(11h0)*(1+log(M+1))^2), not O(log h0*(log M)^2), which wrongly
vanishes at h0=1. Finite records do not prove O(log M). The published
Theorem 3 is imported at the held statement's standing; its proof is not
reconstructed. [[theory/g2_divergence/L1024_runwise_boundary_future_bound/_index|L1024 retains]] the charged fixed-power version,
including the unresolved accumulated-height factor.

## A two-coordinate coefficient charge

**Standing: proved from an explicit published Subspace-Theorem premise;
ineffective constant, author-recorded specialization.** A bound
v_2(Lambda)<=epsilon*log_2(height)+C, with 0<epsilon<1, uniform over arbitrary moving h is false. For N=3 modulo 10, take M=1 and h0=(2^N+3)/11. Then h0 is odd
and prime to three, and 11h0*3-9=3*2^N. The valuation is N and the
logarithmic height N+O(1). N=3,13,23,53,103 were checked exactly.
The source term for arbitrary h0 belongs to no declared fixed S-unit
group. ESS is a solution count, not the claimed height bound.

A correct additive coefficient charge is available. For every epsilon>0
there is C_epsilon such that, for all M>=0 and odd positive h0 prime to
three,

    q=v_2(11h0*3^M-9)
      <= log_2(11h0)+epsilon*log_2(11h0*3^M)+C_epsilon.       (7)

Put X=11h0*3^M and P=(X,1). At infinity and at three take the forms
(X,Y); at two take (X-9Y,Y). Every pair is independent. With
S={infinity,2,3}, H(P)=X, and the normalized product of all six values is

    (11h0*2^(-q))/X^2.

For q>log_2(11h0)+epsilon*log_2 X this is <H(P)^(-2-epsilon).
The Subspace Theorem puts those projective points on finitely many proper
rational lines. Each line contains at most one point (X,1), giving finitely
many X. Absorb the maximal excess for those finite exceptions into C.
No exceptional line is declared empty; no effective constant or onset is
claimed. X-9>0, so no zero form is hidden. The arbitrary h0 is explicitly
charged and need not belong to a finite-rank multiplicative group.


The exact imported interface is [[../library/corvaja_zannier_2005_height_sunit_points/subspace_theorem|the classical Subspace Theorem over Q]]. The specialization above is proved here; the source theorem itself is not reconstructed.


## Two and three attaining runs

**Standing.** The following bounds have the displayed finite-run scope.

For u=4*3^M h0-4 in D with initial depth three, h0 odd and prime to three,
consider any accepted 3^n 2^p ending at z, n>=1,p>=0. Put
x=log_2(3^M h0), g2=2L-3, g3=3L-4. Positivity and terminal divisibility
give

    log_2 z > 1+x+g3*n+g2*p,
    n < x/4+7/8,
    p <= (x+g3*n)/3.

Indeed 16^n divides 11*3^M h0-9 and y+4<=4*3^M h0*(27/16)^n;
the endpoint after 2^p makes 8^p divide (y+4)/4. Using
19/12<L<8/5 gives alpha2<1/12, alpha3<3/40, g3<4/5, and hence

    alpha3*n+alpha2*p < (5/96)x+49/576,
    (7/10)log_2 z-[M+(3/5)n+(1/5)p]
      > 1771/2880+(149/5760)M+(311/480)log_2 h0 > 0.          (8)

This extends the elementary seed bound through the following depth-two
run and allows every odd h0. It bounds that seed contribution; if it
attains H, it bounds H. Initial twos fix -4 and strictly worsen the positive
time penalty, so a nonempty attaining word can start with three. For the
empty word, M=0 is immediate; if M>=1, z+4>=4*3^M gives z>2*3^M
and hence M<(7/10)log_2 z. Thus (8) and this empty-word bound prove
HG with C=0 when an attaining word has at most two maximal runs.

For an additional accepted depth-three run r, use (7) with epsilon=1/2.
There is one fixed D0 such that

    n <= [log_2 h0+(1/2)x+D0]/4,
    p <= [x+(4/5)n]/3,
    r <= [x+(4/5)n+(1/5)p+7/2]/4.                            (9)

The last inequality is terminal divisibility of 11z_before+8, retaining
the same source. Substitution yields

    alpha3*(n+r)+alpha2*p
      <= (4459/72000)x+(1019/36000)log_2 h0
          +(1019/36000)D0+21/320.

Using L>19/12 now gives

    [M+(3/5)(n+r)+(1/5)p]-(7/10)log_2 z
      <= C3-(8879/864000)M-(43903/72000)log_2 h0,             (10)

where C3=(1019/36000)D0+21/320-7/10 may be enlarged to be
nonnegative. This proves HG with one fixed, ineffective additive constant
when an attaining word has at most three maximal runs. It does not prove
L4764: growing periodic pasts and arbitrary futures can have more runs.

First tests on 5482 actual sources with 0<=M<=128 and odd h0<=255,
3 not dividing h0, covered 6725 cuts of at most two runs and 6736 of at
most three. The exact seed inequality passed with C=0 everywhere tested.
The stronger trial C_epsilon=0 in (7) at epsilon=1/2 also passed there.
Those zero constants are not claimed in (7) or (10).


[[theory/g2_divergence/L4766_fixed_run_bank_height/_index|The full-bank induction]] proves a K-dependent HG bound for every fixed number of three runs without recharging each moving core. It does not make the constants uniform in K.
