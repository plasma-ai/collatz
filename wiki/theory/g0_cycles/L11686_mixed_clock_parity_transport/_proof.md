---
name: theory/g0_cycles/L11686_mixed_clock_parity_transport/_proof
desc: "A mixed outgoing clock gives nonvanishing even trinomials and exact odd-coefficient transport with the full clock price."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g0_cycles/L11686_mixed_clock_parity_transport/_proof

***

Reduce 2^a_i C_(i+1)=3C_i+D modulo four. Since every phase numerator
is odd and 3 is invertible modulo four,

    C_i = D+2 (mod 4) when a_i=1,
    C_i = D   (mod 4) when a_i>=2.

Thus C_i+C_j-2C_k=2 modulo four. In particular it is nonzero and
its dyadic valuation is exactly one, without distinctness assumptions
on the other phases.

Apply the three source rows with coefficients 1,1,-2. Their coefficient
sum zero cancels D exactly, and division by two yields

    3N/2=C_(i+1)+2^(a_j-1)C_(j+1)-2^a_k C_(k+1).

The right side has odd coefficient sum and is odd. Its ternary
valuation is one larger than N's, so their core6 values agree. The
price is exactly the sum of the three displayed positive magnitudes.
Collecting repeated phase indices can only reduce this norm bound.
It can grow without bound when the actual clocks grow. Multiplying
by three or dividing by two removes no factor of D.

L11683 turns any strict bound for this core into ordinary exclusion.
It does not select i,j,k with a strict bound. In native variables the
same transformation keeps forcing d=D/g and the factor g; it never
turns a changed-forcing orbit into an ordinary source.

For the small-weight counterexample, take (i,j,k)=(2620,3065,3383)
or (3628,3734,3682), with zero-based indices. The outgoing letters
are (1,2,2). The resulting odd (1,2,-4) phase combinations have
indices (2621,3066,3384) and (3629,3735,3683), ternary valuations
11 and 9, and respective core/D ratios approximately 0.9556658270
and 0.5148691340. Exact integer comparisons, not those decimals,
are the evidence. No claim that coefficient four always suffices is made.

For mx+c, the zero-sum row calculation replaces 3 by m. The retained
3x-1 and 5x+1 integer cycles produce nonzero cores at least their
actual full divisors when stripped only at 2 and m. The native G=5
control retains its factor five.
