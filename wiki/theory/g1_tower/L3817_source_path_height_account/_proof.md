---
name: theory/g1_tower/L3817_source_path_height_account/_proof
desc: "Every positive packet tree pays its active point heights by its active outside cost and the original endpoint ratio."
tags: []
sources: []
created: 2026-10-28T21:51:00Z
updated: 2026-10-28T21:51:00Z
---

# theory/g1_tower/L3817_source_path_height_account/_proof

***

## Row and source path

All logarithms are base two. Write a=log2(3), N=N_j, S=S_j,
X=2^N m_j and t_0=3^S M. The remaining leaves are the complete tolls

    t_(i+1)=2^N_i 3^(S-S_(i+1)) C_i,   0<=i<j.

Their sum with t_0 is X. Their ternary valuations strictly decrease with
their indices, including t_0; their binary valuations strictly increase,
apart from the common zero valuation of t_0 and t_1. Thus a carry-only
subtotal has the binary valuation of its first leaf and the ternary
valuation of its last leaf. Any two disjoint carry-only subtotals have
unequal binary valuations, so their merge has kappa=0.

A proper source-containing subtotal A omits a first toll i. Its complement
has valuation N_i, whereas v2(X)=N>N_i; hence v2(A)=N_i. On the path from
t_0 to X, merging a packet whose valuation differs from that of A leaves
the valuation of A unchanged: a smaller valuation is impossible, since the
first omitted toll already has the least available valuation. An active
merge instead has equal child valuations and raises the source valuation
by exactly kappa. The path starts at valuation zero and ends at N, so
sum_active kappa=N. There are at most j active nodes.

## Exact primitive height account

At a source-path merge let B be the new packet, g=gcd(A,B),
d=max(v3(A)-v3(B),0), and R=(A+B)/A. Distinct disjoint subsets have
different least ternary valuations. Therefore v3(A+B)=min(v3(A),v3(B)):
the phase decrease at this merge is d. At an active merge A/g and B/g
are both odd, so

    A/g=3^d out(A/g),
    H=3^d out(A/g) R,
    log H=log Q+a*d+log R-log out(B/g).                 (1)

Along the entire source path the phase decreases sum to S and the growth
factors telescope to X/t_0. Every d, log R and log out(B/g) is nonnegative.
Summing (1) only over active nodes gives the exact identity and bound

    H_star=V+a D_active+E_active-W_active,
    H_star<=V+a S+log(X/t_0)=V+N+log(m_j/M).            (2)

The discarded slack is a D_inactive+E_inactive+W_active. Dividing all leaves
by their common divisor changes neither the primitive merge points nor
m_j/M: that divisor is prime to six and divides both M and m_j. Thus (2)
also holds for the primitive full row, with no new original source.

Even upward phase comparisons at active nodes need no extra hypothesis.
If d'=v3(B)-v3(A)>0, then B/g=3^d' out(B/g), A/g=out(A/g), whence

    3^d'<=Q*(B/A)<=Q*R.

Consequently a sum_active max(v3(B)-v3(A),0)<=V+log(X/t_0).
This is a consequence of the paid outside cost, not a separate selection
condition.

## Fixed-dimensional lower estimate

The external premise is Evertse (1984), Theorem 2, page 228, display (14),
in the form recorded on [[../library/evertse_1984_sums_of_s_units/_index|the source card]].
Use K=Q, n=1 (two coordinates), S_places={infinity,2,3}, T={2},
and the primitive positive point (A/g,B/g). The coordinates and every
nonempty subsum are nonzero. At an active node its 2-adic maximum is one,
and its sum has 2-adic norm 2^(-kappa). The product of the coordinate
norms over S_places is exactly Q. The theorem therefore gives

    Q*2^(-kappa)>=c_epsilon*max(A/g,B/g)^(-epsilon)
                       >=c_epsilon*H^(-epsilon).

Set C_2(epsilon)=max(0,-log c_epsilon). This same constant works at every
active node, independent of its word length, gcd and location. Addition
gives N<=V+epsilon H_star+r C_2(epsilon), r<=j. The forms X_0, X_1 and
X_0+X_1 are fixed, have coefficient height zero, and any two are independent.
No moving-target theorem or growing-dimensional constant is used. This is
a re-derivation of the application, not a reconstruction of Evertse's proof.

On the stated envelope (2) gives H_star<=V+a N+c. Hence uniformly in the
tree,

    N<=(1+epsilon)V+epsilon(a N+c)+j C_2(epsilon).     (3)

Since K_i tends to infinity, j/N tends to zero. First fix epsilon and take
the prefix limit in (3), then let epsilon tend to zero. The claimed limit
inferior follows, including when the minimizing tree changes at each prefix.
Neither the rate nor an effective value of C_2 is asserted.

## Controls, integrality and remaining input

The same ordinary positive integer supplies all leaves and the fixed
envelope constant. Positivity makes H a valid upper bound on the point
norm and makes every R>1. For the native negative cycle the row is
64=81-9-8. Its successive primitive points are (9,-1),(9,-1), whose genuine
norm product is 81, exceeding the false positive bound 64 with Q-product
one. The positive multiplier-five row 1024=625+175+224 satisfies the
analogous positive account; the ultimate closing sign instead distinguishes
three from five, since 3^60<2^99<5^60.

Seed seven gives 28=27+1, H=28, Q=1, kappa=2. Repetitions of the positive
one-cycle have H=4, Q=1, kappa=2 at each merge: their active-node count is
linear in N, so the constants cannot be dropped. These controls remain
admitted. The theorem provides no cofinal upper bound V<=(1-delta)N.

**Verification record.** The proof is author-recorded, tier 0. The exact
finite identities and controls are checked by the linked research evidence;
neither independent review nor a solution of L527 is claimed.
