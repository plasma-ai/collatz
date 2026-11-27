---
name: theory/g1_tower/L11750_proper_subfield_contact_collapse/_proof
desc: "Every proper-subfield inverse transport of the complete one-flip contact kernel is scalar after its full cuts, for k at least seven."
tags: []
sources: []
created: 2026-10-29T09:45:00Z
updated: 2026-10-29T09:45:00Z
---

# theory/g1_tower/L11750_proper_subfield_contact_collapse/_proof

***

Fix k>=7, r=2k, T=4^k-1, c=(T-1)/2, b=2k+21 and h=c+b.
Let alpha be primitive in F_(2^r), let s_i=(-1)^Tr(alpha^i), and let
epsilon differ only at c. Put G=sum epsilon_i X^i. K_(h,Q) consists of
integer Q of degree at most h such that coefficients h,...,T-1 of QG
vanish; its full contact pair is (Q,R) with R the low h coefficients of QG.
Pad Q to length T. The complete pair norm includes all Q,R coefficients.

For a proper divisor s of 2k set l=2^s-1, n=T/l, p=2^(s-1) and
sigma_i=(-1)^Tr_(F_(2^s)/F_2)((alpha^n)^i). On each residue fiber
in+a let D_s have entries sigma_(i-j). Set F=(D_s^t-J)/2 blockwise.
Character autocorrelation gives D_s D_s^t=2^s I-J and D_s J=-J,
so F is integral and F D_s=D_s F=pI. This is the same elementary
inverse identity as in
[[theory/g1_tower/L11746_subfield_contact_transport/_index|the integral transport construction]].
For completeness, each nontrivial additive character sums to -1 on the
nonzero field elements. The inner product of two distinct cyclic character
rows is therefore -1, and a row's squared norm is 2^s-1. Each row sums
to -1. These are precisely the two matrix identities used above, for
every divisor s, including s=1.
Define L={z in Z^T: Fz lies in K_(h,Q)}. Equivalently, both the input
support and the high cyclic-output cut are imposed on Fz. No formula
specific to a relative quadratic extension is needed for this definition.

We prove F L=p K_(h,Q) and L=D_s K_(h,Q).

Put b=2k+21, c=(T-1)/2, h=c+b. Since s is a proper divisor of
2k, s<=k, so n>=2^k+1. For s=1, D_s=F=-I and p=1, immediate.
For s>=2 the subperiod l is 3 modulo 4 and
c=((l-1)/2)n+(n-1)/2. Write t=(n-1)/2. We have t>=b and
(t-b+1)>=2k for every k>=7.

Let x be the padded Q-coefficient vector of an integer contact pair, and
suppose D_s x is even. All entries of each subfield character block D_s
are odd, so this says that each residue-fiber sum of x is even.
Put u_i=(1-epsilon_i)/2 and sum_j x_j=2 tau. In the complete integer
contact equations Ux=tau, reduce modulo 2 and set
beta=sum_(j=0)^h x_j alpha^(-j), gamma=beta alpha^c. Every contact row
is a flipped pivot: writing i=c+j gives

    x_j=Tr(gamma alpha^j)+tau,     b<=j<=c.                 (1)

The only free coordinates are 0<=j<b and c<j<=h.
For every residue a in [b,t], the support in that fiber consists of
(l+1)/2 consecutive positions j=in+a, i=0,...,(l-1)/2, all in (1).
This count is even. With beta_s=alpha^n, fiber parity therefore gives

    Tr(gamma alpha^a H)=0,
    H=sum_(i=0)^((l-1)/2) beta_s^i != 0.

The geometric sum H is nonzero since beta_s has odd order l and
0<(l+1)/2<l. The interval [b,t] contains at least 2k consecutive powers.
Trace-pairing nondegeneracy forces gamma=0. For any residue in [t+b+1,n-1]
there are (l-1)/2 (odd) supported positions, all pivots. Such a residue exists;
its parity gives tau=0. Each of the remaining fibers contains at most one free
coordinate, since the low free coordinates occupy [0,b-1] and the high ones
[t+1,t+b], disjoint residue intervals. Fiber parity now kills every free
coordinate. Thus x is even.

If D_s x is divisible by p, repeat this argument after dividing x by 2.
Division preserves complete integer contact. It proves x is divisible by p.
Hence {x in K_(h,Q): D_s x in p Z^T}=p K_(h,Q). By F D_s=p I this set is
exactly F L, and F is rationally invertible, proving both equalities.
All pair R coefficients scale by the same factor because R is the low product
QG. Consequently the assertion retains complete pair content and metric.
