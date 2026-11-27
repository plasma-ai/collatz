---
name: theory/models_computation/sparse_transport/L5199_renewal_forest_source_diagonal/_proof
title: "Proof of the renewal forest and its source diagonal"
desc: "Two-sided valuation decoding, arbitrary finite source words and uniform summation of all nonleast source lifts."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: "2026-10-27T00:00:00Z"
---

# Proof of the renewal forest and its source diagonal

***

Use the claim's Conventions and the constants and source reconstruction of L5198.

## The partial bijection


After the first renewal put t=3u and z=8^r u. Define

    D = {8^r u : r>=2, u>0, u=5 mod8, 3 does not divide u},
    E = {y>0 : v3(8y-1) is odd and at least 5},
    F(8^r u) = (3^(2r+1)u+1)/8.                      (P1)

The pair (r,u) in D is unique. Its literal odd state is x=27z-5.
The complete short chain from L5198 and its two-letter connector give

    T^(3r+3)(27z-5) = 27F(z)-5.                     (P2)

The connector is valid even if its endpoint leaves D. If F(z) is in D,
the next short chain is valid. Thus (P1) is the actual renewal map, not a
free replacement of its successive parameter conditions.

F is a bijection from D onto E. Indeed, u=5 mod8 makes its numerator
divisible by 8. Moreover

    8F(z)-1 = 3^(2r+1)u,

so the ternary valuation of the left side is exactly 2r+1. Conversely,
given y in E, set

    d=v3(8y-1), r=(d-1)/2,
    u=(8y-1)/3^d, z=8^r u.                           (P3)

Then u is positive, prime to 3, and u=7*3=5 mod8, since d is odd.
This is the unique predecessor and F(z)=y. In particular F is injective;
there is no sum over independently chosen earlier reserves.

The first renewal of an original source is special. Its initial t0 is a
three-unit, so the first z in D is

    z1=(9^r0*t0+1)/8,
    v3(8z1-1)=2r0.                                   (P4)

That valuation is even. Hence z1 is not in E: it has no predecessor under
F. It is an entry marker. Distinct original pairs (r0,t0) give distinct
markers, because (P4) recovers r0 and t0 from z1. The fixed source
reconstruction in L5198 then recovers the unchanged n, R and m.

It follows that the F paths from these markers are disjoint and contain
no cycle before leaving D. If two paths met, repeatedly applying the unique
inverse would either identify their markers or put a marker in E. A cycle
reachable from a marker gives the same contradiction. This excludes cycles
of this phase, not cycles that traverse its guard complement.

## Internal-state decoding

An injective return map alone would not exclude a merger inside a return.
Here the literal internal states can also be decoded. Write h for the
canonical odd representative of a Q state, so h+1 is its canonical rank.
Every state considered below has pair coordinate j=2.

In the initial chain, for 0<=j<r0,

    h_j+5=9^(j+1)*8^(r0-j)*t0,
    v3(h_j+5)=2j+2,
    v2(h_j+5)=3(r0-j).                               (P5)

These valuations recover j, r0 and t0, hence the original. In a later
chain starting from z=8^r u,

    h_j+5=3^(2j+3)*8^(r-j)*u,
    v3(h_j+5)=2j+3,
    v2(h_j+5)=3(r-j).                                (P6)

They recover j and the phase's entry z. The parity of the ternary
valuation distinguishes (P5) from (P6).

The completed-chain odd exit y=(9^(r+1)t-5)/2 has canonical representative

    h=3*9^r*t-2,
    v3(h+5)=1.                                      (P7)

It therefore cannot equal an internal state. At an initial exit,
v3(h+2)=2r+1 is odd and recovers r,t0. At a later exit, t=3u and
v3(h+2)=2r+2 is even and recovers r,u. Thus exits are also uniquely
decoded, and initial and later exits cannot coincide.

Combining (P3)-(P7), distinct original sources have disjoint Q paths during
their initial chain and all consecutive valid renewals. No two times on
one such path coincide. A phase of reserve r occupies r internal Q states
and one exit state; the next Q edge reaches the next entry if its guard
holds. Stop the path at that edge when its guard fails.

