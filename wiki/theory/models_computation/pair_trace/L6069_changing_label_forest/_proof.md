---
name: theory/models_computation/pair_trace/L6069_changing_label_forest/_proof
desc: "Proof of the changing-label forest, its exact selector and its actual-integer counting obligations."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L6069_changing_label_forest/_proof

***

## Graph and labels

Use the spine and inverse maps in the statement. Labels are dyadic
rationals, viewed in Z_3. The odd inverse is enabled precisely when its
numerator is divisible by 3, so it again has dyadic denominator.
After M inverse steps from g_t, with P odd steps and forward carry C,

```text
u=(2^M*((3/2)^t-1)-C)/3^P,   v=2^M*(3/2)^t/3^P.
```

For M<=t, C<=3^M-2^M gives u>=0. At M=t the full ternary conductor
makes u an ordinary integer. Thereafter the enabled integer odd inverse
has u>=2 and both branches preserve nonnegativity. Always v>0.
For M<t, the exact dyadic denominator of u is 2^(t-M): before division
by the odd 3^P its numerator over this denominator is odd. Thus the
first integer label occurs exactly at M=t.

There are no unintended identifications. Put two representations at a
common later spine endpoint. Equality of v implies equality of M,P by
unique factorization of powers of 2 and 3. Equality of u then gives the
same C. At fixed P, the carry
C=sum_j 3^(P-j)*2^i_j, with strictly increasing odd positions i_j,
determines i_1 by its 2-adic valuation; subtract its term and repeat.
Thus the word is unique. This also proves that the forward map is
well-defined. Each vertex has its unique even predecessor and its iff
unique odd predecessor. Reduction of lambda=u gives coherent labels at
all ternary levels and both transport laws. These are BX0-BX3 alone;
no counting hypothesis is being included implicitly.

The real coordinate y=u+rho*v obeys y'=y/2 on even edges and
y'=(3y+1)/2 on odd edges. Writing ceil(y)=y+epsilon, 0<=epsilon<1,
gives an error below 2 from the homogeneous branch law for the rounded
size. Every vertex eventually reaches the spine, whose sizes diverge.
For rho=1, g_1 has size 2 and odd type, so equality of its type with
the parity of its size already fails. That equality is not an Ax2 law.

## Complete selector

At a first integer boundary v=3^k, where k=t-P is the even count.
For any path before this boundary or at it, put b=v-1-u. An odd
forward symbol sends b to 3b/2; an even symbol sends b to (b-1)/2.
If k even symbols remain and o_j odd symbols precede the j-th of them,
landing on the spine forces

```text
b=sum_(j=1..k) 2^(j-1)*(2/3)^o_j.
```

This lies in Z[1/3], while v-1-u is dyadic, hence b is an integer.
For k>0, 1<=b<=2^k-1. Apply the same argument to each remaining
suffix: all intermediate defects are integral. Integrality forces the
R-rule in the statement, with exactly k odd R-steps before reaching 0.
Final loops at 0 correspond to odd padding on the spine and can be
discarded. Conversely a terminating R-word, read as these forward
symbols from (3^k-1-b,3^k), lands on the spine with dyadic labels.
All incoming conductors therefore hold.

Reversing an odd R-step gives c->2c+1. The subsequent reverse even
steps multiply by 2/3 and can occur exactly h=0,...,v_3(2c+1) times.
This proves the finite recursion for B_k. Its union is disjoint because
the first odd step of a terminating R-orbit is unique. The sets B_k
are disjoint across k as well. Thus A_k is exactly the stated selector,
and 3^k-2^k<=a<3^k. These intervals, hence the A_k, are disjoint for
k>=1. A_0={0}. The complete first sets are
A_1={1}, A_2={5,6}, A_3={19,21}, A_4={65,69,70}.

The substitution d=b+1 gives R(b)+1=T_-(d), where T_- is the positive
shortcut 3x-1 map. Hence A_k consists of 3^k-d for sources d reaching
its fixed point 1 with exactly k even steps. This is an exact control
interpretation, not a transfer of a minus-map word to an actual plus
source. At a positive boundary a, a and b have the same parity and the
first formal symbol is their opposite parity.

