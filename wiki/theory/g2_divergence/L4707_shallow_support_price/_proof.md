---
name: theory/g2_divergence/L4707_shallow_support_price/_proof
title: Proof of the shallow support price
desc: Two exact row identities force the first coefficient; three columns repair the price without repairing image quality.
tags: []
sources: []
created: 2026-10-27T17:11:09Z
updated: 2026-10-27T17:11:09Z
---

# Proof of the shallow support price

***

The first step from n=(2R-1)/3 is R. The following states are powers of two
down to 1, then the cycle 1,2. The initial depth v2(n+1) is one, and all
future depths are at most one. Thus the initial time is globally pd.

Put z=z_0, K=2n+1 and D=2^(k-S). For 0<=j<=S,
z_(j+1)=2^(k-j)+1. Twice the second constraint minus the first gives

$$\sum_jq_j=-Kq_0,\qquad
D\sum_j2^{S-j}q_j=Kq_0. \tag{1}$$

The first identity also gives sum_(j>=1)q_j=-2zq_0. Since K and q_S are
odd, the weighted sum in (1) is odd, and v2(q_0)=k-S. Hence

$$H\ge2^S|q_0|+\left|\sum_{j\ge1}q_j\right|
\ge R+2zD.$$

To construct a lift set F=K-R, G=-2zD, and use only

$$q_0=D,\qquad q_{S-1}=F-G,\qquad q_S=2G-F.$$

These positions are distinct since S>=2. Their ordinary and weighted sums
satisfy (1), which is equivalent to the original two constraints. The last
coefficient is odd. At S=k, q_0=1 and

$$q_{k-1}=5z/2,\qquad q_k=-9z/2,\qquad
H=R+19z/2=(22R+19)/3.$$

For precision and image conventions, let F_t be the affine pair satisfying
F_t(n)=2^t z_t. The selected row-two image is
sum_j 2^(k-j)q_j F_(j+2), with baseline L=k+2. Direct composition of
the initial odd step, halving run and next odd step gives

$$A=-14R-17,\quad B=-\frac{34R^2+36R+17}{3},\quad
An+B=2^{k+2}E,\quad E=-\frac{31R+28}{6}.$$

The leading coefficient is odd, so the full content g=gcd(A,B) is odd.
The identity

$$588|B|-(476R-74)|A|=4590$$

implies g divides 4590. For odd k>=3, v2(E)=1, so removing g leaves
exact precision k+3. Finally |B|>34R^2/3 gives

$$\frac{2^{k+3}g}{|A|+|B|}
\le\frac{8R\cdot4590}{34R^2/3}=\frac{3240}{R}.$$

Thus a uniformly bounded H/2^S coexists with primitive quality tending
to zero. This family is convergent; only the stated pointwise inferences
are refuted.
