---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/sparse_boundaries
title: "Sparse positive transport through coupled exits"
desc: "Exact mixed-return coverage, injective shadow boundaries, a bounded positive prefix and the remaining source-labelled tail estimate."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:39:05Z
---

# Sparse positive transport through coupled exits

***

The target is convergence of every positive integer. The construction keeps a
positive mass on each ordinary integer source, transports exact symbolic
families through actual bursts, and keeps all mergers. The main remaining
obligation is a bound on the positive residual occupation after these
transports. All results on this page are author-recorded.

## The argument and its open links

Use the exact quotient and weight of
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150's positive source reduction]]:
$Q(j,v)=\pi(\operatorname{oddpart}(3^jv-1))$ and
$a(j,v)=2^{-j}v^{-2}$, killing $(1,1)$. Write $L$ for positive
pushforward and $w_N=\sum_{t<N}L^ta$.

1. A sourcewise original-rank decrease or actual merger with a smaller
   canonical source supports proper-rank induction. If produced for every
   source, unrestricted such certificates are equivalent to convergence.
   A specified logarithmic cost supplier is sufficient; its converse is open.
2. [[theory/models_computation/sparse_transport/L5184_mixed_translation_returns/_index|L5184 supplies exact D/P returns, an E merger and bounded-large-count costs]].
   Its original is $n=N_0+3\cdot2^{59}l$, its original rank $R=n+1$,
   and its unchanged companion $m=(3n+11)/4$.
   [[theory/models_computation/sparse_transport/L5185_mixed_group_descent_limits/_index|L5185 forces descent on long small-group strings but excludes a fixed large-group cutoff]].
   **Open:** selection of a paying continuation at every complementary exit.
   The alternative [[theory/models_computation/sparse_transport/L5193_progression_source_transfer/_index|L5193 source transfer]]
   reduces the full target to one fixed boundary progression without a
   separate admission estimate for sources outside this family.
3. [[theory/models_computation/sparse_transport/L5187_cycle_head_saturation/_index|L5187 exhausts one natural incoming-head repair at climbing exits]].
   Every head from that grammar is an already visited state above the original
   rank. The six extra-burst failures are complete finite searches, not a
   theorem that every transient repair fails.
4. [[theory/models_computation/sparse_transport/L5188_injective_shadow_boundary/_index|L5188 carries a different exit through an arbitrary negative-five shadow]].
   It retains the ternary residue, reconstructs the positive original, and
   makes the boundary map injective.
5. [[theory/models_computation/sparse_transport/L5189_positive_stopped_boundary_transport/_index|L5189 bounds the entire positive stopped prefix, including all mergers]].
   The full occupation of this subfamily is
   $P_\infty+\sum_{t\ge0}L^tb_0$. **Open:** prove a suitable positive
   occupation bound for this explicit $b_0$. The restart $b_0\le Ca$ is
   false for every finite $C$; injectivity alone supplies no tail estimate.
6. [[theory/models_computation/sparse_transport/L5190_shadow_to_climb_transport/_index|L5190 preserves a second arbitrary climb after the shadow]].
   [[theory/models_computation/sparse_transport/L5194_exact_tail_payment/_index|L5194 completes the binary and ternary normalization]]
   and certifies four whole paying progressions. Its complementary classes
   still lack a positive occupation estimate.
   [[theory/models_computation/sparse_transport/L5196_fixed_burst_arithmetic_budget/_index|L5196 constrains any fixed number of actual subsequent bursts]],
   but gives no uniform estimate when that number grows with source height.
7. **Open at the full target:** obtain $\|w_N\|_2^2=o(N)$, or
   $\sum_{t\ge0}L^ta\in c_0$, over every source. The persistent diagonal
   then excludes each nonterminating positive integer. The criteria are
   equivalent to the target; that equivalence is not an estimate.

The exact diagonal is never discarded:

$$ \|w_N\|_2^2\ge\sum_y a(y)^2\min(N,\tau(y)). $$

Any one surviving source contributes linearly. Signed comparison costs,
a finite catalogue, or a bound on a stopped prefix cannot remove it.

## The coupled boundary to continue

For $p,q\ge1$, $r\in\{1,2,3\}$, write the full source word through
$DP^p$ as $(3^a n+B)/2^L$, with $a=44+7p$, $L=67+11p$.
The exact family is

$$
u\equiv(B+5\cdot2^L)2^{-(L+3q+r)}\pmod {3^{a+1}},
\quad z=2^{3q+r}u-5,\quad n=(2^Lz-B)/3^a\ge N_0,
$$

with $u$ positive odd. At the actual boundary,

$$ X=2^r3^{2q}u-5,\quad Y=2^{q+r}3^q u+1,
\quad X+5=(3/2)^q(Y-1). $$

