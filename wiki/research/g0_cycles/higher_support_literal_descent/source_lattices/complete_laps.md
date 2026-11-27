---
name: research/g0_cycles/higher_support_literal_descent/source_lattices/complete_laps
desc: "Complete-lap carries repair canonical height labels; modal coefficient obstructions can be repaired by one exchange or by actual affine locality."
tags: []
sources: []
created: 2026-10-28T00:05:24Z
updated: 2026-10-28T00:05:24Z
---

# research/g0_cycles/higher_support_literal_descent/source_lattices/complete_laps

***

The target remains L526. All results and finite examples here are
author-recorded. The
[[research/g0_cycles/higher_support_literal_descent/source_lattices/_index|source-lattice construction]]
uses full matrix F, or its weighted reduced fold. For target prefix H,
labels p_j=(j-c_j) modulo the relevant length and windows U_j,

    F*b=U, U_j=m^c_j*2^H(j-c_j).

Coefficient locality at the whole determinant is sufficient, but
[[theory/g0_cycles/L2544_finite_lap_projection_repair/_index|actual affine locality can be repaired with a positive finite-lap split]].
The distinction changes which label failures are genuine obstructions.

## Complete-lap carries and the crossing guard

At reduced counts(k,a), let rho=2^a/m^k. Changing
c_j to c_j+k*ell_j multiplies U_j by rho^(-ell_j), without changing
the target word or label. Independent row rescaling can therefore
change the sign of F^(-1)*U while keeping full literal closure.

On w=11311213, both height orders fail for the canonical carries
c_j=(j-p_j) modulo8. Complete-lap lifts repair the ascending order
p=(1,3,6,0,2,5,4,7). One certificate has

    v=22212121, c=(7,14,4,3,10,16,10,16),
    B=(63179109/520093696,133395579/65011712,
       10025127/32505856,7815447/16252928,
       15097995/4063232,56461347/507904,
       151125885/507904,3547395/15872).

All eight coefficients are positive and local at D=1631. Both
conductors are233 and both periods eight; the maximum falls from
4741/233 to4201/233. The actual carry span is13 and
max E=451249/131072<12. Thus the
[[theory/g0_cycles/L2552_crossing_bound_ordinary_descent/_index|direct crossing bound]]
is useful beyond span nine. This rational example tests the equations
and bound, not the theorem's ordinary-source hypothesis.

The finite source-only constructor keeps H unknown and fixes labels
from ascending or descending actual source heights. In a fold it uses
the weighted source heights of the reduced rows. It simultaneously
enforces positive target letters, all window equations, nonnegative
coefficients with at least min(k,4) positive entries, admission and a
rank guard. Complete-lap choices are finite for a prescribed carry
span. Their common shift may be normalized modulo k; target rotations
are excluded in the full-count branch. A timeout is inconclusive.

The crossing test is exact and can be imposed before a target is
selected. Put P_i=2^H(i), D0=2^a-m^k,
N0=sum_i m^(k-1-i)*P_i and C_p=sum_(i<p)m^(p-1-i)*P_i.
For row j let p=p_j and L_j=m^c_j*2^(a*floor((j-c_j)/k)), so
U_j=L_j*P_p. If

    W_(j,t)=sum_ell 2^(a*ell+S(j-t-ell*k))*x_(j-t-ell*k)/b,

then the exact source identity gives

    E_j*U_j=L_j*(m^p*N0/D0+C_p)-sum_t b_t*W_(j,t).

Once the finite carries are chosen, this is linear in the prefix
powers and coefficients. Multiplication by U_j>0 permits an exact
E_j<12 constraint. Same-count rational calibrations also impose an
explicit strict-maximum guard; ordinary rank is not inferred from
their fractional spacing. In a reduced fold, the smaller primitive
period supplies the rank guard.

## An extra modular mode that complete laps cannot change

For full counts, rho=1 modulo D. Set g_j=2^S(j)*m^(-j),
beta_t=m^(-t)*B_t and V_j=m^(-j)*U_j modulo D. The window equations
reduce to cyclic convolution by g, and

    V_j=2^H(p_j)*m^(-p_j) (mod D).

Complete-lap changes cannot change this vector modulo D. If the
inverse denominator part Q_D divides D, they cannot repair failed
coefficient locality R*U=0 modulo Q_D. If Q_D contains higher powers
than D, this argument gives only the lower-power invariance.

Take w=112132 and target v=121222 for m=3,b=1. Their conductors are
both295 and their maxima are3227/295 and2471/295. The source phases
are (1009,1661,2639,2053,3227,1247)/295. Its height labels are

    p_up=(0,2,4,3,5,1), p_down=(5,3,1,2,0,4).

Here F^(-1)=R/960 and Q_D=5. Modulo5, every row of R is a nonzero
multiple of (1,3,4,2,1,3). Equivalently the source polynomial has
gcd z+1 with z^6-1 over F_5. Exact coefficient locality requires

    sum_j (-1)^j*2^H(p_j)*3^(-p_j)=0 (mod5).

Across all six target rootings, the residues are (3,2,4,4,3,1) for
ascending labels and (3,2,1,4,3,4) for descending labels. None vanishes,
regardless of complete-lap choices. This is a prescribed-target
coefficient obstruction, not failure of actual conductor admission or
of every lower target on that source.

