---
name: theory/g2_divergence/L4831_joint_local_nonincrease/_refutation
title: "Refutation of L4831"
desc: "Author refutation of L4831: Consecutive full shallow cuts 72 and 74 of the original source 27 refute local non-increase after quadratic products, simultaneous residual directions and old-space reoptimization."
tags: []
sources: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:30:00Z
---

# Refutation of L4831

Use the shortcut map T(x)=x/2 on even integers and T(x)=(3x+1)/2 on odd integers. Starting at n=27, generate the entire history through its eventual 1,2 cycle. With d_t=v2(x_t+1), a selected start t satisfies d_t<=2 and d_(t+h)<=d_t+floor(2h/3) for every h>=0. The periodic tail makes this an exact finite check. It certifies A=72 and B=74 and excludes any selected cut strictly between them.

## The precise bank

At a cut N and scale k<=r let H=min(N-1,max(bit_length(N),2^k)). A pair (h,delta), 1<=h<=H, is eligible if x_(t+h)-x_t=delta for at least two selected starts t with t+h<N. Its coefficient a_N(h,delta) counts every original pair with that lag and displacement. For each dyadic lag cutoff L<=H, also including H and min(H,2^k), include the real column

    phi_(L,delta)=sum_(eligible h<=L) a_N(h,delta)
                   (s^h u^delta+s^(-h)u^(-delta)).

At A the native bank contains 1 and the spans of these columns at cuts 4,min(16,A),A and all k<=r, retaining earlier coefficients. At B add the native columns from 4,min(16,B),B to that original span. The use of a finite specified sequence of retained cuts is part of this refuted claim.

For an original basis 1,phi_i add all phi_i phi_j-integral phi_i phi_j. Optimize the complete successor functional, form g_i=phi_i q-integral phi_i q, select an independent extension modulo the old space and apply L4830's Schur formula. At B keep every old polynomial before the new quadratic and residual extension. Changing an independent basis within the same original span does not change these spaces.

## Exact certificate

The replay uses the retained original successor

    Q_N=sum_(t<N)s^(t+1)u^(T(x_t))
       =F_N+s^N u^(x_N)-u^27.

It constructs the full parity autocorrelation by summing all four pieces. If Phi is a polynomial basis, its rational Gram matrix is

    G_ij=<Phi_i,Phi_j>+4^(-r)<Q_N Phi_i,Q_N Phi_j>.

The minimizer solves G a=e_0 and the minimum is 1-a_0. The evidence performs a separate direct convolution of the final polynomial with every successor monomial; it checks the same cost from the resulting coefficients. It also verifies the full Schur gain and the nested-space identity

    w_B-w_A=4^(-r)integral (|Q_B|^2-|Q_A|^2)|q_A|^2
             -integral (1+4^(-r)|Q_B|^2)|q_B-q_A|^2.

At (A,B,r)=(72,74,3), rational comparison gives the strict interval (33/5000,67/10000). Thus w_B>w_A. There are no numerical integration errors or omitted terminal terms. The exact inputs are n=27, these cuts and scale, the definition above and the retained deterministic evidence code; large intermediate rational numerators are regenerated rather than imported from a success log.

## Controls and repair

The same complete calculation uses source 1 at cuts 14,16; 2^16 and (4^8-1)/3 at 30,32; signed source 5 at 13,16; quinary source 13 at 7,9; the complete ternary glide 2081751768559 at 165,166; and three explicitly marked non-orbit or formal controls. At the glide window all nonconstant original columns are absent and the increase is exactly 128/88831. These finite failures can be paid by a permanent source-dependent head and do not exclude cofinal amortization.

The strongest degree repair replaces the finite rule by the complete conditional optimum of L4830. Its exact T-R balance still needs the original forcing to control the accumulated signed term. Positivity of individual residual gains is not that estimate.
