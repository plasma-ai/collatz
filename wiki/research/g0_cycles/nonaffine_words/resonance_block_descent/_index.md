---
name: research/g0_cycles/nonaffine_words/resonance_block_descent
desc: "Full-conductor block descent repairs an unbounded native lag obstruction; nonlocal source-word selection remains open for ordinary cycles."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:58:56Z
---

# research/g0_cycles/nonaffine_words/resonance_block_descent

[[research/g0_cycles/nonaffine_words/_index|..]]

[[research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/_index|evidence/]]: Exact replay of local prime powers, resonant families, block transformations, native word repairs and bounded selection probes.

[[research/g0_cycles/nonaffine_words/resonance_block_descent/selection_tests|selection_tests]]: Exact half-channel, spectral, reset and pair tests, including unequal-block failures and their source-dependent repairs.

***

The [[research/g0_cycles/nonaffine_words/residue_lag_transport/_index|ordinary-source descent sketch]]
needs a useful transform of an entire least ordinary countercycle. A
two-level lag is one conditional consumer. The
[[theory/g0_cycles/L11656_unbounded_resonant_lag_failure/_index|resonant family]]
rejects every such lag even though its normalized minimum is unbounded.
The [[theory/g0_cycles/L11657_five_block_conductor_descent/_index|five-block rule]]
repairs every member of that family, preserving the full conductor in both
directions and lowering the original rank. It still lacks ordinary source
coverage. All new results here are author-recorded, tier 0.

## Literal source and rank

For a positive exponent word w=(e_j) of length K and sum A, write S_j for
its extended prefix sums and

    D=2^A-3^K,
    C(w)=sum_(j=0)^(K-1) 3^(K-1-j)2^S_j.

At positive odd forcing d, the positive integer orbit exists exactly when
D>0 and q(w)=D/gcd(D,C(w)) divides d. The fixed point is dC(w)/D, and
every rotated phase and literal edge must also hold. Ordinary means d=1;
a native example uses d=q(w) and need not supply any ordinary example.

Fix the least hypothetical nontrivial ordinary source by the original
lexicographic rank (primitive odd period K, maximum M). Repetition does
not lower this rank. A smaller seed is not a smaller cycle. Closure,
avoidance of 1 and a lower actual rank are separate requirements.

If there is an actual equal-count half w=uv, with K=2t, A=2R and both
half clocks R, ordinary admission is equivalent to both

    2^R-3^t divides C(u)+C(v),
    2^R+3^t divides C(u)-C(v).

The two odd factors are coprime; all their prime powers matter. Even-even
totals do not by themselves provide such a cut. Sources without an actual
cut, including coprime original counts, need a separate construction.

## What the conditional mechanisms establish

1. The [[theory/g0_cycles/L11654_prime_power_lag_admission/_index|prime-power lag criterion]]
   reduces all phase conditions at a ramified prime to one actual source
   residue. Resonance gives automatic admission only with its full-power
   and period-divisibility guards. It does not supply an eligible clock.
2. The [[theory/g0_cycles/L11655_corank_one_admission_image/_index|corank-one image theorem]]
   identifies the phase image with the target-admission hyperplane. A
   constructive selection within that image remains possible; the identity
   alone does not select a new target. Extra characters do not solve shorter
   word membership, as the
   [[theory/g0_cycles/L11661_twisted_roots_do_not_force_fold/_index|twisted-root counterexample]]
   shows even when both counts are divisible by the character order.
3. For any positive u, write u[s] for addition of s to its last exponent.
   The rule u[0]^4 u[4] to u[0]^2 u[2] u[1]^2 has explicit convex forward
   rows and signed inverse rows. Both native conductors are
   D/gcd(D,5C(u)); both primitive periods are 5|u|; the target has strictly
   inner extrema. This is an actual full-conductor transformation, including
   when the input forcing happens to be 1.
4. Equal counts of unequal blocks do not suffice for that rule: admission
   and rank each have small explicit counterexamples. Adaptive selection
   among all 70 nonnegative offset vectors repairs these small examples but
   fails on the [[theory/g0_cycles/L11658_guarded_offset_failure_and_repair/_index|native modulus-83 source]].
   Changing one internal block word repairs that source at the same full
   conductor and lowers its original rank. At the displayed alignment, the changed positions span more than
   half the original period, outside the single-interval obstruction.
5. [[theory/g0_cycles/L11659_balanced_positive_tap_exclusion/_index|Positive constant zero-carry taps]]
   cannot transport a balanced primitive word nontrivially. Allowing arbitrary
   numerical resets instead gives exactly the
   [[theory/g0_cycles/L11660_dyadic_convex_reset_values/_index|interior congruence class]],
   whose value graph still needs a return argument. Neither is a prohibition
   on every non-affine operation.

## Ordinary limitation and the next construction

The equal-word template itself does not provide a new ordinary grammar.
Its weaker target changes only an interval of length 2h+1, at most
floor(5h/2) for h>=2. The unconditional algebraic criterion of
[[theory/g0_cycles/L2823_ordinary_transfer_isolation/_index|ordinary local transfer isolation]]
rules out such an ordinary pair whenever
D>2^(A-K)3^floor(K/2). Its ordinary-cycle corollary uses its explicitly
stated logarithmic hypothesis; that input is not rederived here. Under that
hypothesis this source template is already excluded from nontrivial ordinary
cycles. Repeating the ordinary word (2) five times and adding the defect
loses ordinary admission: (2,2,2,2,6) has native conductor 16141.

The remaining construction is therefore a source-dependent, nonlocal choice
of actual positive block words. A successful rule must realize the required
carry residues at every prime power of the ordinary determinant, retain
positivity and literal unit forcing, and force nontrivial original-rank
descent. In the equal-half branch it must consume both full cancellations;
in the complementary branch it must not assume a half or proportional count
fold. The modulus-83 witness gives an executed native test of changing a
block word after solving the carry congruence, not a proof of that rule.

The height-unrestricted pair selector
oddpart(abs(2^r X_i+s X_j)), s in {1,-1}, remains another open supplier.
Two resonant native sources have exact useful returns. The larger tested
source has unclassified trajectories at its finite cap. No pair seed enters
the selected five-block target directly in three complete all-exponent tests;
this leaves eventual returns and other target cycles open.

The joint least-source supplier would imply the ordinary no-cycle statement
by descent. Conversely, that statement makes the least-source domain empty.
It is not established as a strictly weaker keystone. The
[[research/g0_cycles/nonaffine_words/resonance_block_descent/selection_tests|tests and repairs]]
record the exact failure points, and the
[[research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/_index|replay contract]]
retains the complete inputs. No finite native bank replaces ordinary coverage.

## Controls

The positive 3x-1 cycles through 5 and 17, positive 5x+1 cycles through
13 and 17, negative unit cycles, changed-forcing ordinary cycles and the
rational conductor 13*186793 remain controls. None has the five-block source
template at its original primitive period. Multiplier five also breaks the
bidirectional conductor calculation: u=(3) gives determinant 521163, source
carry gcd 1 and target carry gcd 9. Thus the calculation uses the multiplier
3, and its stated hypotheses do not exclude these cycles unchanged.

The failed inverse substitution and denominator-7/3/139 projections remain
in the [[research/g0_cycles/primitive_parity_bridge/phase_gap_closure|earlier fixed-point controls]].
Those failures and bounded pair obstructions retain their own scopes.
