---
name: theory/g1_tower/L3517_fixed_support_image_guard/_proof
title: "Proof: Fixed-support image guard with paid literal cost"
desc: A small evaluated correction controls signs independently of the literal lift and permits a fixed support threshold.
tags: []
sources: []
created: 2026-10-27T16:40:00Z
updated: 2026-10-27T16:40:00Z
---

# Proof: Fixed-support image guard with paid literal cost

***

Put R=2^J E. Its coefficients are divisible by 2^J, its value at eta=f(q) has order at least L+1 because both V and V0 do, and R(1)=0 modulo h. L3515 supplies its correction source with every A_k supported in x^J Z[x]. Adding z-[f]_<=L prescribes the indicated low coefficients.

For Z in [1,b],

```text
V(-Z)=-p^L(Z+F_L)+R(-Z),
|R(-Z)|<=2^J W_b(E)<p^L(1+F_L).
```

Thus V(-Z)<0. This sign estimate concerns the evaluated image, not the coefficient norm of its literal lift.

Fix a finite Bezout relation for the stabilized h and apply L3516. Its constant C is fixed. The image inequality bounds every |R_k|/p^L by 1+F_L. Critical growth gives F_L=2^o(L), and for fixed k the truncated positive convolution sum H_k(L) is at most F_L^k=2^o(L). With J fixed, L3516's complete correction bound is therefore 2^o(L), even though it need not tend to zero. The base plus correction has full norm at most p^L(b+F_L+2^o(L))=p^L 2^o(L). The margin in nu/L makes 2^nu/W tend to infinity; the odd content is at least one.

If eta is a negative ordinary integer of magnitude at most b, the image is nonzero there and L3498's integer ceiling contradicts the large gain. No assertion that H1 supplies the image inequality enters this proof.

## Verification record

Author-recorded proof; the finite evidence is an internal check and confers no independent tier. No external value theorem is imported.
