---
name: theory/g1_tower/L3582_binary_cost_lookahead_barrier/_proof
desc: "Elementary positive-penalty barrier and projective S-unit argument for free lookahead."
tags: []
sources: []
created: 2026-10-26T16:47:02Z
updated: 2026-10-26T16:47:02Z
---

# theory/g1_tower/L3582_binary_cost_lookahead_barrier/_proof

***

Let T(n)=(3n+1)/2 for odd positive n and T(n)=n/2 for even n.
The priced resonance supremum keeps only a best arithmetic gap. A different construction
keeps a complete binary word and chooses its least digit cost under
multiplication by 3. Let s_2 be the number of binary ones and define, for
kappa>=0,


```text
G_kappa(M)=min_(a>=0) [s_2(3^a M-1)+kappa a],
F_kappa(n)=v2(n+1)+G_kappa((n+1)/2^v2(n+1)).             (P4)
```

For kappa>0 the minimum is attained before kappa a exceeds s_2(M-1),
so a finite exact minimization is available. At kappa=0 the nonempty
set of nonnegative integer costs has a minimum, though its attainment
cannot be found by the same finite cutoff. All F_kappa are bounded below.
On n=2^d M-1 with d>=1,


```text
F_kappa(Tn)-F_kappa(n)=-1+G_kappa(3M)-G_kappa(M).         (P5)
```

A global inequality F(Tn)-F(n)<=gamma-1_{v2(n+1)>=s}, gamma<2/5, would supply the whole-L527 telescope in the research sketch. It requires negative drift on sufficiently deep integers. In fact the
right side is unbounded above, for every kappa>=0.

First there is an elementary proof when kappa>0. Let p be odd,
b=2^p, q=b-1, and


```text
M_(p,r)=1+b+...+b^(r-1),      r>=2.                    (P6)
```

For A=3^(a+1), write A=qQ+R, with 1<=R<q because p is odd and
3 does not divide q. Then


```text
A M_(p,r)-1=Q b^r+R M_(p,r)-(Q+1).
```

If t=ceil(log_b(Q+1)), subtraction changes only the lowest t+1 base-b
blocks: the next block contains R>=1 and absorbs any borrow. The other
r-t-1 blocks retain R. If t>=r the lower bound is trivial. In all cases


```text
s_2(A M_(p,r)-1)>=r-alpha(a+1)/p-2,
                   alpha=log2 3.                     (P7)
```

Hence the objective at 3M is at least
r+(kappa-alpha/p)a-alpha/p-2. Given any B>0, choose p odd sufficiently
large that alpha/p<min(1,kappa/2). This bounds by a constant depending on
B,kappa every exponent that could have objective <=r-1+B. Enlarge p
again so that 3^(a+1)<q for all those exponents. For them the exact
base-b expansion has


```text
s_2(3^(a+1) M_(p,r)-1)
   =(r-1)s_2(3^(a+1))+s_2(3^(a+1)-1)>=2r-1.           (P8)
```

Taking r>B defeats the remaining exponents. Since G_kappa(M)<=r-1,
G_kappa(3M)-G_kappa(M)>B. This proves the unbounded drift without
any source theorem for positive kappa.

Removing the penalty, allowing unlimited free lookahead, does not repair
this construction. The following stronger statement follows from the
published projective S-unit finiteness theorem, [[../library/evertse_1984_sums_of_s_units/theorem_1|Evertse 1984 Theorem 1]]:
for every fixed r>=2, all sufficiently large odd p satisfy, simultaneously
for every kappa>=0,


```text
G_kappa(M_(p,r))=r-1,
G_kappa(3M_(p,r))=2r-1.                               (P9)
```

The threshold is ineffective; there is no numerical threshold claim.
To prove it, fix B=2r-2. Suppose h>=1 and s_2(3^h M_(p,r)-1)<=B.
Writing its binary expansion as sum_(i=1..b)2^n_i with b<=B gives


```text
3^h2^(rp)-3^h-2^p+1
       -sum_i 2^(n_i+p)+sum_i 2^n_i=0.                (P10)
```

All at most 2B+4 coordinates are S-units for S={infinity,2,3}.
Choose a minimal vanishing subsum containing 3^h2^(rp). It must include
a coordinate which is a signed pure power of 2: the only other coordinate
with a power of 3 is -3^h, and those two do not sum to zero. For every
possible length and index subset, Theorem 1 makes the nondegenerate
projective tuples finite. The ratio of the distinguished coordinate to
one of its pure-power-of-2 coordinates therefore belongs to a finite
set; its 3-adic valuation is h. Thus h belongs to a finite set depending
only on B. This uses a projective-invariant readout, not an unpinned
absolute height or a bound on the number of solutions.

For p beyond the maximum binary length of these finitely many 3^h,
formula (P8) applies and contradicts B=2r-2. Therefore every h>=1
has digit cost at least 2r-1 for all sufficiently large odd p. The
h=1 cost is exactly 2r-1, and the h=0 cost is r-1. These two explicit
candidates prove (P9) for every nonnegative penalty. Let r grow and
use (P5), at arbitrarily large actual depths d, to refute the proposed
uniform deep-step drift. Bounded endpoint corrections or a fixed
multiple of log n cannot absorb the unbounded one-step jump.

These are actual positive finite integer trajectories. The initial M
varies with p,r, so (P9) is not an integer H1 orbit or an L527
counterexample. The unpenalized repair's failure is qualitative and uses
a fixed-dimensional source theorem separately for each r, never a
uniform constant in r. Finite searches at kappa=0 are not proof of its
global minimum. For instance p=3,r=2 gives M=9 and
s_2(3^2 M-1)=s_2(80)=2<3, so a claim that every p already satisfies
(P9) would be false.
