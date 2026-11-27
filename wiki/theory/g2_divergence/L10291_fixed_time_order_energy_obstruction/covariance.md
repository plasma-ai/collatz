---
name: theory/g2_divergence/L10291_fixed_time_order_energy_obstruction/covariance
title: "Covariance repairs and the single-lag optimum"
desc: "Exact multiplier covariance can be made arbitrarily accurate without controlling full energy; the entire single-lag spatial class has an explicit optimum."
tags: []
sources: []
created: 2026-10-28T19:50:00Z
updated: 2026-10-28T19:50:00Z
---

# Covariance repairs and the single-lag optimum

***

These supporting calculations are author-derived. Let T=T_(a,c),
a>=3 odd, c in {-1,1}, and let R be its time/spatial reset. For a
spatially even multiplier the exact product rule is

    R(h(s,u^2)G)=h(s,u)RG
       +s u^((a+c)/2)[h(s,u^a)-h(s,u)]O_G(s,u^a).       (1)

Here G=E_G(s,u^2)+u O_G(s,u^2). It follows by direct expansion. If
R(hG)=hRG for every Fourier polynomial G, testing G=1 and G=u^2 forces
the odd spatial part of h to vanish; then h(u)=h(u^2). Square-summable
Fourier coefficients on each doubling chain force every nonzero spatial
coefficient to vanish. This universal commuting conclusion does not
classify transports tailored to a single source.

For even M>0 and p>=1 set h_in=1-s^p u^M and
h_out=1-s^p u^(M/2). Each odd original row t contributes exactly

    s^(t+p+1)[u^(T x_t+M/2)-u^(T x_t+aM/2)]            (2)

to R(h_in F_N)-h_out RF_N. Even rows contribute zero, and the time
rows in (2) are distinct. Therefore the squared defect is 2O_N, with
O_N the number of odd original states. It has no small factor from M.

For source 27, cuts 4 and 6, M=32,p=2, the new row x_4=47 contributes
s^7(u^87-u^119), although x_4+1=48 is not divisible by 32. The selected
zero-residue row remains s^3 u^32 in the original spatial coordinate
(or s^3 v after u^32=v). Its being unchanged does not remove (2).

## Dilation averaging repairs covariance, not energy

Let L>=1 and

    phi_L(u)=L^(-1)sum_(j<L)u^(M a^j),
    h_in=1-s^p phi_L(u),
    h_out=1-(s^p/L)sum_(j<L)u^((M/2)a^j).

For each odd row the a-dilation in (1) telescopes to its two endpoints.
Consequently

    ||R(h_in F_N)-h_out RF_N||^2=2O_N/L^2.              (3)

There is no commutator spectral-gap obstruction. Write c_d for the number
of lag-p original displacements equal to d. Parseval gives the complete
energy, including the D channel,

    E_N(h_in)=(2N+1)(1+1/L)-(2/L)sum_(j<L)c_(M a^j).   (4)

For a distinct-state orbit each c_d<=2^p by the parity-word argument of
[_proof.md](_proof.md). Thus (4) is at least
(2N+1)(1+1/L)-2^(p+1). Making the covariance defect arbitrarily small
does not provide a bounded energy for fixed p.

The exact N=42,p=2,L=64 controls have energy 5525/64 for the GE_bin
source 61570880603, source 1, and native five-map source 7, with M=16.
Their defects are respectively 15/1024, 21/2048 and 13/1024. These
fractions are reconstructed by the shared evidence, not inferred from
floating point quadrature.

## The strongest single-lag spatial refit

For N>p and positive integer M allow any analytic spatial polynomial
phi, including its constant, in h=1-s^p phi(u^M). Put C=2N+1,
k_0=N-p+c_0, and k_(d/M)=c_d for d>0 divisible by M. Other k's are zero.
Direct multiplication gives

    E_N(h)=C(1+sum_l|phi_l|^2)-2 Re sum_l k_l phi_l,
    min_phi E_N(h)=C-sum_l k_l^2/C,
    phi_l=k_l/C.                                       (5)

Each time slice of phi F has distinct spatial shifts and its squared
norm integrates to N||phi||^2; the two cross terms count the indicated
original displacements and the zero displacement from D. This proves
(5), including both endpoints. Only finitely many k_l are nonzero, so
the optimum is attained by an actual polynomial.

On a distinct prefix c_0=0, c_d<=2^p and sum_d c_d=N-p. Hence

    min E_N >=2N+1-[(N-p)^2+2^p(N-p)]/(2N+1),           (6)

which is (3/2)N+O_p(1). This rules out this entire fixed-lag class as a
bounded-energy supplier on a divergent orbit. It does not rule out the
growing time order required by the main claim. The exact p=2,M=1
optima are 151/13 for source 27,N=6 and 5607/85 for the GE_bin source,N=42.
Repeated zero displacements on a periodic orbit invalidate the distinctness
hypothesis exactly where a periodic filter can succeed.
