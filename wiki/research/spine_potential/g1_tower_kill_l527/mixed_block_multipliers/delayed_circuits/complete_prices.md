---
name: research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/complete_prices
title: Disconnected circuits with complete return prices
desc: Actual source2386 couples globally present-dominated depths7 and8; exact retuned multipliers retain every shallow connector and terminal coefficient.
tags: []
sources: []
created: 2026-10-29T06:39:14Z
updated: 2026-10-29T08:02:58Z
---

# Disconnected circuits with complete return prices

To test whether the observed toll sharing pays a real return, retain
A=1-w, R=A Z and the complete weight

    W=|A|^2+|R|^2,  lambda=integral W,
    P=the strictly positive-time Fourier part of W.

This is a Laurent character polynomial, including every prime coordinate.
Let S=||P||^2 and B=||AP||^2+||RP||^2. Orthogonality gives the explicit
source-dependent growing-support trial

    alpha=S/B,  h=A(1-alpha P),
    E=||h||^2+||hZ||^2=lambda-S^2/B.                     (2)

Indeed integral W P=S, while integral W|P|^2=B. All time-zero components
of W are retained in B. The time-zero row of h is exactly1; the full
product, including its terminal terms, is used. This is a parameter-Hardy
trial, not a bidisk-polynomial assertion.

Exact arithmetic gives the following complete energies:

| source | cut | lambda | complete trial energy |
| --- | ---: | ---: | --- |
| 27 | 33 | 22 | 80326/4597 ≈ 17.4735697194 |
| 27 | 40 | 24 | 114640/6017 ≈ 19.0526840618 |
| 97 | 8 | 8 | 343/53 ≈ 6.4716981132 |
| 97 | 9 | 10 | 2178/269 ≈ 8.0966542751 |
| 97 | 14 | 12 | 499/52 ≈ 9.5961538462 |
| 871 | 76 | 60 | 6563842/141607 ≈ 46.3525249458 |
| 871 | 84 | 64 | 8649848/174775 ≈ 49.4913345730 |
| 871 | 91 | 70 | 4238074/78367 ≈ 54.0798295201 |

The n27 interval33->40 contains the entire depth-six run and following
even step. Prime5 reuse and a deeper run do not pay this return for (2).
The trial improves the uncorrected energy but does not give the required
cumulative bound. No mass-monotonicity assertion follows from trial energies.

Repair: split P at the old complete cut N0 into P0 and D=P_N-P0, and
retune their coefficients against the entire NEW weight:

    h=A(1-alpha P0-beta D).

Set G_ij=<A f_i,A f_j>+<R f_i,R f_j>, b_i=<A,A f_i>+<R,R f_i>,
where f_1=P0,f_2=D. The exact two-variable minimizer has coefficients
G^(-1)b and complete energy lambda-b^T G^(-1)b. The matrices in the test
are positive definite. Every endpoint contribution from the old and new
weights stays in these polynomials. This includes old terminal terms
that cease being terminal after extension.

| source | complete return | retuned new energy |
| --- | --- | --- |
| 27 | 33->40 | 319644904/16781299 ≈ 19.0476854027 |
| 97 | 8->9 | 194707/24164 ≈ 8.0577305082 |
| 97 | 9->14 | 231899/24212 ≈ 9.5778539567 |
| 871 | 76->84 | 527194251242/10659438475 ≈ 49.4579759036 |
| 871 | 84->91 | 1333709463128/24682510523 ≈ 54.0345951391 |

Retuning improves the one-direction trial but every tested complete return
still has positive cost relative to the preceding one-direction trial.
Products are retained through time2N (80 at the n27 return,182 at the last
n871 cut). This is an exact test of specified finite trial spaces. It
neither bounds the unrestricted optimum below nor refutes a bound C(n).
The trial-space failure leaves the unrestricted cumulative construction open.

## Disconnected witnesses

Disconnected equal-ratio windows occur on actual native orbits. The following witnesses are replayed from their original sources.

| first even mark | later even mark | separation in heads | common ratio |
| ---: | ---: | ---: | --- |
| 935 | 1155 | 12 | 496/495 |
| 1935 | 3645 | 22 | 1216/1215 |
| 2387 | 3069 | 9 | 1024/1023 |
| 6363 | 8181 | 9 | 2728/2727 |

This is a finite discovery test, not a classification beyond its declared
initial mark range. Each pair is on one original positive integer orbit,
not two independent realizers. The paths are in disconnected_first_test.json
and are reconstructed by its script. Thus disconnected-window circuitry
is not removed by L11128.

