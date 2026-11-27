---
name: research/spine_potential/paid_excursion/offset_admission/block_payment
title: "Locked blocks and the unpaid original floor"
desc: "Native finite tails defeat fixed block charges even after source digits are exhausted; the full source floor remains open."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Locked blocks and the unpaid original floor

***

The [[research/spine_potential/paid_excursion/offset_admission/_index|whole-target
sketch]] still needs the original-source upper comparison. The forced-offset
subcase has an explicit arithmetic coding, but no source-paid stopping bound.
All results here have author standing only.

## The proposed arithmetic link

At a post-even block start set W=x+1=2^k V and delta=t/2^k, with t the
offset Gamma*lambda-x-1. The
[[theory/spine_potential/paid_excursion/L12971_locked_block_coordinates/_index|exact
block lock]] couples the native valuation and real branch:

    V'=(3^k V+1)/2^(k'+1),
    delta'=(3^k delta-1)/2^(k'+1),
    a=3^k delta-1=2t' in (0,1/2).

Thus the same number P=3^k(V+delta) has integer part3^k V+1 with
valuation k'+1, and fractional part a whose magnitude selects k'.
This is a real and binary constraint on the same native state. It is not
yet a bound on admission of one ordinary positive integer for all time.

For K_j=sum_(i<j)k_i and D_j=sum_(i<j)(k_(i+1)+1), the composed integer
C_j obeys

    2^D_j V_j=3^K_j V_0+C_j,
    C_j=3^K_j delta_0-2^D_j delta_j.

The interval for C_j is shorter than the spacing of its congruence class.
This gives at most one admitted value, not an exclusion. D_j includes
the current run length: D_j=s_j-s_0+k_j-k_0. It is not elapsed time.
V_0<2^D_j tests the fixed source class; V_j<2^D_j tests the current
quotient; the actual original-time cutoff is2^s_j>m.

The constant-digit identity is also insufficient for a fixed-multiplier
rationality argument. Its multiplier changes with the valuations, and the
digit1 recurrence is exactly the native block recurrence already written.
No constant-multiplier premise has been established.

## Fixed block charges fail at both time conventions

With alpha=log_2(3/2), consider

    Psi_j=log_2 V_j+alpha^(-1)log_2 a_j+kappa D_j.

[[theory/spine_potential/paid_excursion/L12974_block_precision_potential_descent/_index|The
block-precision version is refuted]] even when both V_0<2^D_j and
V_j<2^D_j hold. Its exact family has a long run L followed by two five
runs, with a=64/179 at both compared positions and increase greater
than L log_2 3-6+6kappa. The original and all terminal constraints stay
present. That family does not satisfy the actual-time cutoff.

The different
[[theory/spine_potential/paid_excursion/L12972_late_finite_offset_tails/_index|late-tail
construction]] realizes any prescribed finite list of runs at least5,
after an initial long run L=h+7, starting two steps after the original's
last binary digit. Its native original is

    m=(32*64^r-211)/179,  r=89*2^h*s,

where an exact one-bit lifting algorithm selects a positive odd s.
It retains one Gamma for the complete finite record. This shows why a
fixed amount of time since source digits are exhausted does not itself
give a small paid reserve.

[[theory/spine_potential/paid_excursion/L12973_late_block_potential_descent/_index|The
actual-time fixed-coefficient charge is refuted]] for every fixed kappa
and every fixed number of forward blocks. For b blocks after the long
run, choosing the following runs all equal to5 gives

    Psi_(j+b)-Psi_j
      > [L+5(b-1)]log_2 3-6b+6b*kappa.

The source varies with the requested finite list. Neither family is a
positive infinite survivor or a refutation of an eventual survivor-only
estimate. An unbounded history window or source-dependent coefficient
is outside these refutations. The late family need not have a small
current quotient V_j; its actual original-time assertion is distinct
from the first family's precision assertion.

## A true drift exposes the missing boundary price

For fixed original and initial block put n_j=s_j-s_0 and
Phi_j=log_2 W_j-alpha n_j.
[[theory/spine_potential/paid_excursion/L12975_block_drift_unpaid_floor/_index|Its
uniform decrease and exact endpoint formula]] are

    Phi_(j+1)-Phi_j <= log_2(82/243)<0,
    Phi_j=log_2(W_0+t_0)-j log_2 3
          +log_2(W_j/(W_j+t_j)).

The final correction is bounded between -log_2(5/4) and zero. Therefore
a finite original-paid lower floor is precisely the remaining bound
on the number of admitted blocks. The drift has not supplied that floor.
The basic integrality bound2^k_j<=W_j only gives

    k_j < log_2(W_0+t_0)+alpha n_j-j log_2 3.

It spends accumulated current height, not a fresh initial-source budget.
For the constant-five formal schedule its right side increases, so it
does not exclude even that real schedule without admission arithmetic.

The native-five comparison retains W=3x+1 and rate log_2(5/2); its
analogous local drift still holds. The negative rational five-block
control has V=-1/179, t=32/179. Extending logarithms to absolute values
also gives local decrease there without a source floor. These checks
prevent a reflection-invariant conclusion from the real phase alone.

## Finite evidence and the remaining attack

[[research/spine_potential/paid_excursion/offset_admission/evidence/_index|The
exact evidence]] retains all required formulas and computes every input.
The full simple late witness has
m=(2^1073-211)/179,1066 binary digits, a long block at time1068, and1083
checked steps. Its coefficients remain live and its terminal offset is
32/179. Its kappa=-1 increase has exponential greater than6561/4096.
Its elapsed-time Phi still has a positive terminal lower bound704, so
the missing source floor is not refuted by that witness.

The small-source block test uses all26 admissible depth10 cylinders and
their lifts below2^21, which covers every source where two complete
post-even blocks can occur. Including the named longer controls gives
53252 sources and6395 pairs. A targeted depth40 late test finds381
post-cutoff pairs and41 increases certified by rational inequalities.
These are tests of the proposed finite charge, not extra evidence for
an infinite escape theorem. The actual native-five and negative rational
controls are separate, and the original eleven paid-optimum benchmark
records and repeated-core corrections retain their existing evidence.

The failure is specific: a fixed local debit, either at valuation-derived
precision or actual elapsed time, does not pay a long block release.
Actual-time amortization repairs descent only by exposing the missing
terminal price. The full cylinder state, with C_j, both initial endpoints,
actual s_j and the same m, remains the place for a nonlocal upper estimate.
The [[theory/spine_potential/paid_excursion/L12970_quadratic_offset_residue_separation/_index|quadratic
source bound]] and the
[[theory/spine_potential/paid_excursion/L12956_native_energy_carry_supplier/_index|complete
source-energy comparison]] are still open. The former concerns the forced
class alone; the latter retains whole-L529 coverage. No new local surrogate
is adopted as either supplier.
