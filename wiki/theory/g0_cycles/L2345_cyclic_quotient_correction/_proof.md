---
name: theory/g0_cycles/L2345_cyclic_quotient_correction/_proof
desc: "Ordered cyclic residues, exact signed corrections, complete denominators and inverse-grid reconstruction."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:30:00Z
---

# theory/g0_cycles/L2345_cyclic_quotient_correction/_proof

***

## Construction before estimates

Let r be odd, and let block i end in a legal reversal. Put
N_i=3^(m_i), q_i=2^(A_i), R_i=rho(block i), B=2^H, h=B+1, c=B-1.
At its post-reversal cuts the same source has

```text
q_i S_(i+1)=N_i S_i+h R_i,
q_i W_(i+1)=-N_i W_i+c R_i.
```

Write Q0=product q_i, N0=product N_i, D=Q0-N0>0, M=Q0+N0.
The ordered cyclic kernels are

```text
P_+(i)=sum_j [product of q before j] [product of N after j] h R_j,
P_-(i)=sum_j [product of q before j] [product of (-N) after j] c R_j,
```

where j runs once around the word starting at i. Thus S_i=P_+(i)/D
and W_i=P_-(i)/M. Order and signs are essential in these formulas.

Choose L=2^u 3^v, u>=H+2, v>=0. D and M are coprime to L. Define
the *cyclic*, least-nonnegative residues

```text
e_i^+=P_+(i) D^(-1) mod L,
e_i^-=P_-(i) M^(-1) mod L,          0<=e_i^+,e_i^-<L.
```

These are constructed from the whole ordered kernel, not independent local
reference choices. Define exact signed corrections

```text
C_i^+=(h R_i+N_i e_i^+-q_i e_(i+1)^+)/L,
C_i^-=(c R_i-N_i e_i^--q_i e_(i+1)^-)/L.
```

They are integers: the defining residue equations give both divisibilities.
With Z_i^+=(S_i-e_i^+)/L and Z_i^-=(W_i-e_i^-)/L, the exact quotient is

```text
q_i Z_(i+1)^+= N_i Z_i^+ + C_i^+,
q_i Z_(i+1)^-= -N_i Z_i^- + C_i^-.
```

The cyclic corrected kernels are explicitly

```text
P_+^corr(i)=(P_+(i)-D e_i^+)/L,
P_-^corr(i)=(P_-(i)-M e_i^-)/L.
```

In particular a negative corrected sum kernel is a genuine exclusion: since
S_i>0 and 0<=e_i^+<L, Z_i^+<0 is incompatible with integral S_i. The
criterion is sufficient, not necessary, for sum nonintegrality at this L.

## Both conductors and the propagated grid

If x=a/b is reduced with gcd(b,L)=1 and e=x mod L, then
(x-e)/L=(a-be)/(Lb), where L divides a-be and
gcd((a-be)/L,b)=1. Its reduced denominator is exactly b. Consequently

```text
den(Z_i^+)=den(S_i),    den(Z_i^-)=den(W_i).
```

No part of either full conductor has disappeared. In L2339's notation these
are q_D/gcd(q_D,K_i) and q_M/gcd(q_M,K_i). The complete ordinary conductor
Q=q_D q_M and Q|K_i are unchanged; in particular we do not replace actual
q_M cancellation by a gcd guard.

The actual inverse pair is retained as

```text
l_i=(e_i^++e_i^-)/2+(L/2)(Z_i^++Z_i^-),
sigma_i=(e_i^+-e_i^-)/(2B)+(L/(2B))(Z_i^+-Z_i^-).
```

The original rational source has odd two-adic phases. Since 4B divides L,
its residue pair obeys

```text
e_i^++e_i^- == 2 mod 4,
e_i^+-e_i^- == 2B mod 4B.
```

Hence integral Z_i^+,Z_i^- reconstruct odd ordinary l_i,sigma_i. Conversely,
ordinary S_i,W_i give integral quotients. The full block equations transport
these phases and every intermediate exact literal valuation; there is no new
free choice of the grid at a later cut. The original word, its primitive rank,
leastness, cone, and actual height divisor remain separate predicates on that
same return.

## The unequal-denominator remainder is absorbed, not discarded

For common N and reference q0,R0, put d0=q0-N and
Y_i=d0 S_i-h R0. Then

```text
q_i Y_(i+1)=N Y_i+h Delta_i,
Delta_i=(q0-N)R_i-(q_i-N)R0.
```

Take the same cyclic residues for Y modulo a 2,3-smooth delta, using
E_i=d0 e_i^+-h R0 mod delta. The corrected forcing is the integer

```text
(h Delta_i+N E_i-q_i E_(i+1))/delta.
```

Thus the unequal determinant is compensated by the cyclic residue difference;
there is no assertion that delta divides Delta_i alone. For the
H5,n20,q0=2^33,q1=2^34 fixture,

```text
R0=3688760593, R1=3620736145, delta=68024448,
Delta1=-32033351194221002624,
Delta1 mod delta=47128960.
```

The exact nonzero remainder is preserved. It is not silently replaced by the
equal-q digit formula.


## Scope and controls

For odd multiplier $p$ and odd forcing $f$, replace $N_i$ by $p^{m_i}$, $R_i$ by its $p$-numerator, offsets by $f(B+1)R_i,f(B-1)R_i$, and use $L=2^u p^v$. Positive returns require $fD>0$; denominators use $|D|$ when needed. The same congruence proof applies. This construction alone cannot exclude the positive $3x-1$, $5x+1$, or negative $3x+1$ controls.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/cyclic_tests|Exact fixtures and failed sign/transformation inferences]] retain the H5 unequal remainder, H37 mixed corrections, the held H31 actual-difference example, and d5/d31 controls. In particular the first raw alignment defect is 205124433896; the quotient is not automatically another forcing-one ordinary source.
