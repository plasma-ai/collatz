---
name: theory/models_computation/source_elimination/L12451_unbounded_half_rank_completion_clocks/_proof
title: "Proof of L12451"
desc: "Positive ordinary packet instances defeat every uniform numerical exit-tail bound for the entire early negative-cycle half-rank family."
tags: []
sources: []
created: 2026-10-30T02:00:00Z
updated: 2026-10-30T02:00:00Z
---

# Proof of L12451

***

Write D=3^23, C0=452462283127, N0=181549864782, P=188286357654,
N=N0+Pj, A=2N/3+2 and R=(2^(N+36)-C0)/D+1 for ordinary j>=0.
L12433 supplies the native packet, its canonical original and
2^(N-1)<R<2^N. The low cut is H0=2^(N+2)-4 at source clock 34;
the exit is 3^A-10 at source clock N+36.

## Numerical separation with independent clocks

Put z=3^A and suppose its source z-10 has H initial O letters. For a
positive donor y=3^(A-d)-h with d>H,

    T^t(y)+1 <= (3/2)^H*(y+1) < 3^A/(3*2^H) < 3^A-9

for every t<=H. Every source value in the box plus one is at least
3^A-9, so no merger exists.

For 4<=d<=H, write the two tails at s,t<=H as
(3^s z+b_s)/2^s and (3^c z/3^d+b_d)/2^t, c<=t. The source constant
is b_s=-9*3^s-2^s. Numerical equality requires

    [2^t*3^(s+d)-2^s*3^c]z
      +3^d[2^t*b_s-2^s*b_d]=0.

The coefficient of z is a nonzero integer: equality would force s=t
and c=s+d>t. For any donor word its nonnegative addition beta obeys
beta<=3^c(2^t-1). Thus

    |b_s|<=10*3^H, |b_d|<=3^H(10+2^H),
    |3^d(2^t*b_s-2^s*b_d)|<22*36^H.

But z>=3^(4H+3)>22*36^H. The full numerical defect cannot vanish.
This argument does not presume the two parts of the defect vanish
separately; it proves that every nonzero coefficient is too large.

## Ordinary packet instances and original-price interface

Let M=2^(H-4) and take the displayed j=j0+M. Since

    A-2=4*(N0/6+3^22*j),

we have 3^A=9 modulo 2^H, so the actual source starts with H O letters.
Also A>=3^22*2^(H-2)>=4H+3. L12449 puts every positive canonical
early -5 half-rank donor into this exit family with d=-k>=4. Hence the
general separation applies with the original prices and both clocks.

The input is fixed during each finite-box proof. Quantification is
for every H there exists an ordinary packet, not there exists one
ordinary packet for all H. Source-dependent unbounded completion,
later shadow entry, other donors and other source cuts remain open.

The checker tests packet parameters at H=4,16,64,128,256,1024 and
materializes small positive all-O source powers for H=4 through 12.
All 6186 positive donor exits in those latter cases are tested against
every pair of clocks in the box. The infinite reduction above supplies
the theorem, not extrapolation from those finite tests. Complete
3x-1 and 5x+1 control cycles are retained.
