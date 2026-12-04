---
name: theory/models_computation/L9610_source_block_copy_floor/_proof
title: "Proof of L9610"
desc: "source block copies cannot lower either extremum."
tags: []
sources: []
created: 2026-10-29T04:57:34Z
updated: 2026-10-29T04:57:34Z
---

# Proof of L9610

***

Write b_r=|B_r|=p-g_r, where g_r is the omitted final zero run. If x_r is the odd entry and y_r the endpoint, then y_r=2^g_r*x_r and x_r<=M/2^g_r<2^b_r.

For the shortcut map the first b native parities determine the starting residue modulo 2^b. This follows inductively: when two starts share the first j branches, their difference after those steps is 3^o times their initial difference divided by 2^j, with odd numerator multiplier. Agreement of the next parity forces one further factor of two in the initial difference.

Thus each integral target entry is z_c=x_r+2^b_r*t_c for an integer t_c>=0. If any t_c=0, determinism of the ordinary map identifies the two cycles. Otherwise every t_c>=1. After j letters of its block, of which o_j are odd, the target-source difference is

    3^o_j*2^(b_r-j)*t_c.

There remain k-o_j odd steps, so b_r-j>=k-o_j and the difference is at least 2^k. At the endpoint it equals 3^k*t_c. Each block therefore dominates its actual source phases. The omitted source zero run cannot contain a maximum larger than its endpoint y_r, which is included. A target junction zero run consists of positive powers of two times the following block entry, and so cannot create a smaller minimum. This includes zero-length junctions.

Every distinct output consequently has minimum greater than 2^k, maximum greater than 3^k, minimum at least X and maximum at least M. The integer residue-class floor is essential; rational starts do not satisfy it.

The hypothesis M<2^p is explicit. L9583 supplies it for a unit source only with its recorded effective-measure qualification; the present conditional theorem itself uses no analytic input. At positive native offset d, the corresponding size estimate M<d*2^p does not give the required floor.

For a concatenation of total type (jp,jk), let Q=2^p,A=3^k,D=Q-A and Lambda_c be its block start positions. Direct affine composition gives

    D_W=D*H_j,  H_j=sum_(c=0)^(j-1) Q^c*A^(j-1-c),
    z_0=sum_c A^(j-1-c)*2^Lambda_c*x_(r_c)/H_j.

Indeed S_Br=D*x_r at unit offset. At general offset d the correct identity is d*S_Br=D*x_r. This exact formula explains the inherited source factor, but does not pay H_j or remove the integer floor.
