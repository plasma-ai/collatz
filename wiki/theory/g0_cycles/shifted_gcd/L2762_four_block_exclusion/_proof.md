---
name: theory/g0_cycles/shifted_gcd/L2762_four_block_exclusion/_proof
title: "Shifted-gcd bound for words with at most four blocks"
desc: "Author-recorded argument for L2762."
tags: []
sources: []
created: 2026-10-27T17:44:00Z
updated: 2026-10-27T17:44:00Z
---

# Shifted-gcd bound for words with at most four blocks

***

Rotate w to end in an exponent greater than one and write it as m blocks 1^(a_i-1),(1+b_i), with a_i,b_i>=1 and 1<=m<=4. Then K=sum a_i, E-K=sum b_i and H=gcd(b_i). Since H>=2, E-K>=2m. By L2731, rho=G/(2q)=M/d with M=2^H-1. A word with rho>1 has log2(3)<E/K<2, and tau=gcd(D,T_0) does not depend on the rotation.

L2732 gives rho<mF2^(-K/S_m) with S_m=sum_(j<m) log2(3)^j and F=2^E/D. Put lambda=E-K log2(3)>0. L328 gives lambda>1/(360K^(13.3)), with its published-source qualification unchanged. Since 1/(1-e^(-x))<1+1/x for x>0 and ln 2>9/13, we get F<1+520K^(13.3). The logarithm bound follows already from the first three positive terms of the series for ln 2 at z=1/3.

The exact inequality 3^41<2^65 gives the following rational upper bounds s=a/b for S_m, in order m=1,2,3,4:

    s = 1, 13/5, 51/10, 91/10.

For all four cases mF<2084K^14. At K_0=2048 the checker verifies the exact integer inequalities

    (2084 K_0^14)^a < 2^(b K_0),
    (K_0+1)^(14a) < 2^b K_0^(14a).

The ratio ((K+1)/K)^(14a) decreases with K, so induction propagates the first inequality to every K>=K_0. Thus rho<1 on that whole tail.

For K<K_0 and fixed K, F decreases as E increases. The sufficient inequality mF2^(-K/s)<1 is checked exactly as

    (m 2^E)^a < D^a 2^(bK).

Once it holds it closes every larger E. The finitely many remaining pairs obey 3^K<2^E<4^K and E-K>=2m; the integer bit length of 3^K supplies the least E, without a logarithm approximation. There are 0, 4, 19 and 72 pairs for m=1,2,3,4, with maximal K respectively absent, 10, 41 and 46. No floating-point decision enters this coverage.

At each remaining pair, enumerate every composition of K into m block lengths and every composition of E-K into m drops of gcd at least two. Only drop letters have t_i>0, so T_0 is a sum of m explicit terms. The checker computes d=D/gcd(D,T_0) exactly for all 36+60734+4783023=4843793 words. None has d<M, so none has rho>1, and none has d<2^(H+1)-3. The least ratio d/(2^(H+1)-3) is one, attained by powers of (1,1,3).

At pairs outside the list the bound already gives rho<1. Hence rho<=1 for every word in the class, which is G<=2q. A primitive rational cycle with H=1 has M=1 and rho=1/d<=1. This is a complete finite-block result. It says nothing about words with five or more blocks.