For n=2386 the complete heads through the next return are:

| head index | time | state | depth |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 2386 | 0 |
| 1 | 1 | 1193 | 1 |
| 2 | 3 | 895 | 7 |
| 3 | 11 | 7654 | 0 |
| 4 | 12 | 3827 | 2 |
| 5 | 15 | 4306 | 0 |
| 6 | 16 | 2153 | 1 |
| 7 | 18 | 1615 | 4 |
| 8 | 23 | 4090 | 0 |
| 9 | 24 | 2045 | 1 |
| 10 | 26 | 1534 | 0 |
| 11 | 27 | 767 | 8 |
| 12 | 36 | 9841 | 1 |

With eta_i=s^(h_i)chi((x_(h_i)+1)/2387), the actual integer identity

    2387*768=896*2046

and 27=3+24 give eta_11=eta_2 eta_9. The eleven old columns
w,eta_1,...,eta_10 are rationally independent; the new column has exactly
this relation. This is an actual relation of four distinct heads, outside
L11128's midpoint class. Times3 and27 are globally present-dominated, of
depths7 and8. Global pd is checked against the entire orbit to its first1
and the decreasing periodic tail; it is not inferred from a finite
lookahead. This source reaches1 at time67 and is not an H1 counterexample.

The full old residual contains all eleven old blocks. Its four-term core
on adding the new block is, with z=eta_2,y=eta_9,

    (1-w)+(1-w^8)z+(1-w^2)y+(1-w^9)zy.                  (P9)

The other eight old heads remain independent phases with their own full
dipole amplitudes. They are not omitted or assigned a favorable value.
Formula P9 equals

    (1+z)(1+y)-w(1+w^7 z)(1+w y).

This exposes a genuine mixed product, while leaving the complementary
old-head contribution present. Dividing by either displayed factor without
paying that complement would not be an admissible correction.

### Full logarithmic first test

For a core A+Bz+Cy+Dzy, angular Fourier expansion gives

    E_(z,y) J0(t|A+Bz+Cy+Dzy|)
      =J0(t|A|)J0(t|B|)J0(t|C|)J0(t|D|)
       +2 sum_(m>=1) J_m(t|A|)J_m(t|B|)J_m(t|C|)J_m(t|D|)
                              cos(m arg(A D conjugate(B C))).

It follows by matching the two phase frequencies and the rotation
frequency; the only indices are (m,-m,-m,m). Combining this with the kernel and independent-phase identities in L11129 retains the full independent old weight. In the source1934 example,
the old columns already have additional relations, so this simplification
was explicitly NOT used. Its complete polynomial norm is tested exactly; the [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/coupled_return|joint prime-torus computation]] additionally samples its actual full original and residual logarithmic increments.

Exploratory quadrature, not a sign certificate, gives:

| original source | full return | free baseline | signed credit | full increment |
| ---: | --- | ---: | ---: | ---: |
| 934 | 36->38 | .05843398 | -.00340064 | .05503334 |
| 2386 | 27->36 | .09287323 | -.00637585 | .08649739 |
| 6362 | 27->30 | .12909779 | -.00390746 | .12519032 |

The n6362 return includes BOTH following even steps. The extra independent
head at29 is retained in the common background and in the free baseline.
Agreement between quadrature resolutions is not an interval proof. All quoted estimates are exploratory and the numerical utilities label their output certified:false. The source identification and the
integral formulas are exact, independently of those numerical values.

### Exact normalized polynomial construction and repair

Apply the complete positive-time covariance correction above, then
retune its old and new profiles jointly against the entire new weight.
The source2386 trial has exact values

    old energy = 506/27,
    new retuned energy = 739128454/36270479,
    increment = 1603605884/979302933 >0.

Its two separately charged squared norms are

    ||h||^2  = 2653279697467394/1315547646889441,
    ||hZ||^2 = 24155263371642072/1315547646889441.

The initial time row remains1, and every product coefficient through time72
is charged. The exact convolution agrees with the Gram minimum.

The other full-return retunings likewise have positive exact increments:

| source | full return | retuned increment | final product time |
| ---: | --- | --- | ---: |
| 934 | 36->38 | 307794191672/206044627321 | 76 |
| 1934 | 63->70 | 655031790607224/143891135778671 | 140 |
| 6362 | 27->30 | 538305244/181318365 | 60 |

The n1934 return includes all three following even steps. No row after the
first even step is silently discarded. The positive increments refute
local payment by these particular trial spaces. They neither bound the
unrestricted optimum from below nor refute a cumulative C(n) estimate.
