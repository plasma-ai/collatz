---
name: theory/models_computation/sparse_transport/L5158_later_endpoint_shadow/_proof
title: "Proof of the later-endpoint shadow bound"
desc: "Complete inverse padding classes and complementary positive 3x-1 paths, with the precise odd-count cutoff."
tags: []
sources: []
created: 2026-10-26T16:40:00Z
updated: 2026-10-26T16:40:00Z
---

# Proof of the later-endpoint shadow bound

***

The core hypothesis makes R odd, and O^r EO takes H to Z.
Since Z=2 mod 3, solving OE^b(p)=Z gives
p=(2^(b+1)Z-1)/3, integral exactly for b even. It is then positive
and odd and its prescribed word is literal. This proves completeness of
the last-odd-step split. For b=0 the source is R; for b=2 it is
2*3^r v-1, a fiber member of the neighboring burst state (r+1,v).

For b>=4 even, write p_b=2^(b-1)3^r v-c_b. The positive 3x-1
shortcut map S sends c_b to 2^(b-2), then to 1 by b-2 halvings.
Here c_b>1. If b=4 mod 6 then c_b and p_b are divisible by three;
every inverse predecessor of p_b is a doubling and exceeds H.

For an arbitrary legal head T^a y=p_b with q<=r odd letters, start
its complementary homogeneous path at

\[
h_0=2^{a+b-1}3^{r-q}v,\qquad z=h_0-y.
\tag{1}
\]

At time t the homogeneous value is 2^(a+b-1-t)3^(r-q+q_t)v,
where q_t is the number of preceding odd letters. It is an even integer
through the endpoint. Thus its difference from the actual T path has
the same parity and follows S with the same letters; at the endpoint
the difference is c_b. Reversing the legal S steps from this positive
endpoint shows all the differences are positive integers.

Such a shadow cannot visit 1 before its endpoint, since S(1)=1 and
c_b>1. Every odd shadow value is at least three, so an odd step grows
it by a factor at least 4/3; each even step divides it by two. Therefore

\[
(4/3)^q\le2^d c_b,\qquad d=a-q.
\tag{2}
\]

An inverse odd S step is (2n+1)/3<=n for positive n. Reversing the
path also gives z<=2^d c_b, and hence

\[
y\ge2^d\bigl(2^{q+b-1}3^{r-q}v-c_b\bigr)>2^r v-1=H.
\tag{3}
\]

For the last strict inequality, q<=r implies
2^q3^(r-q)>=2^r, and c_b=(2^(b-1)+1)/3. Since 2^r v>=4
and b>=4, the bracket already exceeds 2^r v-1.

If a smaller-source head has q>r, cut it after its (q-r)-th odd
letter. The remaining suffix has exactly r odd letters, so (2) gives
the stated necessary suffix inequality. Since c_b<2^(b-2), its even
count plus b-2 must exceed r log_2(4/3). This is a growing cost
condition, not an impossibility for arbitrary head lengths.

The cutoff is essential. At r=3,v=1,b=6, p_b=853 and the literal
head 11101000 starts at 2695, has length eight and four odd letters,
and ends at 853. Formula (1) would give
z=2^13/3-2695=107/3. This rational complement must be retained if
the representation is extended; treating it as an integer after q=r
would be false. The theorem claims only the proved integer range.