The original clocks are $L+3q,L-2+2q$ literally and
$19+2p+q,13+2p+q$ in Q. All future comparisons must keep this
$n$, $R$ and $m$; choosing a successful different lift cannot pay the
current source. L5188 gives all three next-burst formulas.
The $r=2$ branch can have $X=2^K v-1$ for any $K\ge4$, subject
to L5190's full congruence. The exact normalization and endpoint payment
criterion are in L5194. The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/phase_transport|phase transport continuation]]
keeps the unchanged original through adaptive blocks and identifies the
remaining growing-burst compatibility input. One-block contraction and
three-block payment have actual counterexamples; a longer-block supplier
and its finite base remain open.

## Exact limits of auxiliary replacements

The D/P grammar's binary realization reaches every final odd binary
residue at any fixed depth. Its values have step $3^{a+37}2^K$,
so this is not all-positive-integer realization. Nevertheless termination
on any one nonempty fixed finite-congruence progression is C-equivalent
by L5193's ancestor construction. This does not extend to an infinite
intersection of changing congruences or an arbitrary sparse subset.

[[theory/models_computation/sparse_transport/L5186_full_real_tail_interval/_index|L5186 proves the real-tail interval has full fractional projection]].
The scalar tail and carry identity cannot supply a proper forbidden
arc. This leaves joint arithmetic conditions available; it does not
exclude every approximation method.
For adjacent groups $p,q\ge14$, the middle $u$ retains
$3^{7p}\mid u$ and

$$
u\equiv[2^{14+11q}\,4619\,3^{-7q}-152597]6561^{-1}
 \pmod {2^{27+11q}}.
$$

Six exact adjacent CRT tests are compatible with positive originals.
They do not supply a simultaneous all-prefix lower bound on the
original residue or on total cost.
[[theory/models_computation/sparse_transport/L5197_adjacent_return_count_budget/_index|L5197 gives a fixed-dimensional adjacent-count inequality]]
on the actual integer inputs, with ineffective constants and no descent
conclusion.

A synchronous affine pair chart $B=3^\delta A+\kappa$ has transition

$$
\delta'=\delta+f-e,\qquad
\kappa'=(3^f\kappa+f-3^{\delta'}e)/2,
$$

where $e,f$ are the two parity bits and $f\equiv e+\kappa\pmod2$.
Starting at $(0,6)$ with the source odd, the exact binary-class
calculation through 18 steps leaves 4451 unresolved affine states and
class-merger mass $10875/131072$. This describes classes, not extinction
of integer atoms. A proposed two-state antiphase class is false:
$(A,B)=(2,3)$ gives $(1,5)$ and affine chart $(1,2)$ after one step.
Adding the numerical source back to the automaton restores the original
pointwise arithmetic obligation.

Likewise, a uniform mass bound $C2^{-\epsilon K}$ on every depth-$K$
cylinder is impossible for this source: each nested cylinder containing
a fixed positive integer has at least that integer's fixed mass.
This excludes that particular averaging shortcut, not source-dependent
transport.

## Other actual payments

[[theory/models_computation/sparse_transport/L5191_low_center_terminal_mergers/_index|L5191 supplies a literal terminal merger outside the high-center chart]],
with the original half-rank companion and logarithmic costs on its
stated classes. [[theory/models_computation/sparse_transport/L5192_source_progression_certificates/_index|L5192 supplies three whole progressions with the prescribed companion before own descent]].
Those results refute broad failure criteria based only on a deep chart
excursion or one companion's eventual small suffix. They do not imply
that every companion recovers.

If an odd matched pair is written $x=2^dz+e$, one accelerated odd step
with valuations $g=v_2(3z+1)$ and $g'=v_2(3x+1)$ gives
$d'=d+g-g'$ and $e'=(3e+1-2^d)/2^{g'}$.
The sign is preserved when $d\le0,e>0$ or $d\ge0,e<0$.
A numerical merger means $e=(1-2^d)z$, not necessarily $e=0$.
These identities describe possible transitions without forcing entry
to any quadrant. For the prescribed $m$, the natural initial chart
at $T(n),m$ is $d=-1,e=5/2$; the half-rank companion instead has
$e=-1/2$. They cannot be interchanged.

## Controls and standing

The native burst cycles are $[5]$ and $[17,41]$ for 3x-1, and
$[13]$ and $[17,27]$ for 5x+1. A unit source on a length-$d$ cycle
has occupation energy at least $N^2/d$; on an infinite ray it has
energy $N$. Both controls are reproduced by the
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/exits/_index|exact exit evidence]].
P shadows the negative cycle through -17, and OOE shadows the one
through -5. Positive 3x+1 originals have nonzero positive fuel, whereas
the exact negative shadow has zero fuel. This distinguishes the finite
shadow formulas; it does not prove that all changing positive shadows
terminate. No density, Haar measure or free symbolic sequence replaces
the original positive atom.

The mathematical consequence is a complete sparse boundary transfer
and a positive prefix estimate on an unbounded family. The boundary
mass is still uncontrolled thereafter. The full target remains open.
