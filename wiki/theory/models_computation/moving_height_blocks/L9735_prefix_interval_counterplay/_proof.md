---
name: theory/models_computation/moving_height_blocks/L9735_prefix_interval_counterplay/_proof
desc: |
  An invariant expanding region for the exact-prefix and residual-interval relaxation, with all moving-height estimates.
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:10:00Z
---

# theory/models_computation/moving_height_blocks/L9735_prefix_interval_counterplay/_proof

***

**Verification record.** Complete author-recorded proof of L9735, consuming
L9733's explicit bounds. The finite replay checks an example, not the
unbounded conclusion by extrapolation.

For a prefix of k edges with valuation sum s and carry D, every native
completion has C=3^r D+2^s C_tail, r=t-k, with
3^r-2^r<=C_tail<=M(h-s,r). The relaxation retains this interval and the
exact prefix, but discards complete tail membership.

Take an odd y of height h>=720, put k=floor(h/5), and require

\[
y\equiv-1\pmod {2^{k+1}},\qquad 2^{h+1}-y\ge2^{k+3}.
\]

The first k actual valuations are 1, and this prefix does not meet 1.
Set a=h+1, t=ceil(2a/3), r=t-k, D=3^k-2^k and

\[
\ell=3^t-2^t,\quad H=3^rD+2^k M(h-k,r),\quad
K=\lceil t/3\rceil+3,\quad M_0=2^K,\quad
q=(3^t y+\ell)/2^a.
\]

Choose the least z>=q congruent to -1 modulo M_0. If it is one below a
power of 2, replace it by z+M_0. Put C=2^a z-3^t y. We prove

\[
q\le z<q+2M_0,\qquad \ell\le C\le H,\qquad
y<z\le3^t-2.                                               \tag{1}
\]

The two candidate endpoints cannot both be one below a power of 2, because
they exceed 2^h and M_0<2^h. The carry width is

\[
H-\ell=2^k(2^{h-t+2}-2)(3^{r-1}-2^{r-1})
>2^{h+r/2-3/2}>2^{a+K+1}.
\]

For the first inequality use h>=t, r>=3, 3>2^(3/2) and
3^(r-1)-2^(r-1)>3^(r-1)/2. For the second, elementary ceiling bounds give
r/2-ceil(t/3)>=h/90-5/9>13/2. Thus either selected endpoint lies within
the allowed carry interval.

Write E=2^(h+1)-y. Since E is odd, E-1>=2^(k+3). Also

\[
3^t-q=(3^t/2^a)(E-1)+2^{t-a}.
\]

The binary logarithm of the first term divided by 2M_0 exceeds
(h-79)/30, using 3^12>2^19 and the definitions of k,t,K. This is
greater than 1 when h>=720, so the cap margin exceeds 4M_0. Moving
less than 2M_0 leaves z<=3^t-2. Since 3^t>2^a and the carry is positive,
z>y. This proves (1).

The endpoint is odd, so its affine congruence is exact. Moreover
C has the required first k decoded valuations. Indeed y==-1 modulo
2^(k+1), a>k, and z odd imply C==3^t modulo 2^(k+1), while
3^rD=3^t-3^r2^k. Hence (C-3^rD)/2^k is odd. Together with its positive
interval bounds this makes each of the first k parser steps equal to 1.

If h'=floor(log2 z), the cap and 3^5<2^8 give h'<8t/5, hence
floor(h'/5)<t/3. The congruence z==-1 modulo 2^K supplies the next
prefix. Its dyadic complement is 1 modulo 2^K; excluding complement 1
makes that complement at least 2^K+1, larger than
2^(floor(h'/5)+3). Also h'>=h. Thus the invariant region persists.

Iterating proves an infinite expanding play. The source reserve proof of
L9733 uses only the cap and carry inequalities already imposed, so it also
holds against the single unchanged starting x at every boundary. Cumulative
affine carry is transported exactly, not reset.

For x=2^720+2^145-1 the first seventeen heights are

\[
720,761,804,850,899,950,1004,1061,1121,
1185,1253,1324,1400,1479,1563,1653,1747.
\]

Every one of these sixteen proposed transfers fails the full parser.
The actual first block has 442 edges, valuation sum 723, and endpoint
height 697, so it descends. The construction refutes only the proposed
relaxed implication. A deeper adaptive prefix or full native support is
outside its scope.

A smaller interval-only diagnostic is y=16385,t=10,a=15,C=88407,z=29529.
It satisfies the full carry extrema, cap and endpoint congruence. Its first
three decoded valuations are 2,2,2, after which residual 117 is below
3^7-2^7. The actual B(16385)=547. This isolates the missing tail support
without suggesting that a rational lift is another actual block.
