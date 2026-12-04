---
name: theory/g0_cycles/shifted_gcd/L10125_common_coast_cyclic_carries/_proof
title: "Complete carry identities and exact local failures"
desc: "The sliding-window coordinate preserves all closing prime powers; explicit ordinary edges and closed minimum controls locate false descent repairs."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Complete carry identities and exact local failures

***

Use K,a,b,alpha,beta,s_i,r_i and the complete P0,Q0,D,S of
[[theory/g0_cycles/shifted_gcd/L10124_common_coast_phase_packing/_index|the two-sided context construction]].
Only its unconditional context statements are used. Fix radius j and
write rho_i,M_i for the least representative and modulus at phase i.
Set h_i=(Z_i-rho_i)/M_i. In an ordinary cycle these are nonnegative
integers. Choosing j large enough at a minimum makes h_0=0.

## The full weighted carry

The ratio of successive moduli gives

    (3^r_i/2^s_i)*M_i/M_(i+1)=3^r_(i-j)/2^s_(i+j+1).

Consequently the exact carry equation is

    2^s_(i+j+1) h_(i+1)=3^r_(i-j) h_i+c_i,
    c_i=2^s_(i+j+1)*(3^r_i*rho_i/2^s_i+K-rho_(i+1))/M_(i+1).

The overlapping dyadic and three-adic context congruences show c_i is
an integer. Equivalently, take an ordinary lift of the full extension
context, substitute its integral h_i,h_(i+1), and use the identity;
such lifts exist by CRT. This also shows that for an edge h_i is a
single residue class modulo 2^s_(i+j+1).

Compose all m rows, retaining the closing row. The products of their
numerators and denominators remain P0,Q0, so

    Q0*h_m=P0*h_0+C_j,
    C_j=(K*S-D*rho_0)/M_0.                         (1)

The second expression follows directly by substituting Z=rho+M h
in the original complete affine equation. It is integral for every
complete word: its rational closed value satisfies the context class,
and D is a unit modulo M_0. Since gcd(D,M_0)=1, exactly

    gcd(D,C_j)=gcd(D,K*S).                          (2)

For every p dividing D this includes
min(v_p(D),v_p(C_j))=min(v_p(D),v_p(K*S)); no radical or bounded
precision replaces the full denominator. At an ordinary zero source,
closure requires C_j=0, equivalently D*rho_0=K*S. Identity (2) alone
does not force another low phase or supply a second divisibility test.

At one fixed phase nested radii satisfy

    M_(j+1)=L_j M_j,
    rho_(j+1)=rho_j+M_j t_j,  0<=t_j<L_j.

Equation (1) yields

    L_j C_(j+1)=C_j-D*t_j.                          (3)

Again gcd(L_j,D)=1, so the complete gcd is unchanged. The shared
checker verifies (1)-(3) at j=0,1,2,3 on 00011,0^21 11,0011011,
and the primitive formal-zero-resultant word 01011010.

## Pointwise ordinary descent fails

At j=0, take the extension 10. Form its exact rho,M,rho',M',c
as above, set a'=3^267,b'=2^422 and choose

    h=(-c*(a')^(-1) mod b')+b',
    h'=(a'*h+c)/b'.

Exact arithmetic gives h'>h>0. The states rho+M h and rho'+M'h'
have valuations 423 and 422 and obey the actual adjacent map. The
analogous 01 construction decreases. These are ordinary positive
edges, not closed countercycles. The pointwise descent supplier is
false, while a full-return assertion is not decided by them.

The full extension graphs at radii zero through three contain both
signs of c. No zero carry has an integral nonnegative next carry at
those radii, consistently with the finite representative exclusions.
No all-radius conclusion is inferred.

## A complete minimum-sign supplier also fails

Compare A^7 B^4 with a second A^r B^n whose exact counts are in
`evidence/assets/sign_counts.json`. They have 3498 and 3499 bits.
Put U=alpha^r,V=beta^n. The value at the cut after the A-run is

    z=K*((1-U)/(1-alpha)+U*(V-1)/(beta-1))/(1-UV).

It exceeds c_A=K/(1-alpha): subtracting c_A leaves
K*U*(V-1)*(1/(1-alpha)+1/(beta-1))/(1-UV)>0.
The A-run therefore decreases toward c_A and the B-run increases,
so z is the minimum. Each two-run word is primitive.

For the large counts, the retained checker certifies

    0<delta=r*(422 ln2-266 ln3)-n*(267 ln3-423 ln2)<2^-3500.

It uses 7600-bit rational enclosures from
ln((d+1)/(d-1))=sum_(k>=0) 2/((2k+1)d^(2k+1)), for d=3 and 2.
Each retained term is rounded down in integer fixed-point arithmetic;
the sum of rounding losses plus an explicit geometric tail bounds
the error. The intervals prove the displayed strict inequalities.
No huge exponent power is materialized. The whole composition defines
the closed rational cycle and gives every phase >K/delta>2^3729.
For the minimum, alpha<4/5,beta>11/10 bound the numerator's two
geometric contributions by 5 and 10. Since 1-exp(-delta)>delta/2,
the minimum is below 30K/delta<2^3740.

For j=0,1,2,3 both cycles have minimum windows
1,011,00111,0001111. The small minimum is below each rho, and
the large minimum is above each rho. Equation (1) gives opposite
C_j signs. At j=4 the large control's representative has 4222 bits,
exceeding its minimum, so C_4<0 whereas C_3>0. A rational nested
carry can therefore jump over zero.

These two controls are unconditionally nonordinary: a positive ordinary
value satisfying the context is at least its least representative,
contradicted at radius zero for the small control and radius four
for the large one. The general two-run exclusion in L10122 retains
its own published-source qualification; it is not needed here.

## Scope and verification

The sign controls disprove a fixed sign from positive rational closure
and a minimum context. They do not satisfy an ordinary zero-source
condition and do not refute it. Likewise, (2)-(3) preserve information
rather than prove a new obstruction. Excluding a nonnegative ordinary
carry cycle containing zero for every radius is equivalent to excluding
ordinary cycles in this focused binary family: choose a sufficient
radius at a cycle minimum, and conversely reconstruct Z_i=rho_i+M_i h_i.

The physical original-source condition is retained through the cyclic
normal form. Changed-sign and changed-multiplier controls are preserved
by the shared residue checker; no cycle exclusion is transferred to them.
The written arguments and exact checks are author-recorded, tier 0,
without a logarithm-measure premise or independent review.
