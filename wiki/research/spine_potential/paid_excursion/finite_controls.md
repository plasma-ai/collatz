---
name: research/spine_potential/paid_excursion/finite_controls
desc: "Exact finite optima, selected incoming masses, repeated odd cores, and native sign and multiplier controls."
tags: []
sources: []
created: 2026-10-28T02:25:59Z
updated: 2026-10-28T02:25:59Z
---

# research/spine_potential/paid_excursion/finite_controls

***

All tests here are finite. They support or refute the stated intermediate
claims and do not settle the [[research/spine_potential/paid_excursion/_index|asymptotic upper bound]].
The [[research/spine_potential/paid_excursion/evidence/_index|evidence entry point]] reconstructs every
orbit and uses rational or integer decisions.

## Eleven finite maxima and the unrestricted phase construction

For U={u<=H:u=0 mod 4,u<sigma}, put R_u=lambda_u/(u+1),
M=max_U R_u and g_u=M/R_u>=1. Then

    (lambda_u/lambda_(u-4))*(g_u/g_(u-4))=(u+1)/(u-3).

When the selected states are distinct, choose 2^K separating their
residues and give their disjoint indicators the nonnegative values
log(g_u). This realizes the finite potential, with original value
log(g_0)=log M. Conversely summing the four-step inequalities and
using nonnegative terminal potential forces an original value at least
log R_u for each u. The endpoint selecting a maximum supplies the
ordered-prefix dual, so the unrestricted finite optimum is exactly log M.
This construction chooses its price from the unknown maximum; it is not
an upper certificate. No structured representation is inferred.

The retained eleven inputs are m=27 and 31 at H=22,55,100;
m=63728127 at H=100,375,800; m=2^22-1 at H=21; and
m=2^55-1 at H=54. Exact M and the maximizing endpoint are retained
in evidence/assets/inputs.json and recomputed. For m=27 the maximizing
endpoint is u=44 at H=55,100, with
M=205891132094649/87960930222080. For m=31 the corresponding
endpoint is u=36 with M=7625597484987/2542620639232.

For fixed m=27,H=55, increasing the separating conductor leaves the
source value log M>0 unchanged while the normalized squared L2 norm of
these disjoint indicators is sum(log(g_u)^2)/2^K. Doubling the
conductor halves that energy. Restoring the source atom fixes evaluation
but does not make its log M payment small.

## Original selected mass

The selected-cut test follows m=17,...,32 at H=22,55,65,100.
Let p_H be fair survival probability and C_N the actual surviving count
(N=16). Each selected original has a specified cut q and incoming fair
conditional survival probability; mu0 is the sum of these actual incoming
probabilities, not N*p_H. The killed conditional-survival martingale
telescopes separately at each selected source and retains its terminal
survival indicator. Its exact correction is

    C_N-mu0=(N*p_H-mu0)+(C_N-N*p_H).

The replay retains every selected (m,q,incoming probability), both sums
of increments and each terminal. It verifies the equality with exact
fractions. No source reset, deletion of the zero-mode correction or
replacement of selected mu0 by the unselected average is allowed.

## Actual repeated cores and source-price tests

The odd core of x_u+1 repeats on m=27: core 21 occurs at
(u,x_u,v2(x_u+1))=(1,41,1) and (26,167,3); core 63 occurs at
u=2 and 27. These are distinct states of the same original. The finite
scans find no repeats in one phase modulo four within their declared
scope; that observation is not a uniqueness theorem.

The open source-linear inequality [[theory/spine_potential/paid_excursion/L8989_linear_original_source_price/_index|L8989]] survives all
live prefixes for m=1,...,2000000 (6,967,400 live pairs), and for the
45,537 structured inputs retained explicitly in evidence/assets/
structured_sources.txt (5,382,361 live pairs). None reaches cap 2000.
The latter are a fixed input set selected to include long excursions,
not a random sample or density assertion. All original and least-source
admission equations, all sixteen four-step cylinders, and the full carry
recurrence are also tested on the eleven examples, the repeated-110
family and eight explicit additional inputs. The smaller height price
[[theory/spine_potential/paid_excursion/L8992_two_thirds_source_height_price/_index|L8992 is refuted]] by an actual positive original.

## Native controls and other incomplete routes

The negative shortcut-three cycles based at -5 and -17 have periods
3 and 11 and respectively 2 and 7 odd inputs; their period coefficients
exceed one. Their least residues acquire high bits indefinitely, so a
positive original's eventual stabilization cannot be reflected to them.
For positive 3x-1, the shift x+1 gives odd carry update 3E-2Q;
the nonnegative native-three carry law is lost. Its source-linear bound
fails at aligned (m,u)=(5,164),(17,1372), and its K_(2/3) bound
fails at (5,152). Native five uses x+1/3, or integer shift 3x+1.
Its source-linear bound fails at (7,12),(9,12), with coefficient
1953125/4096. The original-source exponent comparison in
[[theory/spine_potential/paid_excursion/L8987_necessary_original_three_exponent/_index|L8987]] gives an additional native-five failure.
These are finite exact controls, not a proof of five-map divergence.

For the general native odd map (A*x+c)/2, set h=c/(A-2).
The exact two-place identity is

    (x_u+h)/lambda_u=m+h+h*sum_(v<u,x_v even) 1/lambda_v.

Its binary limit gives the sum -(m+h)/h whenever interpreted from
the literal integer prefix remainders. For five that target is -(3m+1),
not -(m+1). Real convergence is not implied by a finite test, and no
theorem identifies these real and binary values. The identity is not a
completed rigidity argument.

A separate backward-amplification sketch would require an upper count of
bad originals with exponent below its available ancestor-growth exponent.
A density-zero assertion alone cannot contradict a sublinear polynomial
lower count. L6000 counts states in one distinct trajectory, not all
branching ancestors, so it supplies no such upper count. That missing
arithmetic input is unknown here; no external backward exponent is used
as an unexamined premise.
