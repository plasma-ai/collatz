---
name: theory/g2_divergence/L4825_nonzero_return_average_obstruction/_proof
title: "Proof of L4825"
desc: "Author proof of L4825: Injective positive increments force a linear full-successor energy cost for uniform symmetric averages along any nonzero spatial phase."
tags: []
sources: []
created: 2026-10-27T19:11:37Z
updated: 2026-10-27T19:11:37Z
---

# Proof of L4825

***

Write T for one of the three maps. Its one-step increment I(x)=T(x)-x is injective on positive integers. For even x it is -x/2. For odd x it is respectively (x+1)/2, (x-1)/2 or (3x+1)/2. The odd values are nonnegative, the even values negative, and each branch is injective.

If the same nonzero displacement delta occurred at consecutive starts t,t+1 of a fixed lag h, subtracting the two identities would give I(x_(t+h))=I(x_t). Injectivity forces x_(t+h)=x_t, contrary to delta!=0. Thus, for k>=1,

    a_k=#{t:x_(t+kh)-x_t=k delta}
       <=ceil(max(N-kh,0)/2).

Let a_0=N, b_k=N-a_k, c_0=1 and c_(+j)=c_(-j)=-1/(2m). Since sum_i c_i=0, exact expansion gives

    ||Fq||^2=sum_(i,j)c_i c_j a_(abs(i-j))
             =-sum_(i,j)c_i c_j b_(abs(i-j)),
    ||1-q||^2=1/(2m).

The coefficient of |q|^2 at k=1,...,m is -(2m+1+k)/(4m^2). Coefficients at m<k<=2m are nonnegative, and the constant coefficient is 1+1/(2m). Using a_k<=(N+1)/2 only on the negative coefficients, and retaining a nonnegative lower bound on the others, yields

    ||Fq||^2 >= N(1+1/(2m))
                 -(N+1)/(4m^2) sum_(k=1)^m(2m+1+k)
              =[(3m+1)N-(5m+3)]/(8m).

This is at least (3N-5)/8 for N>=3. No sign is assigned separately to predecessor-parity cross terms.

The mean of q is one and ||q||^2>=1. Optimizing a complex scalar a gives minimum 1-1/(||q||^2+lambda||Fq||^2), at least lambda c/(1+lambda c), c=(3N-5)/8. For every scale 4^r<=c this is at least 1/2. The number of such scales grows like log N, proving the claimed failure of this trial class. This argument permits a different h, delta and m at every scale.

For the cycle 1,2, the phase (1,1) has one occurrence at each even original start and none at the other starts. These starts are full pd of depth one. The exact deficit at cut 256 is 128, and direct convolution of the successor with the m=1 filter gives energy 130. For a non-orbit affine tape, the same kind of trial can instead have energy 1. Thus forcing is used, but the uniform-average obstruction does not distinguish three from five.
