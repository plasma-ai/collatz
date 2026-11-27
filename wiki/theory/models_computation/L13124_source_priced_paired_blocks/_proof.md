---
name: theory/models_computation/L13124_source_priced_paired_blocks/_proof
desc: "The full tile identities propagate every output guard and yield exact residue, scale and original-time price cuts."
tags: []
sources: []
created: 2026-10-30T12:47:57Z
updated: 2026-10-30T12:47:57Z
---

# theory/models_computation/L13124_source_priced_paired_blocks/_proof

***

**Verification record.** Complete author proof of the paired-block
identities, all output guards, carry bounds and original-source cuts.
The accompanying finite examples are checked with integer arithmetic.
No external theorem or independent review is used.

## Block identities and native guards

Write a length-j block U=(U_0,...,U_(j-1)) and define

    K(U)=sum_(i=0)^(j-1) U_i 9^(j-1-i)8^i.

For b=8^j and a=9^j, the all-ones numerator is a-b=u.
Concatenation gives K(UV)=aK(U)+bK(V). Consequently

    K(UU)=vK(U),
    K(U complement(U))=u(K(U)+b),

where v=a+b. Over a complete tile the formal input and output obey

    b^2 g'=a^2 g+vK(U),
    b^2 A'=a^2 A+u(K(U)+b).

Substituting vA=ug-b and a^2-b^2=uv gives vA'=ug'-b.
The formal output endpoint has denominator dividing b^2, and the
last identity gives denominator dividing odd v. It is an integer.
If any earlier output state first became nonintegral, it would have
negative 2-adic valuation. Multiplication by 9, addition of a binary
integer, and division by 8 then decrease that valuation by three
at each step. Such a state cannot become integral at the endpoint.
Every intermediate output guard therefore holds. Positive A and
nonnegative digits give positive output states. Induction proves
the assertion through any number of complete tiles, including every
finite prefix of an infinite tiling.

The integer carries c_t=v a_t-u g_t satisfy

    8c_(t+1)=9c_t+v eta_t-u e_t

and equal -b at every tile boundary. If c>u, all possible next
values are at least (9c-u)/8>c. If c<-v, all are at most
(9c+v)/8<c. Either escape would prevent the return to -b at the
next boundary. Thus every intermediate carry lies in [-v,u].
This interval does not replace the input tiling or the residue guard.

## Residue and the unchanged original

Both u and v are odd; gcd(u,v)=1 since a,b are coprime and
gcd(a-b,a+b) divides 2. Also gcd(b,v)=1 and u=v-2b. Therefore

    ug = b (mod v)  iff  2g+1 = 0 (mod v).

The integer K=(2g+1)/v is positive and odd, and

    2g+1=vK,        2A+1=uK.

Now let g=g_s be the actual state of one original G and retain
0<A<G. Since A is integral, A<=G-1, hence

    u<=uK=2A+1<=2G-1.

This is a finite scale cut: u>=9^(j-1), as follows from
9^j-8^j=9^(j-1)+8(9^(j-1)-8^(j-1)). Moreover

    u g_s=vA+b<=v(G-1)+b=vG-9^j.

Positivity of native digits gives g_s>=(9/8)^s G, so

    u(9/8)^s<=v-9^j/G<v,
    (9/8)^s<v/u=((9/8)^j+1)/((9/8)^j-1)<=17.

The exact comparisons 9^24<17*8^24 and 9^25>17*8^25 imply
s<=24. Comparing A with g_s instead of G would lose this bound.

At j=1 the rule is 00->01, 11->10 and A=(g-8)/17.
At j=2, (u,v)=(17,145); at j=3, (u,v)=(217,1241).
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/paired_blocks|The fixed j=2 example demonstrates a finite class outside the specified scale-one rules]].
None of these identities forces the tiling or the initial residue
for a hypothetical least positive eternal original. Such a selector
remains open, as does the full boundedness target.
