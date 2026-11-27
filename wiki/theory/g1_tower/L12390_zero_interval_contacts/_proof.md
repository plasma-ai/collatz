---
name: theory/g1_tower/L12390_zero_interval_contacts/_proof
desc: Complete zero-interval walls give equality-depth rigidity and dependent two-anchor values.
tags: []
sources: []
created: 2026-10-29T21:26:42Z
updated: 2026-10-29T21:26:42Z
---

# theory/g1_tower/L12390_zero_interval_contacts/_proof

***

The coefficients of QF below e are those of QA. Contact forces R=[QA]_<n and every coefficient of QA from n to e-1 to vanish. Therefore QA-R=z^e S, with deg S<=n+k-1-e=n-d-1. The remaining contact coefficients are exactly QB+S=0 modulo z^(N-e). Conversely these equations imply all original contact rows.

If n<=d then deg QA<=n+k-1<=e-1. Since N>=n+k, all its coefficients at degrees at least n are forced to zero. As deg A=k-1, this is equivalent to deg Q<=n-k. For N<=e this proves the first classification. For N>e the additional condition is QB=0 modulo z^(N-e). Because B(0)!=0, multiplication by B is invertible over the formal power series with rational coefficients, so this is equivalent to z^(N-e)|Q. The stated integral pairs satisfy the equations in the reverse direction. Negative degree means the zero polynomial. When k>=d and n<=d, deg Q<=0, and the positive z-divisibility after e forces even a constant Q to be zero.

For the ordinary source, complete iteration gives C+F_k(w)=w^k u_k with u_k=2^E'_k(x'_k+1). Across the zero interval, 2u_(j+1)=3u_j, hence u_e=2^E'_k 3^d m_k and C+A(w)=w^e u_e. Subtract QA-R=z^e S to obtain

    aC+b=3^n w^e (Q(w)u_e-S(w)).

Substitution gives the displayed original-value factorization. If S is nonzero, n>=d+1 and deg S<=n-d-1, so every term in 3^(n-d)S(w) is an integer multiple of 3. If S=0 the assertion is immediate, including n<d.

At two intervals, subtract the polynomial equations QA_i-R=z^e_i S_i and divide by z^e1. This gives S1+QT=z^(e2-e1)S2. Applying the value factorization twice and eliminating the SAME original value gives the asserted Lambda relation. No two independent valuation gains result.

The late condition applies to any fixed positive integer: each even block can only decrease x+1, and each odd shortcut step multiplies x+1 by 3/2. Thus 2^d<=x'_k+1<=(3/2)^k C, and d<k once k>log2(C)/(2-log2(3)). A present-dominated physical odd run of depth D gives a native zero interval of length at least D-1; its first odd step can follow a nonzero even-block deposit. The finite source14, with the present-dominated state7 of depth3 and native zero interval[1,3), shows why D cannot always replace D-1.

These are algebraic statements and necessary grade constraints. They give no bound on the selected coefficient lift or primitive original image. The positive source462, with F=1+2z^3+4z^6 modulo z^7 and (Q,R)=(1-2z^3,1), also shows that the equations need not have generic rank.
