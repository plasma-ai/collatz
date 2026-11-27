---
name: theory/models_computation/sparse_transport/L5153_sparse_endpoint_odd_barrier/_proof
title: "Proof of the sparse endpoint barrier"
desc: "The maximal carry eliminates all but three word forms, and ternary divisibility eliminates the remaining smaller sources."
tags: []
sources: []
created: 2026-10-26T12:31:46Z
updated: 2026-10-26T12:31:46Z
---

# Proof of the sparse endpoint barrier

***

This author-recorded proof establishes
[[theory/models_computation/sparse_transport/L5153_sparse_endpoint_odd_barrier/_index|L5153]].

For a shortcut word of length t and odd count q,

\[
F_w(z)=3^q2^{-t}z+c_w,\qquad
0\le c_w\le(3/2)^q-1.
\tag{1}
\]

Indeed placing all even letters before the odd letters maximizes the
carry; the last q odd letters then contribute the displayed geometric
sum. Suppose z<=2^r v-2 and q<=r.

If q<=r-2, (1) bounds F_w(z) by
(3/2)^(r-2)(2^r v-1)-1<M. If q=r-1 and there is at least one
even letter, (1) gives F_w(z)<=3^(r-1)v-1<M. If q=r and there
are at least two even letters, it gives

\[
F_w(z)\le \frac{3^r v}{4}+\frac{3^r}{2^{r+1}}-1<M
\qquad(r\ge3,\ v\ge1).
\tag{2}
\]

Only all-odd words with q=r-1 or r, or a word with q=r and one
even letter, remain. For an all-odd word, F_w(z)=M would imply

\[
3^q(z+1)=2^{q-1}(3^r v+1),
\]

which is impossible modulo 3. Write the last case as 1^a 0 1^b,
where a+b=r and 1 denotes an odd letter. Its equation is

\[
3^r(z+1)=2^r3^r v+2^r-2^a3^b.
\tag{3}
\]

If b>0, reduction modulo 3 is again impossible. If b=0, (3)
forces z=2^r v-1=H, contrary to z<H. This proves the claim.

The literal path

\[
27,41,62,31,47,71,107,161,242,121
\]

has seven odd letters and ends at the r=5,v=1 endpoint. It shows
explicitly why the theorem's odd-count restriction cannot be discarded.
