---
name: theory/g1_tower/L3837_signed_terminal_gluing/_proof
desc: Proof and scope of L3837.
tags: []
sources: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T15:30:00Z
---

# theory/g1_tower/L3837_signed_terminal_gluing/_proof

***

All logarithms are base two. For a nonzero integer zero relation x,
let g be its full gcd, H=max_i |x_i/g|, W=product_i out_q(x_i/g), and
Phi=log(H/W), where out_q removes factors two and q. We write R=H/W.
Nondegenerate means that no nonempty proper subsum vanishes.

Let k be the number of earlier coordinates. The full gcd is one.
The subtotal has gcd h, so

    R_full=M1/[product_i out_q(x_i) out_q(C) out_q(z)],
    R_subtotal=M0 out_q(h)^(k+1)/[h product_i out_q(x_i) out_q(S)].

Division proves the exact identity. Since |S|<=|z|+|C|<=2M1,
M0/h<=2M1. A proper zero subsum of the subtotal either is a subsum
of the x_i, or contains -S and has a nonempty complementary subsum
of the x_i equal to zero. Either contradicts full nondegeneracy.

Under the additional hypotheses, v2(S)=b. The integer h is odd:
otherwise all x_i and C would be even, contrary to full gcd one.
Write mu=vq(h), s=vq(S). Then s>=mu, and substitution into the
exact ratio gives

    (M1/M0) q^(mu+c-s) |S|/[|C| E d^k].              (1)

Now M1<=M0+|C|, |S|<=M0, and |S|<=|z|+|C|. As mu<=s,
(1) is at most q^c(2+|z|/|C|)/(E d^k).
Use |z|=2^N E and |C|=2^b q^c D to obtain the claimed bound.

In particular N-b=o(N) and c=o(N) make the added Phi at most o(N),
regardless of signs and the number of earlier groups. A raised phase
can evade these hypotheses, but its q^c price remains explicit.
The endpoint condition cannot be deleted: for (x_1,x_2,C)=(27,7,2),
z=36 and R_full/R_subtotal=18; the coarse factor
2^(N-b)+2 would be only four. This failure is not covered by the claim.
