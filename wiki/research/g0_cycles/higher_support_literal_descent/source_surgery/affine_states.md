---
name: research/g0_cycles/higher_support_literal_descent/source_surgery/affine_states
desc: "All-prime transport and phase-dependent certification expose the exact difference between arithmetic reach and target selection."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/higher_support_literal_descent/source_surgery/affine_states

***

[[theory/g0_cycles/L2568_all_prime_cyclic_transport/_index|The cyclic-order identity]]
replaces a factorwise away-from-2K test by the exact mass-row equation. Its
counterexample at 5|K shows why that omitted prime cannot be discarded:
(1,1,4,3,2) to (1,1,1,1,7) has signed mass c=(-128,124,-65,173,-64)/40,
yet conductor grows from 361 to 1805. Integer phase coefficients also do
not mean multiples of the forcing: 3x+5 has phases 19,31,49.

The mechanical minimax is already
[[theory/g0_cycles/L2549_balanced_word_minimax/_index|L2549]], and its
conductor is already [[theory/g0_cycles/L2551_balanced_word_conductor/_index|L2551]]. Neither chooses an admitted ordinary target
from a nonmechanical source. No exhaustion theorem partitions all possible
certificates into uniform, coefficient-local and accidental-value classes.
Finite scarcity within those classes proves no ordinary no-selector theorem.

For one common H=cx+d across equal-count source blocks V,W and target
blocks Q,R, let D_V=2^a_V-3^k_V and define other block determinants similarly.
Writing N for their affine carry constants, the boundary equations give

    Z=N_V D_W-N_W D_V,
    c=(N_Q D_W-N_R D_V)/Z,
    d=(N_V N_R-N_W N_Q)/Z.

The source boundary difference is Z/(2^A-3^K). Thus a common H must cancel
additional actual source-gap factors, not just the cycle conductor. A
bounded dyadic slope n/2^e with 0<|n|<186793 and a localized intercept cannot
remove that prime from the retained source: multiplying a reduced source
phase by such a slope leaves a nonzero residue at the prime. The stronger
[[theory/g0_cycles/L2573_retained_two_block_affine_obstruction/_index|complete
two-block exclusion]] removes that slope cap and covers every lower
conductor-13 target and both slope signs. The centered special case
H=c(x+1)-1 and partitions with more blocks are included.

[[theory/g0_cycles/L2569_periodic_affine_phase_certificates/_index|Per-phase affine
maps]] repair the class restriction and supply explicit four-phase closed
cancellation to both the primitive fifteen-cycle and a five-cycle. Their
initial intercept still needs the selected target. Indeed every prescribed
same-count conductor-divisor target has such a certificate; arithmetic reach
alone cannot be its own selection proof.

Trying to use just the fifteen coefficient states of the first certificate
as a reusable grammar gives exactly its fifteen original edges and no extra
edge, even when all positive exponents are allowed. To verify completeness,
for every ordered state pair solve

    2^e=(3d_i+1-c_i)/d_j,   2^a=2^e c_j/c_i.

All its intercepts and slopes are nonzero, so these ratios exhaust possible
edges. The finite state pool does not extend source coverage. A new state
generator with a closing and rank argument remains necessary for that repair.

Complementing every binary source bit genuinely closes a rational target
with odd count A-K. It gives the desired smaller count on a hypothetical
ordinary nontrivial source but fails native admission on the declared tests:
the retained and eight-source complementary conductors are 16757533 and
7949. The same operation on minus5/minus17 gives wrong-sign targets of
conductors 5/1967; their negative conjugates have positive but noninteger
complements. The 5x+1 controls give negative conductor-71 complements;
the offset-59 six/eleven and offset-31 controls give conductors 943,
139295293 and 8211461. The evidence checks their literal returns.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/paired_parity_conductors/_index|paired-parity
route]] already carries the complementary integer-transfer gap. A
nonconstant periodic affine coefficient family does not close that gap:
its slope holonomy forces equal full counts. On the retained complement the
slope multiplier is 3^(-6); the intercept defect is (1-3^(-6))x_0. Agreement
at the one source fixed point does not make the coefficient maps periodic.

Likewise a common odd exponent prefix of total S forces a nonzero difference
divisible by 2^(S+1) in Z_(2). On integer phases this bounds S by
floor(log2|difference|)-1; on a q-grid the difference must first be scaled by
q. The rational pair 1 and 165/101 shares (2,2) with difference 64/101.
The end of one shared prefix does not imply that no later source-conditioned
constraint can be used. The [[theory/g0_cycles/L2572_native_cyclic_edit_support/_index|cyclic
support bound]] retains the integer spacing exactly where it is available.