One adjacent height-label exchange repairs it. With p=(0,2,3,4,5,1),
target v=122212 and c=(18,11,17,17,5,4), the exact positive coefficients
in `evidence/assets/lifts.json` are local at D. Their maximum crossing
is6524113/2097152<12. The target has the same lower maximum2471/295.
No theorem that one exchange always suffices is claimed.

## Actual affine locality repairs the original labels

For native forcing b, exact target conductor containment at common
counts is equivalent to

    gcd(N_w, |D|/gcd(|b|,|D|)) divides N_v.

Compare the prime valuations in |D|/gcd(b*N_w,D) and
|D|/gcd(b*N_v,D). This test includes every prime power. At an ordinary
unit-forcing source its modulus is the full |D|. For v=u^d,
N_v=N_u*D/(2^a-m^k), so the same full test applies to a fold.

For the obstructed source and the original descending labels, a
positive nonlocal solution to the original target v=121222 is

    c=(7,4,7,7,10,1),
    B=(34827/163840,299/10240,1303/10240,
       15459/2560,26099/1280,22297/320),
    E=(-256/729,143/144,-31/162,-31/216,-238/243,421/256).

Its span is nine. Split atom zero with theta=20099/371488 into

    beta_0=1054167/5242880, beta_6=60297/5120,

leaving the other five atoms fixed. Since beta_0+2^(-10)*beta_6=B_0,
all windows, weighted means and corrections are unchanged. The
[[theory/g0_cycles/L2544_finite_lap_projection_repair/_index|finite-lap construction]]
gives alpha=481/256 and gamma=-327/256. Both affine coefficients
return after all six incident equations. Thus locality of individual
coefficients really was an unnecessary obstacle here.

The actual-admission constructor also closes positive retained folds
at conductor13 and primitive period five, compared with the original
period fifteen. Native five13 reaches the cycle through17. The held
complete cells for minus5/minus17, their negative conjugates, five17,
five1 and offset59 have no lower compatible same-count target; the
offset59 reduced fold has no ordinary target. In particular native
five17 to223 has positive windows and a smaller rational maximum but
conductor3 instead of1, so actual admission rejects it. These coprime
controls remain inside the comparison set.

## A sufficient positivity theorem and its exact boundary

[[theory/g0_cycles/L2553_positive_lap_rounding/_index|The positive-lap rounding theorem]]
uses a positive center t, Z=F*t and

    kappa=max_r sum_j |F^(-1)_(r,j)|*Z_j/t_r.

If eta=max(rho,1/rho)<(1+1/kappa)^2, every prescribed positive
conductor-admitted target and label permutation has a positive lifted
representation followed by a dyadic actual affine repair. It does not
produce the target or control its correction.

On the retained reduced matrix, t=(1,3,9,27,81) gives
kappa=30360485558569/5879771433747<6 and rho=256/243. All35 positive
(5,8) words with either monotone label order are constructed and
checked:70 complete returns, all conductor13 and period five.

A nonlocal test uses m=5,b=1,w=111173,v=(133)^2 and ascending labels
p=(0,2,3,4,5,1). The center (1,5,25,128,645,3251) gives
kappa=15932092369/644715300<25 and eta=16384/15625<(26/25)^2.
Rounding gives c=(-102,-163,-103,-223,-163,-218) and positive
coefficients still nonlocal at D=759. The final dyadic map has
alpha=44781/16384, gamma=-146449/16384. The target conductor is1
versus source253, and its primitive period is three versus six.
Its correction exceeds12, so period descent is essential to this test.

The eight-phase matrix fails this sufficient estimate for every center.
Put P=|F^(-1)|F. For every positive C and t,

    max_i (P*t)_i/t_i >= min_i (P*C)_i/C_i.

Choose a coordinate attaining max_i C_i/t_i; monotonicity of P proves
the inequality there. The retained exact calculation starts with
C_t=2^floor(13*t/8) and applies P sixteen times. The resulting lower
bound already violates eta<(1+1/kappa)^2. Optimizing the center cannot
repair this independent-box bound. The simultaneous carry construction
above succeeds nonetheless, so correlated choices remain available.

## Remaining ordinary input

The unresolved link is a changed admitted positive target from one
least positive ordinary source, together with positive windows and
E<12, or an admitted positive reduced-period target. Actual affine
repair removes extra matrix-locality constraints; it does not make
the full-D admission congruence nonvanishing. The
[[research/g0_cycles/higher_support_literal_descent/source_lattices/conductor_scope|scope of conductor certificates]]
does not turn this missing construction into an impossibility theorem.
The complete supplier still has whole-L526 strength by leastness and
vacuity. Its existence is neither proved nor refuted here.

The [[research/g0_cycles/higher_support_literal_descent/source_lattices/evidence/_index|exact replay inputs and source-only discovery program]]
retain every displayed repair and its literal closure. The bounded
potential parametrization is already available in
[[research/g0_cycles/higher_support_literal_descent/source_filters/potentials|the potential construction]];
re-enumerating its prefix edits is not a new selection theorem.
