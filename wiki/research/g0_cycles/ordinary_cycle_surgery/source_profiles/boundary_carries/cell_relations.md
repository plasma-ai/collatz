---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/cell_relations
desc: "A full-modulus order bound and exact limits of the modular-to-complex and small-norm bridges."
tags: []
sources: []
created: 2026-10-28T19:10:21Z
updated: 2026-10-28T19:10:21Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/cell_relations

Target: L526. This is an author derivation of an auxiliary arithmetic
constraint, not an exclusion of an ordinary source or a bound on cycle
counts. The elementary lattice and dyadic-ring arguments are given in full.

## A primitive relation in the full-modulus lattice

Let K,A be positive, D=2^A-3^K>1, and

    Lambda={ (r,s) in Z^2 : 2^r 3^s=1 modulo D },
    L=|<2,3> in (Z/DZ)^*|.

The lattice has index L. Its vector (A,-K) is primitive **in Lambda**,
even when gcd(A,K)>1. Otherwise (A/h,-K/h) would belong to Lambda
for an integer h>=2 dividing both A and K. This would force D to
divide the positive integer 2^(A/h)-3^(K/h), which is strictly smaller
than D. Therefore (A,-K) extends to a lattice basis. Choose the sign
of its partner (r,s) so that

    Kr+As=L,

and add a multiple of (A,-K) to arrange 0<=r<A. This argument does
not assume that the multiplicative group is cyclic.

If s>=0, the positive integer 2^r3^s is congruent to one modulo D
and is not one. Thus it is at least D+1. Since A log2>K log3,

    log(2^r3^s) <= (L/K) log2,
    L >= ceil(log_2((D+1)^K)).                       (R1)

If s<0, put t=-s. Then 0<t<K, and

    r log2-t log3
      = r(A log2-K log3)/A + L log3/A >0.

Consequently 2^r-3^t is a positive multiple of D, so
r>=a=ceil(log_2(D+1)). Assume D^2>2^A. Then
2^(A-r)<D. The complementary relation is

    3^(K-t)=2^(A-r) modulo D.

The two positive powers cannot be equal. Since the latter is below D,
the former must be larger by at least D. Hence
K-t>=b=ceil(log_3(D+1)) and

    L=A(K-t)-K(A-r) >= Ab-K(A-a).                    (R2)

For D^2>2^A, (R1)-(R2) give the rigorous integer bound

    L >= min(ceil(log_2((D+1)^K)), Ab-K(A-a)).        (R3)

No logarithmic approximation is required to evaluate this bound: powers
and integer bit lengths suffice.

If D>2^(A-1), the negative-s case is impossible, because r<A makes
2^r<D. Thus L>K(A-1). For K<A<2K,

    K(A-1) - 2(A-K)(K-1) >= 2K-2 >0,

so every such far cell has L>2W, W=(A-K)(K-1). This is an infinite
cell-family order bound. It is not a cycle-count bound. Near cells retain
their explicit (R3) condition; no unchecked linear-form estimate is used
to claim that it covers all remaining cells.

## What this says about a coprime word

When gcd(K,A)=1 choose integers a,b with Ka-Ab=1 and put
g=2^a3^(-b) modulo D. Then g^K=2 and g^A=3, so g generates
the whole subgroup and has order L. For a literal word e of these totals,
write B_i=sum_(j<i)e_j and z_i=KB_i-Ai. The cyclic increments are
Ke_i-A>=-(A-K), and their sum is zero. An arc of d steps therefore
has increment between -d(A-K) and (K-d)(A-K). Hence

    max z_i-min z_i <= (A-K)(K-1)=W.

The z_i are distinct modulo K, hence distinct integers. The cofactor obeys

    rho = 3^(K-1) sum_i g^z_i modulo D.

If L>2W, the polynomial P(X)=sum_i X^(z_i-min z) cannot vanish at
a primitive complex L-th root of unity: rotate the arc containing its
terms into the open right half-plane. Every real part is then positive.
This excludes a characteristic-zero vanishing-sum certificate of this
order. It does **not** imply that P(g) is nonzero modulo D. The passage
from a modular zero to a complex zero remains an unsupported step.

## A literal short-window counterexample to that passage

Consider the complete word

    e=(1,1,3,1,2,1,3,3), K=8,A=15,
    D=26207=73*359, G=359.

At forcing73 it has the positive integer states

    (47,107,197,83,161,139,245,101).

Modulo359, g=4/3=121 has order179, and the shifted exponents are

    (18,11,4,13,6,7,0,9).

Their span is18, less than179/2. Nevertheless their powers of121 sum
to zero modulo359. The corresponding complex sum is nonzero by the
strict half-plane argument. The exact source gcd is359, so this is a
complete changed-forcing source with a literal word and no omitted factor
of its admission modulus. It is not an ordinary source at the full26207.
Thus literal words, a full source admission modulus, and a large group
order still do not justify the modular-to-complex lift. An ordinary-only
bridge would need an additional consequence of G=D.

## Norm repair returns to the existing selector

One proposed repair replaces the complex root by alpha with alpha^K=2.
It gives the existing L1053 interface, not a new smaller norm problem.
The equivalence can be seen directly in the original dyadic order.

Put S=Z[1/2], B=S[Y]/(Y^K-2^A), and assume gcd(A,K)=1.
Choose a,b with Aa-Kb=1 and set t=Y^a/2^b. Then t^K=2 and
t^A=Y. Conversely Y=t^A gives an inverse map, so

    B is isomorphic to S[t]/(t^K-2).

For the original forcing polynomial P_Y=sum_i 2^B_i Y^(K-1-i),

    P_Y=t^(A(K-1)) sum_i t^(KB_i-Ai).

Multiplication by a power of t changes the determinant norm only by a
power of two. Therefore shifting the short exponent window and reducing
modulo t^K-2 does not improve its odd norm. The ordinary-source question
is still to construct a nonzero element of the ideal generated by this
polynomial and t^A-3 with odd norm below D. L1053 and L1122 already
state that exact missing supplier.

The ring equivalence above is established here at author scope, without
independent review. On E29 the normalized raw odd norm
is14346267411646296900607, above D=1738366812781. On E17 it is
211424439, above D=5077565. The normalization does not create a strict
certificate on either test. It does not refute an ordinary-specific
small representative obtained by a different operation.

The exact native controls keep their norm divisibility: 3x-1 through5
has D=-1 and odd norm1; through17, D=-139 and odd norm54905.
For 5x+1 through13 and17, D=3 and the respective odd norms are225
and9. No strict norm contradiction is asserted for these actual cycles.

## Exact remaining gap and consequence

[GAP C] An ordinary full-D modular zero has not been forced into a
characteristic-zero vanishing sum, nor into a sufficiently small nonzero
ideal element. The order bound alone cannot supply either implication.
The explicit359 witness breaks the first general lift; the dyadic
isomorphism identifies the second proposed repair with the retained
additive-norm gap. No family bound for N(K,A) follows.

The order theorem is a useful exact constraint on the arithmetic channel.
It supplies no ordinary-source intersection for the complementary faces
of [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/exact_boundaries|the fixed-count boundary equations]]. The productive continuation there must use the
actual integer source boundary values and the full cyclic forcing; the
large-order calculation does not replace those inputs.

Open questions and minimal hard instances: the full-D modular-to-small-norm
bridge, the literal359 example, and the ordinary boundary selector.
No implication involving a recognized external open problem other than
cycle exclusion is known. Analogy with other sparse-polynomial or
Diophantine questions is not an implication.