Let alpha_n=4/(n+1)^2 be the actual original weight. Let tau_n be the
number of Q states in this stopped phase, possibly infinity, starting at
the original Q-clock 23 (literal clock 86). If U_N is this phase's sourced
occupation through Q-time N, the complete energy identity is

    ||U_N||_2^2 = sum_n alpha_n^2 min(N,tau_n).        (P8)

There are no off-diagonal terms here, including unequal-time terms. The
diagonal is retained exactly, not bounded by a density. Since the original
weights are square summable, dominated convergence gives

    lim_N ||U_N||_2^2/N = sum_(tau_n=infinity) alpha_n^2. (P9)

Thus a single original that stays in the phase forever still forces linear
energy. The bijection and the entry marker do not prove phase extinction.

## Every finite reserve word has a complete source progression

The finite realizability test was extended from two chains to arbitrary
length, keeping the full original ternary guard. Fix

    w=(r0,...,rk), all r_i>=2.

Set A0=1, C0=0, S0=0 and recursively

    A_(i+1)=3*9^r_i*A_i,
    C_(i+1)=3*9^r_i*C_i+3*8^S_i,
    S_(i+1)=S_i+r_(i+1)+1.                           (P10)

Then t_i=(A_i*t0+C_i)/8^S_i. Impose the single binary condition

    A_k*t0+C_k = 7*8^S_k mod 8^(S_k+1).              (P11)

The coefficient A_k is odd, so this gives one residue for t0. Backward
substitution in

    t_(i+1)=3(9^r_i*t_i+1)/8^(r_(i+1)+1)

shows that every preceding t_i is integral and 7 mod8: its required
divisibility follows from the stronger remaining final modulus. Equivalently
one can induct backwards after dividing the known powers of 8. For i>=1,
the exact ternary valuation is one, since 9^r_i*t_i+1 is a three-unit.

Combine (P11) by CRT with the original condition

    t0=(9v0+1)*2^(-(3r0+1)) mod 3^56.                (P12)

Here v0 is the fixed p=q=1,K=4 source residue from L5198. The resulting
positive t0 is a three-unit. Rebuild

    v=(2^(3r0+1)t0-1)/9,
    n=(2^78*((32(1+4v)/9)-5)-B)/3^51,
    R=n+1, m=(3n+11)/4.                             (P13)

B is the same fixed literal carry as in L5198. Equations (P10)-(P13)
prove the complete original congruence, not merely compatibility at the
latest endpoint. The companion has its unchanged clock 78 and the source
reaches the first short-chain boundary at literal clock 86, Q clock 23.

All sources for the word form one complete progression

    n=n_w+Delta_w*l, l>=0,
    Delta_w=3*2^(89+3 sum_i r_i+3k),
    0<n_w<Delta_w.                                  (P14)

For the last inequality, the exact reconstruction has

    n=(2lambda/9)*8^r0*t0+c,
    lambda=2^85/3^53 in (1.99,2), c in (-6,-5).

The least positive CRT parameter is between zero and
3^56*8^(S_k+1); r0>=2 makes the reconstructed n positive, and the
negative constant puts it strictly below Delta_w. The step in (P14)
follows by changing t0 by that CRT modulus. There is no hidden deletion
of a small or inconvenient original.

If every r_i>=9, the entire prescribed word is unpaid relative to the
unchanged original R. To see this without a panel extrapolation, let H be
the canonical rank at a chain's start. The next start has rank

    H_next=A_r*(H+4)-5/8,
    A_r=(3/8)*(9/8)^r,

and the completed-chain exit has rank

    H_exit=B_r*(H+4)-1,
    B_r=(1/3)*(9/8)^r.                              (P15)

For r>=9, A_r>=3^19/8^10>1 and B_r>=3^17/2^27>0.96.
Internal main ranks increase along the short chain; the intervening odd
representatives have the same canonical rank. The first boundary rank
is greater than 20R by the original R<(4/9)8^r0*t0 bound. Consequently
all starts increase and every completed exit stays above 19R. The original
clock-86 prefix already has its whole-class unpaid certificate in L5198.

