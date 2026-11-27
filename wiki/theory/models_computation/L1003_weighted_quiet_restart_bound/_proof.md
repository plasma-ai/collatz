---
name: theory/models_computation/L1003_weighted_quiet_restart_bound/_proof
title: "Proof of L1003"
desc: "The exact paired exit law, all-gap Green envelope and composite conductor pinning prove the weighted next-quiet estimate."
tags: []
sources: []
created: 2026-10-24T22:55:26Z
updated: 2026-10-24T22:55:26Z
---

# Proof of L1003

***

The standing of this proof is author-recorded. Fix independent positive
increments with P(b=h)=(h-1)2^(-h), h>=2, and let B_j be their partial
sums. The horizon, centered residues and quiet predicate are those of
[[theory/models_computation/L1003_weighted_quiet_restart_bound/_index|L1003's statement]].
All sums below use the original paired law, denoted P_2.

## Exact first exit


Fix an integer top s>=1. For the original paired walk set

    tau=min{j:B_j>s}, G=B_tau-s.

For j,g>=1, with zero binomials outside their ranges,

    p_s(j,g)=P(tau=j,G=g)
      =2^(-s-g)[(g-1)binom(s,2j-2)+binom(s,2j-1)].   (R1)

Proof. If the previous height is u<=s, its law is
binom(u-1,2j-3)2^(-u), with the point mass at zero when j=1.
The final pair has height s+g-u and probability
(s+g-u-1)2^(-s-g+u). Summing over u gives (R1) by the two hockey-stick
identities. For g=1 the u=s term is zero, so the same formula holds.
The j=1 formula is (s+g-1)2^(-s-g), as required.

Summing the even and odd binomial rows gives the particularly useful
exact overshoot law

    P(G=g)=g2^(-g-1),                                (R2)

independent of s>=1. All pre-exit paths have already been counted;
(R1) is not the mass of a chosen sequence of pair heights.

The central binomial bound gives, uniformly in j,g,

    p_s(j,g) <= C(1+s)^(-1/2) P(G=g).                (R3)

For completeness, the maximal mass in a Binomial(s,1/2) law is at
most C/sqrt(1+s). In the even case its central mass is
product_(k=1)^m(1-1/(2k))<=exp(-H_m/2)<=1/sqrt(m+1);
the odd case follows from the neighboring even row. Applying this to
the two coefficients in (R1) proves (R3).

## Sum all white gaps, not just bounded ones

Take a fixed discount a in (0,1). After the first exit, allow w further
paired steps, with factor a^w. Their height law is

    p_(2w)(u)=binom(u-1,2w-1)2^(-u),

with a point mass at zero when w=0. Define the relaxed joint kernel

    mu_s(j,g)=sum_(t=1)^j sum_(g0=1)^g
                p_s(t,g0) a^(j-t) p_(2(j-t))(g-g0). (R4)

This sums every exit column, exit overshoot, later column count and
later height. From (R2)-(R3),

    sum_j mu_s(j,g)=F_a(g),
    sup_j mu_s(j,g)<=C(1+s)^(-1/2)F_a(g),             (R5)

where the generating function is exactly

    sum_(g>=1)F_a(g)z^g
       = [z/(2-z)^2]/[1-a(z/(2-z))^2]
       = z/[(2-z)^2-a z^2].                          (R6)

Writing rho_+=(1+sqrt(a))/2, rho_-=(1-sqrt(a))/2 gives

    F_a(g)=(rho_+^g-rho_-^g)/(4sqrt(a)).              (R7)

Thus all white-gap sizes have been summed with their probabilities.
No unweighted count of independently chosen restart descriptions is
inserted in place of (R4).

## An all-gap deep-successor bound, at its exact scope

Fix a primitive centered quiet entry modulo 3^N,

    r=2^s R, R odd, 3 does not divide R,
    |R|2^s<=epsilon3^N, 0<epsilon<1/2, s>=1.

After j further pairs the conductor is N'=N-2j, and for
B_j=s+g the centered residue is

    r_(j,g)=center_(3^N')(R2^(-g)).

Use any horizon with N-2j>=1. Let sigma be the FIRST quiet column at
or after tau, so every column tau,...,sigma-1 is white. Let
D_n=ceil(log_2 n)+2 with n>=N and let d_sigma=v2(r_sigma).
Then, uniformly in the primitive frequency and initial core,

    E[a^(sigma-tau) 1_(sigma exists,d_sigma>=D_n)]
       <= C_(a,epsilon)(1+s)^(-eta),
    eta=-log(rho_+)/(2log 2)>0.                      (R8)

The actual phase weight is bounded by such a discount. If a column
is white, x=|r|/3^N lies in (epsilon,1/2], and

    V=4sin^2(pi x)>=16x^2>16epsilon^2.

Hence exp(-V/16)<=1/(1+epsilon^2). One may take
 a=1/(1+epsilon^2); the product factor 1-V/16 is also at most a.
All losses before tau were bounded above by one in (R8).

Proof of (R8). First restrict to j<=3s/10. Then

    |R|/(epsilon3^(N-2j)) <= 3^(2j)2^(-s)<=1,        (R9)

because 3^3<2^5. If the landing is quiet and d>=D_n,

    R-2^g r_(j,g)=h3^(N-2j),
    h odd, h nonzero, |h|<=epsilon(1+2^g),
    R=h3^(N-2j) mod 2^(g+D_n).                      (R10)

For fixed g,h there is at most one landing column j in the horizon.
Indeed two such columns would give

    v2(3^(2(j-j'))-1)=3+v2(j-j')>=g+D_n,

so j-j' would be divisible by 2^(g+D_n-3)>=n, impossible for two
distinct columns in a horizon of length at most N/2. This is the
conductor pinning argument with the full vertical gap retained.
There are at most C_epsilon 2^g possible h. Using (R5) and also its
full row sum bounds the early contribution by

    sum_(g>=1) F_a(g)
         min{1,C_epsilon 2^g/sqrt(1+s)}.             (R11)

Split the sum at g=floor(log_2(1+s)/2). Formula (R7) bounds both
parts by C_(a,epsilon)(1+s)^(-eta). This sums all transition integers
and gaps, rather than fixing one complete description before pinning.

For a late landing j>3s/10, either tau>11s/40 or w=j-tau>s/40.
The first event is exponentially small in s by the negative-binomial
Chernoff bound: B_floor(11s/40) has mean approximately 11s/10.
Summing the later discounted steps multiplies this by at most 1/(1-a).
The second contribution is at most a^floor(s/40)/(1-a). Both are
exponentially small in s and can be absorbed in (R8).
This proves the all-gap bound without a hidden bound on the white wait.

## Two restarts and the prefix free energy

At the first stopped quiet entry the next state is the ACTUAL
(N',r'), not a new independently selected frequency. Future increments
are independent under the original P_2 law at that stopping time.
Use the same threshold D_n at both restarts and write w_i=sigma_i-tau_i
for their white waits. Consequently, if two successive next-quiet entries
are deep and the first successor depth is at least L>=1,

    E[a^(w_1+w_2)1_(both deep,s_1>=L)]
      <= C_(a,epsilon)^2
             (1+s_0)^(-eta)(1+L)^(-eta).             (R12)

This is an upper bound on the sum of all compatible two-restart
weights, including every white gap. The exact composed kernel before
applying the supremum still retains the intermediate core r'.
There is no assertion that independent pinning descriptions may be
multiplied after conditioning on an arbitrary terminal survivor.

More explicitly, for a nonnegative prefix weight W_T measurable at an original-law
stopping time T, condition on its actual state and integrate (R12) against
W_T dP_2. The prefix mass remains inside that expectation. Replacing
it by a normalized surviving-prefix law requires its normalization,
whose logarithm is precisely part of the paid free energy. The
normalization term in a conditional entropy budget is retained.

The logarithm of (R12) supplies only
eta times logarithms of the crossing depths. Even for many crossings,
K comparable lengths n/K give cost of order K log(n/K), which is o(n)
when K=o(n). This arithmetic estimate does not deliver the required
linear total cost. No lower bound on the actual two-restart capacity is
inferred merely from the weakness of this upper bound.


## Scope and controls

The bound charges the next quiet entry only. Its cost is logarithmic in
large crossing depths, not linear in the whole horizon. The global
extension is not part of the claim. Negating the primitive residue
preserves every probability and valuation. For multiplier five, the
renewal identities still hold, but the early-column comparison would
need 5^(3/5)<2, which is false. A cutoff making that size comparison
true lies below the mean exit time s/4, so the late-exit exception would
not have the stated exponential bound. These finite residue laws do
not identify the itinerary of one positive integer.
