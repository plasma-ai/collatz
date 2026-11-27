---
name: theory/models_computation/minimum_heads/L12173_bounded_surplus_head_normal_form/_proof
desc: "Complete author proof with exact native guards and scope."
tags: []
sources: []
created: 2026-10-29T12:23:46Z
updated: 2026-10-29T12:23:46Z
---

# theory/models_computation/minimum_heads/L12173_bounded_surplus_head_normal_form/_proof

***

Use the word conventions and native minus potential in
[[theory/models_computation/minimum_heads/L12172_deep_stretch_word_heads/_proof|the zero-surplus proof]]. A head's completion price is the input clock divided by
the head clock, including the entire input prefix. Profit means price below one.

## Statement and exact compiler

Let R start with 0, l=|R|, o=O(R), E=l-o, and let Q>=1. Suppose
d>=3E+2Q. Write W=1^d R, N=d+l, O=d+o. Retain the case

    max { O(U) : |U|=l, D(U)=D(R) } = o.                 (1)

The complementary case already has a profitable word-determined head.
Consider every positive integer head into the end of W with at most O+Q
odd steps, admitted on a native source residue. The zero-surplus theorem
excludes a profitable head with at most O odds under (1). Every remaining
profitable head has the following form, and every admitted form supplies a
profitable positive head.

Choose 1<=q<=Q; a word U of length l with D(U)=D(R), j=O(U),
delta=o-j>=0; and a native rational path V first reaching -1, starting at
b0 in Z[1/3]. Let h=O(V), e=|V|-h. Either V is empty and b0=-1, or

    h <= floor(log2(9^q-1)) - q - 1 - 2 delta,
    e <= floor(log2(3^q-1)) - q - delta.                 (2)

The second bound applies to the empty V as well. The reduced denominator
of b0 must divide 3^q. Native means the usual shortcut branch selected by
parity in Z[1/3]; it is not arbitrary rational branching. A nonempty V
ends with the even step -2 to -1 and has b0<-1.

Set

    k = d + delta + q - h,
    H = V 1^k U,
    p = 2^(q+e+delta) / 3^q,
    b(n) = p(n+1) + b0.                                (3)

Then k>=0, H has O+q odd steps, and its complete original price is p<1.
The source guard is exactly b(n) integral, or

    n = -1 - (3^q b0) 2^(-q-e-delta) mod 3^q.           (4)

The complete original word W supplies all dyadic admission. On its
intersection with (4), b(n) is positive, smaller than n, and H literally
joins W's endpoint. There is no unpaid anchor or free choice of source.

Equations (1)--(4) give a finite compiler independent of d once its displayed
lower bound holds. They are a classification within an odd budget, not a
claim that every positive minimum is certified.

## Why the reservoir decomposition is still valid with surplus odds

Take a head with odd count O+q, q>=1, length s. Its source map has slope
2^(s-N)/3^q and takes an admitted integer n0 to an integer b(n0).
Thus b(-1)=b(n0)-2^(s-N)(n0+1)/3^q has denominator dividing a power of
2 times 3^q.
The formal endpoint is P=T_R(-1), with denominator exactly 2^l and P>-1.
Once a formal trajectory obtains a factor 2 in its denominator, that
denominator exponent increases by one at every later step. Thus s<l is
the short-head case, whose clock is below (3/2)^l. The incoming clock A
satisfies

    A/(3/2)^l = (3/2)^d / 3^E > (3/2)^Q.

Such a short head cannot be profitable.

For s>=l, b(-1) has no factor 2 in its denominator and the first s-l
steps are native in Z[1/3]. Crucially, they contain at least

    O+q-l = d+q-E >= q

odd steps. Therefore every factor 3 in the starting denominator has
already disappeared before the final l-step tail. The value z at that
tail's start is an ordinary integer. Without this count argument,
assuming z integral would be an invalid extension of the zero-surplus
proof.

