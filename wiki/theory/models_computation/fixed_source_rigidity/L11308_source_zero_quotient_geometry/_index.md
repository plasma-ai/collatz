---
name: theory/models_computation/fixed_source_rigidity/L11308_source_zero_quotient_geometry
title: "L11308: source-zero quotient geometry and its binary image"
desc: "The exact saturated quotient, area/index cancellation under source shear and an odd image theorem separate arithmetic index from the useful lift price."
tags: []
sources: []
id: L11308
statement: "Let p>q=2^a with p odd,a>=1,c=p-q, m>=0,R>=1,k>=1, and retain an ordinary integer path q y_(i+1)=p y_i+c e_i with binary e through state m+R+k+1. Put H_(m,R,k)=(e_(m+r+i))_(0<=r<=R,0<=i<k). Let L=ker_Z H_(m,R,k)^t, Phi(lambda)=sum lambda_r y_(m+r), alpha(lambda)=sum lambda_r p^r q^(R-r), A=L intersect ker Phi, and Lprime=ker_Z H_(m,R-1,k+1)^t. Then B=(qX-p)Lprime equals A intersect ker alpha and is saturated in A. If (Phi,alpha) has rank two on L, with images Phi(L)=I Z, alpha(A)=g_A Z and joint image index J, then J=I g_A, det(B)/det(L)=sqrt(||a0||^2||b0||^2-<a0,b0>^2)/J for a0=proj_span(L)y and b0=proj_span(L)(p^r q^(R-r)), and the quotient-layer distance is g_A/||proj_span(A)(p^r q^(R-r))||. The area and J are invariant under any integral same-word source shear y->y+t(p^r q^(R-r)). If rank_F2 H_(m,R-1,k+1)=k+1, then this rank-two branch holds and v2(I)=v2(J)=k a while g_A is odd."
status: proved
tier: 0
depends_on: ["L11295"]
created: 2026-10-29T19:00:00Z
updated: 2026-10-29T19:11:02Z
---

# L11308: source-zero quotient geometry and its binary image

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11308_source_zero_quotient_geometry/_proof|_proof]]: Saturated rational-root kernel, image area and the precise modulo-2 rank hypothesis.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean proof is claimed.

Rows are identified with their coefficient polynomials of degree at
most R; multiplication by qX-p takes a row of Lprime into that space.
The vector y is (y_m,...,y_(m+R)), and the spans and projections in the
covolume formulas are Euclidean real spans. All image gcds are positive
on the stated rank-two branch. Covolume of a zero-dimensional kernel
is 1.

The evaluation image is a raw state/homogeneous image; it is not the guarded physical-original lattice of GE. The complete carry and content still belong to [[theory/models_computation/fixed_source_rigidity/L11295_paid_window_contacts/_index|the native window pullback]]. The proof includes an odd-normal rank-zero example and an even-image example showing that rational shortened rank cannot replace rank modulo 2.

## Roadmap

The [[research/models_computation/source_arithmetic_tools/rigidity/normal_windows/_index|normal-window sketch]] states the remaining native height and uniform-shift obligations. The stated finite and algebraic conclusions are complete; they do not prove native exclusion.

Read [_proof.md](_proof.md) and run the focused exact evidence from the repository root:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/normal_windows/evidence/main.py

The [[research/models_computation/source_arithmetic_tools/rigidity/normal_windows/evidence/_index|evidence scope]] distinguishes the finite checks from the unbounded proof.
