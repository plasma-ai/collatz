---
name: theory/spine_potential/L8938_fixed_clock_valuation_barrier/_proof
desc: "Proof of L8938: Every fixed ordinary or accelerated odd clock has unbounded fixed-profile ratios."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8938_fixed_clock_valuation_barrier/_proof

***

Set alpha=5/4 and s=1/4. The fourth power of a source-to-endpoint
ratio, for an actual path m to y with o odd inputs in t shortcut steps, is

```text
[v(m)lambda_t(m)^s/v(y)]^4
 = (3^o/2^t) 2^(4v_3(m+1)-4v_3(y+1)) [(y+1)/(m+1)]^5.  (1)
```

Fix t>=1. Let x_t=T^t(8), o=o_t(8), lambda=3^o/2^t, and take

```text
J=2+2^max(1,t-1)h, h=1,2,...,     m_J=3^J-1.
```

The identity 3^(2^r)=1 modulo 2^(r+2), r>=1, follows by induction by
squaring. It gives m_J=8 modulo 2^(t+1), so the first t actual parity
bits match those of 8. The affine identity yields

```text
T^t(m_J)+1=lambda*(m_J+1)+C_t/2^t,
C_t=2^t(x_t+1)-9*3^o >0.                               (2)
```

For t=1,2 the constants are 1,3. For t=3+2r and t=4+2r they are
16*4^r-9*3^r and three times that number, respectively. Thus C_t is
a fixed positive integer. For sufficiently large J, with c_t=v_3(C_t),
the numerator in (2) has valuation c_t, while v_3(m_J+1)=J. Therefore

```text
v(m_J)lambda^s/v(T^t(m_J))
 >= 2^(J-c_t)lambda^(alpha+s) -> infinity.              (3)
```

The endpoint tends to infinity. Every such single contribution is
present in P_s^t v, proving the first assertion.

For the odd clock, write S(x)=(3x+1)/2^v_2(3x+1). The odd orbit of 17 is
17,13,5,1,1,..., with successive exponents 2,3,4,2,2,... . After n odd
steps their sum E_n is 2 for n=1, 5 for n=2, and 2n+3 for n>=3. Put
s_n=S^n(17), lambda_n=3^n/2^E_n, and choose

```text
J=2+2^max(1,E_n-2)h,     m_J=2*3^J-1.
```

Now m_J=17 modulo 2^(E_n+1). This congruence preserves all the first n
exact odd exponents: at each division the residual congruence retains
one bit beyond the cumulative valuation. The affine formula is

```text
S^n(m_J)+1=lambda_n*(m_J+1)+C_n/2^E_n,
C_n=2^E_n(s_n+1)-18*3^n >0.                            (4)
```

Directly, v_3(C_n)=1 for n=2 and zero otherwise. Since
v_3(m_J+1)=J, the analogue of (3) is
2^(J-v_3(C_n))*lambda_n^(3/2), which tends to infinity. These sources
and endpoints are odd positive integers, and the endpoints are eventually
exterior. No rational or 2-adic source is substituted.

This theorem does not concern a fixed number of size renewals: their
ordinary lengths grow with m_J. It therefore leaves the non-strict
size-renewal comparison and the global fixed-source Green sum open.
The obstruction is the loss of the initial valuation spike at the
endpoint under a clock whose length is held fixed.
