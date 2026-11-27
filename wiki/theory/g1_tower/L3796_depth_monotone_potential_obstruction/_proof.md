---
name: theory/g1_tower/L3796_depth_monotone_potential_obstruction/_proof
desc: No bank-monotone potential with a uniform local constant covers all deep actual pd-anchor edges.
tags: []
sources: []
created: 2026-10-27T21:19:21Z
updated: 2026-10-27T21:19:21Z
---

# theory/g1_tower/L3796_depth_monotone_potential_obstruction/_proof

***

All logarithms are base two; put a=log2(3). Fix h>=2 and choose s>=max(3,h).

Consider a potential Phi(m,d), nondecreasing in m at each fixed d,
and a constant A independent of the source and depth. The proposed
local estimate is

    e=(1-epsilon)K-log2 C+epsilon log2 m-epsilon log2 n
      <=A+Phi(m,d)-Phi(n,d_next),   epsilon=.01.       (MP)

For every s>=3 there is an actual terminating positive orbit with
consecutive pd anchors of depth s and the complete stretch 0 between
them. Its row is

    2^(s+1)n=3^s M+1,   n>M,

and both M,n can be required prime to six. To prove existence, put
q=3^s, b=2^(s+1), and choose a positive exponent G with

    2^G == q*b^(-1)-1 mod q^2.

The residue is a unit modulo q^2. The powers of two run through all
units modulo 3^r: the order is 2*3^(r-1), as follows inductively from
v3(4^(3^j)-1)=j+1. Thus such G exists, and may be increased by the
order. Define

    M=[b(2^G+1)-q]/q^2,   n=(2^G+1)/q.

For large G these are positive odd integers and b*n=q*M+1.
Also n is prime to three, since n==b^(-1) mod q. Increasing G by
the order changes M modulo three by a nonzero increment: the order
has v3(2^order-1)=2s. One can therefore choose arbitrarily large G
with M prime to three as well. Finally n>M because q>b.

Starting at x_0=2^s M-1, perform s odd steps, one even step, then s
odd steps. The final exit is q*n-1=2^G, followed by halving to one.
The first anchor score is 3s, the next is s-2, and the intervening
exit score is -2s. Scores inside either odd run decrease by five per
step. All later even-step scores and the final 1-cycle maximum are
below s-2. Hence these are genuine consecutive pd anchors after the
first exit, with no appeal to a chosen finite continuation.

For this edge log2(n/M)<(a-1)s, since n*2^s<3^s M. Consequently

    e>(1-.01*a)s+.99 > .98*s+.99.

But the right side of MP is at most A, because d_next=d=s and n>M.
Letting s grow disproves MP for every such Phi and finite uniform A.
In particular Phi(m,d)=alpha*log2 m+F(d), for ANY function F and
alpha>=0, cannot work. Taking alpha<0 cannot give a globally
nonnegative potential at a fixed d. Adding depth to the logarithmic
bank potential therefore leaves the local obstruction intact.

The exact checker constructs s=3,4,5,6, with terminal G respectively
279,8073,8829,456111 and original bank bit lengths
274,8066,8820,456099. It checks the actual two odd runs, the joining
even step, both prime-to-six banks, the terminal power of two and the
score comparisons. It does not spend time walking the halving tail.
The potentially enormous original source is explicit and paid.

This refutes only a uniform local estimate over actual deep pd edges
with a bank-monotone potential. It does not refute an oscillatory
arithmetic potential, a history-dependent construction, a bound only
on hypothetical infinite H1 tails, or a bound with an arbitrary
source-dependent slope. L3789 and L3797 remain open.