## Fractional vertices

An inverse path of length M<t has q=t-M>=1 and k=M-P>=0, giving
v=3^k*(3/2)^q. The defect argument gives b in B_k and u=v-1-b.
Conversely the terminating R-word of length ell for any b in B_k,
started at this pair, reaches g_(q+ell). The prime exponents of v
determine q,k, then u determines b. This proves the asserted unique
parametrization.

Since b<=2^k-1 and v>=3^k, y=(1+rho)*v-1-b>=rho*v. Put
K=floor(log_3(B/rho)). The number with size at most B is bounded by

```text
sum_(k<=K) 2^k max(0,log_(3/2)(B/(rho*3^k)))
  =O_rho(2^K)=O_rho(B^(log(2)/log(3))).
```

For the middle bound write k=K-j and use the convergent sum
sum_(j>=0)(j+1)/2^j. Small B and rounding are absorbed in the constant.

## Integer vertices and local finiteness

Behind a boundary (a,3^k), a>0, the inverse paths are exactly the
actual positive integer heads m->a. A head of clock A_t(m) gives
(u,v)=(m,3^k/A_t(m)). Distinct visits are unfolded as distinct vertices.
Boundary subtrees are disjoint since each forward path has a unique
first departure from integer labels. The zero boundary (0,1) has only
its even ancestry (0,2^j). Nonnegative summation gives

```text
sum_(integer-label vertices) v^(-s)
 =1/(1-2^(-s))+sum_(k>=1)3^(-ks)sum_(a in A_k)G_s(a).
```

This holds also when either side is infinite. Finiteness is sufficient
for local finiteness: size at most B implies v<=B/rho, and each such
vertex contributes at least (rho/B)^s. It is not claimed necessary.

If local finiteness fails, the fractional part and zero ray cannot
account for it. Since size>=m, some fixed positive integer m accounts
for infinitely many bounded-size integer vertices. An eventually
periodic positive orbit cannot do this. Its cycle clock Q is less
than 1, since the cycle's affine identity has a positive additive
carry. The finitely many preperiodic visits and finite cycle labels
leave only finitely many k, and repeated cycle clocks tend to zero,
making v tend to infinity. Therefore m diverges and hits A infinitely
often. Nonperiodic positive integer orbits tend to infinity because
they have no repeated states.

Conversely, on a divergent positive three-map orbit, L6000-L6001
give L_t(m)<=L(m)<infinity. At a selector hit a=x_t in A_k,

```text
v=(3^k/a)*L_t(m)<=3L(m).
```

Infinitely many hits give infinitely many distinct vertices below
ceil(m+3rho L(m)), contradicting local finiteness. This proves the
equivalence. In particular no divergence implies local finiteness,
but local finiteness has not been proved unconditionally.

## Fixed-basin density

A fixed g_t has finitely many first integer boundaries. Suppose the
actual ancestor set of every positive boundary a has upper natural
density zero. If a is nonperiodic, each source visits it at most once
and A_t(m)<=a/m; size at most B restricts m to an interval O_a(B),
so its forest ancestry contributes o(B).

If a is periodic with cycle clock Q<1, repeated visit clocks are
A_0(m)Q^j. The same inequality bounds its forest count by

```text
sum_(j>=0) #{m in anc(a): m<=C_a B Q^j},
```

for a fixed C_a. Dividing by B, each term tends to zero and is bounded
by C_a Q^j, a summable sequence. The sum is o(B). The finite union of
boundary subtrees, finite fractional ancestry and O(log B) zero-label
ancestry of g_t is therefore o(B). Every forest vertex eventually
reaches a g_t, so its ancestor basin is contained in such a basin.
Contraposition proves the last assertion of the claim. It gives only
positive upper density for some actual integer's ancestors, not
positive lower density for all integers or a sufficient class-A model.
