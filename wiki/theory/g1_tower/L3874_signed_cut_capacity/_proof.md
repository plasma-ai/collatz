---
name: theory/g1_tower/L3874_signed_cut_capacity/_proof
desc: The signed-cut lemma, repaired ranked finiteness, and exact length-one and net-correction failures.
tags: []
sources: []
created: 2026-10-28T18:35:00Z
updated: 2026-10-28T18:35:00Z
---

# theory/g1_tower/L3874_signed_cut_capacity/_proof

***

## Signed-cut lemma

Put N=2^ell X+x, 0<=x<2^ell, and x+R=2^ell c+y, 0<=y<2^ell.
The assumption |R|<2^ell implies c in {-1,0,1}. If the digits of N+R on
[ell,K) are all one, then X+c=-1 modulo 2^(K-ell). For c=0 or 1, the upper
K-ell-1 digits of this residue of X are one; for c=-1 they are zero.
This proves the constant-run statement on [ell+1,K).

Also N+R>=2^K-2^ell, so

    N>2^K-2^(ell+1)>=2^(K-1).

The second inequality uses K-ell>=2. In particular N has at least K binary
digits. This real height assertion is where a finite ordinary source matters.

## Definition and finiteness of the resource

For a fixed positive odd M and nonnegative integer phase a, set N_a=3^a M-1.
Choose any integer R with N_a+R>=0 and a raw all-one interval [l,K) of N_a+R.
Put b=bit_length(|R|), with bit_length(0)=0, and retain

    I=[max(l,b),K),    L=length(I).

Empty intervals contribute zero. Choose finitely many such retained intervals,
pairwise disjoint as subsets of binary positions, with phases a<=A. Assign
distinct positive integer ranks r, with weights w_r nonnegative, nonincreasing
and tending to zero. The value at threshold s>=1 is

    V=sum_I w_rank(I) (L-s)_+.

Every positively rewarded interval has L>=2. Applying the lemma with
ell=max(l,b) puts its endpoint within the finite word N_a and leaves a
constant run of length L-1 in that word. The same holds if its actual
correction has smaller height than the chosen cut.

Here is the inherited arithmetic input, exactly the two-coordinate
specialization B10 in L3580. For nonzero integral x,y with x+y!=0 and
max(|x|_2,|y|_2)=1,

    v2(x+y)<=log2 out_3(x)+log2 out_3(y)
                       +epsilon log2 max(|x|,|y|)+C_epsilon.

For a constant run [b,K) inside N_a, write its low residue as r=N_a mod 2^b.
If the run is zero, choose c=1+r, an odd integer <=2^b. Then
3^a M-c is a positive multiple of 2^K: it cannot be zero because K is within
the finite word and a zero run has some nonzero digit above it. Its two
coordinates 3^a M and -c meet the input's hypotheses, and c<3^a M.
If the run is one, choose c=2^b-1-r, an odd positive integer <2^b, obtaining
3^a M+c divisible by 2^K. In both cases B10 yields

    K-b <= (1+epsilon)log2 M+epsilon*log2(3)*a+C_epsilon.

Runs starting at zero can be covered directly: N_a is even, so a nonempty
one-run cannot start there, and the zero-run offset is c=1. For a retained
interval the bound on its upper constant run therefore bounds L by the
displayed right side plus one.

Let alpha=log2(3). Disjointness and the finite endpoint bound give

    sum_I L <= alpha A+log2 M+1.

For any positive integer R_0, the first R_0 ranks contribute at most

    (sum_(r<=R_0)w_r)*[(1+epsilon)log2 M+epsilon alpha A+C_epsilon+1].

All remaining ranks together contribute at most
w_(R_0+1)(alpha A+log2 M+1). Given eta>0, first choose R_0 so the tail's
A coefficient is below eta/2, then choose epsilon so the head's coefficient
is below eta/2. Thus V<=eta A+C_eta log2 M+D_eta. This requires w_r tending
to zero, not summability. Taking eta<p proves finiteness of sup(V-pA).

If a positively rewarded retained interval ends at K, the elementary height
bound gives a>=(K-1-log2 M)/alpha. Consequently, for a fixed source M,
admissible collections with endpoints tending to infinity have their
V-pA bounded above by a quantity tending to minus infinity. This is an
ineffective late-endpoint exclusion, not a useful uniform reset estimate.

## Why the length threshold cannot be dropped

Take M=3,a=0, so N_a=2. For every ell>=2 put R_ell=2^ell-2. Then
bit_length(R_ell)=ell and N_a+R_ell=2^ell. The interval [ell,ell+1) survives
the cut even though it lies above the original finite word. These intervals
are disjoint and all phases are zero. At s=0 and w_r=1/r, their values are
the partial harmonic sums, which are unbounded. No finite phase penalty can
repair this particular convention. Subtracting an additional correction price
is a different resource and needs its own inequality.

One also cannot charge only the net correction of separate views. For any
L>=1, let N=2^(2L) and R=2^L-1. The view N+R has ones on [0,L); the view
N-R has ones on [L,2L). Those disjoint intervals are absent from N, although
R+(-R)=0. Their supports arose from incompatible corrected words. A valid
combined operation must retain the individual corrections or prove a joint
representation that supports both intervals at the claimed price.

## Verification scope

The elementary lemma is checked on all matching corrected values with
2<=K<=8, 0<=ell<=K-2, 0<=N<2^(K+1), and |R|<2^ell: 25,106 cases.
The two infinite counterexamples have the explicit proofs above; finite
instances are recomputed by the shared evidence. The head-tail proof uses
B10 exactly as stated and does not derive a new outside arithmetic premise.