Let r<=q be the initial power of 3 in the reduced denominator. The first
r odd steps remove it; that initial segment has clock at most (3/2)^r.
If the first ordinary integer reached is positive, the remaining clock
is at most P divided by that integer, hence at most P<(3/2)^l. If it is
zero, the remaining integer prehistory is all even and its final tail
has clock at most (3/2)^l. Both possibilities are unprofitable by the
displayed incoming-clock bound.

If z=-a with a>=2, the integer prefix after denominator clearing has at
most d+o+q-r-j odd steps, where j is the final tail's odd count. Relative
to the zero-surplus bound, its additional clock factor is at most
(3/2)^r(3/sqrt(8))^(q-r)<=(3/2)^q. The native minus potential therefore
gives the following bound with both the rational initial segment and the
remaining surplus odds paid:

    head_clock/A
      < (3/2)^q 2^((3E-d-1)/2)
      <= (3/4)^Q / sqrt(2) < 1.

The last inequality uses q<=Q and d>=3E+2Q. Thus every profitable head
must reach z=-1. Separate its prehistory into the first arrival V at -1
and subsequent all-odd steps. Its final tail U then has D(U)=D(R),
and comparison of odd counts gives exactly k in (3).

## Why only finitely many prehistories need be tested

For nonempty V, after its r initial denominator-clearing odd steps the
path is on negative ordinary integers. It first reaches -1 through -2
and a final even step. Applying the native minus potential to the path
ending at -2, then paying this even step, gives

    clock(V) <= (1/sqrt(2)) (3/2)^r
                            (3/sqrt(8))^(h-r).

Consequently the complete relative head weight is at most

    (1/sqrt(2)) (3/2)^q 2^(-delta) 2^(-(h-r)/2).

A profitable head must therefore satisfy

    9^q > 2^(2q+1+2delta+h-r)
         >= 2^(q+1+2delta+h),

which is the first bound (2). Exact price comparison in (3) is
2^(q+e+delta)<3^q, giving the second. Empty V is handled directly.
Since 9^q<2^(4q), the bound gives h<=3q-2-2delta.
Together with d>=2Q>=2q this ensures k>=2+3delta>=0.

The compiler enumerates V backwards from -1, first taking the even
predecessor -2 and thereafter either native rational inverse branch.
The denominator is a power of 3, and once nontrivial it grows at every
additional odd inverse step; values with denominator above 3^q can be
discarded permanently. Together with (2), this is an exhaustive finite
list, not a depth cap on an otherwise unbounded search.

## Admission, positivity and the full price

Backward even steps at most double |b0| and backward odd steps do not
increase it when |b0|>=1. Hence |b0|<=2^e. Since n+1>=2^d,

    p(n+1) >= 2^e 2^(d+q+delta)/3^q > 2^e >= |b0|.

Thus an integral donor is positive. Also b0<=-1 and p<1 give
b(n)=pn+(p+b0)<n. The endpoint affine identity follows directly from
D(U)=D(R) and the first-arrival identity for V. An integral endpoint
for an integral source forces every indicated intermediate parity;
otherwise a factor 2 in the denominator would persist to that endpoint.
Finally, comparison of the complete clocks gives exactly p, so a
hypothetical positive divergent minimum is contradicted on its actual
native guard. Positivity of L and the divergent common future are used
here; native cycles are not excluded by multiplying L=0 or L=infinity.


## Verification and scope

This is an author-recorded proof. The
[[research/minimum_source_descent/evidence/_index|finite evidence]] supplies
literal positive witnesses and cross-checks against a complete inverse
algorithm. It does not replace the all-length deductions above.

No all-source coverage conclusion follows. A native source is the same one
positive integer throughout; its odd congruence cannot be chosen after a
family is found. The negative ordinary paths used in the proof are specific
to the 3x+1 and native 3x-1 maps. Native control cycles and their prices are
retained in the [[research/minimum_source_descent/_index|descent sketch]].