Therefore a uniform bound on the number of unpaid renewals is false.
Periodic, alternating, increasing and nonperiodic finite reserve lists all
have actual positive original sources. This does not refute an O(log R)
bound, a polynomial source-dependent bound, phase extinction, or convergence:
the original changes with the finite word.

## Summing all nonleast source lifts

The bijection permits a precise all-tail estimate on these source classes.
It does not justify replacing a progression by its density.

Write R_w=n_w+1, D0=3*2^89, and let S_k^(p) be the sum of alpha_n^p over
originals that have k valid renewals after the initial chain, for p=1 or 2.
The words of length k+1 partition that set. Thus

    S_k^(p)=4^p sum_w sum_(l>=0) (R_w+Delta_w*l)^(-2p).

Separate its least positive atom explicitly:

    H_k^(p)=4^p sum_w R_w^(-2p).                     (P16)

For each word the remaining positive tail obeys

    4^p sum_(l>=1)(R_w+Delta_w*l)^(-2p)
      <= 4^p * (2p/(2p-1)) * Delta_w^(-2p).          (P17)

This uses only sum_(l>=1) l^(-2p)<=1+1/(2p-1). It is an actual discrete
atom bound, with no loss of the least source. Let

    q_p=8^(-2p), s_p=q_p^2/(1-q_p), theta_p=q_p*s_p,
    C_p=4^p*(2p/(2p-1))*D0^(-2p).

Summing (P17) over every r0,...,rk>=2 gives the uniform estimate

    0 <= S_k^(p)-H_k^(p) <= C_p*s_p*theta_p^k,       (P18)
    theta_1=1/258048,
    theta_2=1/68702699520.

The same sum weighted by the current phase's Q length r_k+1 is summable
over all k. More explicitly its total is at most

    C_p * q_p^2*(3-2q_p)/((1-q_p)^2*(1-theta_p)).    (P19)

Here sum_(r>=2)(r+1)q^r=q^2(3-2q)/(1-q)^2. Thus both cumulative positive
mass (p=1) and squared mass (p=2) of the nonleast terms have a finite
explicit bound over all words and all phases. No finite-depth truncation is
used in (P18)-(P19).

The outstanding part is H_k^(p), not the geometric remainder. The sets
counted by S_k^(2) are nested. Hence (P9) and (P18) imply

    lim_N ||U_N||_2^2/N = lim_k H_k^(2)
                        = sum_(tau_n=infinity) alpha_n^2. (P20)

This equality isolates the open phase input:

    [OPEN] Prove H_k^(2) -> 0 for the actual least representatives (P14).

It is equivalent to extinction of these exact renewal phases, not asserted
equivalent to the full convergence target or proved strictly weaker. It is a
necessary ingredient for the current phase construction, while the full
boundary transport has further positive complements.

Why the geometric estimate does not settle (P20): a fixed original has
Delta_w increasing without bound along its compatible prefixes. Once
Delta_w>n, that same original must be the least positive member n_w of
every later cylinder. It therefore moves into H_k, with its full unchanged
weight, rather than disappearing into the small remainder. At a branch
extension the exact residues satisfy

    n_(w,s)=n_w+Delta_w*d_(w,s),
    0<=d_(w,s)<8^(s+1).                              (P21)

At most one child keeps d=0. If the least original really renews, that
child is exactly its actual next reserve. An infinite zero-digit path in
(P21) would be one fixed positive integer's infinite renewal trajectory.
The current identities give no bound on the length of such paths.

The implication from a geometric lifted tail to a vanishing least term
is false even for nested integer progressions: the progressions
5+2^k*l, k>=3, retain the atom 5 for every k, while all nonleast fourth-power
tails decay geometrically. A ray carrying that atom has linear energy.
This is a countermodel to that implication, not a counterexample to (P20)
for the literal 3,+1 source classes. The latter remains unproved.

Scope: the two-prime coding and source weights do pay for every
nonleast lift, uniformly over changing words. They do not pay for a fixed
positive atom after its finite source digits have been consumed. Treating
(P18) alone as a global estimate would repeat the exact integrality error
positive source transport must avoid. No bound for H_k is inferred from finite panels.
