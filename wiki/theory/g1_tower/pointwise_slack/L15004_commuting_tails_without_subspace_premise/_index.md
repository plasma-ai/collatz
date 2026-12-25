---
name: theory/g1_tower/pointwise_slack/L15004_commuting_tails_without_subspace_premise
desc: |
  The commuting-tail exclusion of L8872 holds without its
  Subspace Theorem premise, and already when clocks of at least 74
  recur; 74 is sharp. An infinite commuting tail has a constant
  bank, at most 13, and only 33 exponent pairs can occur on it. It
  gives no bound on noncommuting joins and does not reach L3797.
tags: []
sources: []
id: L15004
statement: |
  Consider an infinite path of positive integers m_0,m_1,... with
  2^K_i m_(i+1)=3^D_i m_i+C_i, banks m_i and tolls C_i prime to
  six, integers D_i,K_i>=2 and log2 C_i<=.951K_i. Put
  R_i=3^D_i-2^K_i. If K_i>=74 for infinitely many i, in
  particular if K_i tends to infinity, then no tail i>=t has all
  pairs (R_i,C_i) proportional; equivalently, the edge maps
  x->(3^D_i x+C_i)/2^K_i do not commute pairwise on any tail.
  The least integer threshold is 74. With 73 in its place, the
  path with every m_i=1, D_i=46, K_i=73 and C_i=2^73-3^46
  satisfies the hypotheses and commutes.
  More precisely, take one or more consecutive edges, finitely or
  infinitely many, with C_i/R_i=P/Q, in lowest terms with Q>0, and
  let b be their first bank. Every prefix obeys
  2^B(Qm+P)=3^E(Qb+P), where m is its last bank and B and E are
  its sums of K_i and D_i. If
  Qb+P!=0, then B<=v2(Qb+P)-1 for every prefix, so the number of
  edges is finite. If Qb+P=0, then all banks equal b, b is one of
  1,5,7,11,13, every edge has C_i=(2^K_i-3^D_i)b>0, and (D_i,K_i)
  is one of the exactly 33 pairs D,K>=2 with 3^D<2^K and
  (2^K-3^D)^1000<=2^(951K); the largest K among them is 73, at
  (46,73). [map: shortcut T normalized path]
status: proved
tier: 0
depends_on: [L328]
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T11:12:54Z
---

# theory/g1_tower/pointwise_slack/L15004_commuting_tails_without_subspace_premise

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L15004_commuting_tails_without_subspace_premise/_proof|_proof]]: A common ratio C/R gives a prefix identity. A nonzero source
term caps the total clock by its 2-adic valuation. A zero source
term makes every edge a self-loop; the effective measure of
log2 3 gives K<3171 there, and an exact enumeration of the
remaining clocks leaves 33 exponent pairs.

[[theory/g1_tower/pointwise_slack/L15004_commuting_tails_without_subspace_premise/evidence/_index|evidence/]]: Certify the self-loop cutoff 3171 exactly, enumerate every
self-loop below it with its admissible banks, and search commuting
continuations from explicit sources against the valuation bound.

***

**On the positive floor path model, an eventually commuting tail
has all clocks at most 73 and a constant bank at most 13; the proof
uses an effective measure of $\log_2 3$ and not the Subspace
Theorem.**

## Statement

Take an infinite path of positive integers with
$$
2^{K_i}m_{i+1}=3^{D_i}m_i+C_i ,
$$
banks $m_i$ and tolls $C_i$ prime to six, integers
$D_i,K_i\ge2$ and $\log_2C_i\le .951K_i$. Put
$R_i=3^{D_i}-2^{K_i}$. If $K_i\ge74$ for infinitely many $i$,
in particular if $K_i\to\infty$, then on no tail $i\ge t$ are all
the pairs $(R_i,C_i)$ proportional. Equivalently, the edge maps
$x\mapsto(3^{D_i}x+C_i)/2^{K_i}$ do not commute pairwise on any
tail. The least integer threshold is $74$. With $73$ in its
place, the path with every $m_i=1$, $D_i=46$, $K_i=73$ and
$C_i=2^{73}-3^{46}$ satisfies the hypotheses and commutes.

More precisely, take one or more consecutive edges, finitely or
infinitely many, with $C_i/R_i=P/Q$, in lowest terms with $Q>0$, and
let $b$ be their first bank. A prefix with last bank $m$ and sums
$B=\sum K_i$, $E=\sum D_i$ satisfies
$$
2^B(Qm+P)=3^E(Qb+P).
$$

- If $Qb+P\neq0$, then $B\le v_2(Qb+P)-1$ on every prefix, so the
  number of edges is finite.

- If $Qb+P=0$, then all banks equal $b$, $b\in\{1,5,7,11,13\}$,
  every edge has $C_i=(2^{K_i}-3^{D_i})b>0$, and $(D_i,K_i)$ is one
  of the exactly 33 pairs with $D,K\ge2$, $3^D<2^K$ and
  $(2^K-3^D)^{1000}\le2^{951K}$. The largest $K$ among them is $73$,
  at $(46,73)$.

## What it says

The conclusion of
[[theory/g1_tower/pointwise_slack/L8872_commuting_tail_obstruction/_index|L8872]],
which excludes commuting tails when $K_i\to\infty$, holds without
the premise that L8872 takes from
[[theory/g1_tower/pointwise_slack/L8863_fixed_length_clock_threshold/_index|L8863]],
the rational specialization of a published form of the Subspace
Theorem. That premise enters L8872 only on the constant-bank branch,
through L8863 at one edge. Here that branch is a self-loop
$C=(2^K-3^D)b$ with $C\le2^{.951K}$, so
$3^D/2^K\ge1-2^{-.049K}$. The effective measure of L328 forbids this
once $K\ge3171$, at every bank, and an exact enumeration of
$2\le K\le3170$ leaves the 33 pairs.

The infinite commuting tails are therefore known completely. They
are the paths whose bank is constant from some point on. At bank
one all 33 pairs can occur, at bank five six of them, at bank
seven four, and at banks eleven and thirteen only $(5,8)$. The lists
are in the [proof](_proof.md), Section 6.

The hypothesis on the clocks is weaker than $K_i\to\infty$: clocks of
at least $74$ infinitely often suffice. The nonzero branch needs no
hypothesis on the clocks at all.

The removed premise is a published theorem, not a conjecture. The
gain is that every constant is explicit.

## What it does not give

It bounds no noncommuting joins: their number, cost and spacing in a
general path are not controlled, and the path exclusion L3797 is
not reached. The valuation bound $v_2(Qb+P)-1$ depends on the
source and on the ratio $P/Q$; it is not uniform.

Only one-edge cycles are bounded here. For cycles of several edges
through a fixed bank,
[[theory/g1_tower/L3802_fixed_length_floor_cycle_bound/_index|L3802]]
bounds the total clock at each fixed length, with an ineffective
constant that depends on the length, and
[[theory/g1_tower/L3803_uniform_floor_return_price/_index|L3803]]
bounds the minimum clock by an explicit quantity that grows with the
total ternary clock. A bound on the minimum clock uniform in the
length, the obligation behind
[[theory/g1_tower/pointwise_slack/L8851_fixed_bank_cycle_ladder/_index|L8851]],
remains open.

L8863 itself, at one edge with distinct banks and at every larger
length, still rests on its published premise; only its use on the
self-loops of L8872 is replaced here.

## What was on file and what is new

L8872 proves the exclusion for $K_i\to\infty$ conditional on the
premise of L8863, and its proof of the nonzero branch is the argument
of Section 3 of the proof here.

Two results on file bound the constant-bank branch. L3802 at $r=1$
gives $(49/1000-\varepsilon)K+\log_2b\le C_\varepsilon$ for every
one-edge floor cycle. It is uniform in the bank, but its constant
comes from another theorem of the same published paper and has no
known value. L3803 at $r=1$ gives, from L328, the bound of Section 4
of the proof with $720/\ln2$ in place of $720$, hence $K<3183$. No page on
file applies either result to commuting tails: L8872 excludes the
branch by L8863, conditional on its premise.

The enumeration of one-edge floor cycles is on file over a longer
range. The [[theory/g1_tower/L3802_fixed_length_floor_cycle_bound/_proof|proof page of L3802]]
reports that its
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/evidence/_index|evidence program]]
exhausts them for $K\le4096$ at banks one, five and seven, finds 36, 6
and 4 cases, and displays $(46,73)$ at bank one as the case with the
largest $\min(D,K)$. There $D=1$ is allowed. The 33 pairs here are the
36 without $(1,2)$, $(1,3)$ and $(1,4)$. That page calls the counts
finite enumeration results, not global bounds.

New here are the combination of the valuation argument with an
effective bound for the constant-bank branch; the resulting proof
that the enumeration is complete at every clock and every bank, with
$b\le13$; and the sharp clock hypothesis $74$.

**The search behind "new".** On 2026-12-24 the ledger, theory and
research pages and the library cards were searched for L8872, L8863,
L3802, L3803, commuting tail, eventually commut, common fixed point,
self-loop, one-edge, floor cycle, constant bank, constant-bank,
fixed-pair, "46,73", "41,65", "(5,8,13)", "2^73", Qb+P, 3183 and
3432. The closest hits were the cards and proof pages of L8872,
L8863, L3802 and L3803, the endpoint-direction pages with their
evidence, and the pointwise-slack research pages.

Other hits use the same loops, or bound floor cycles from an open
premise; none lists the loops at every clock.
[[theory/g1_tower/pointwise_slack/L8844_small_cutoff_segments/_index|L8844]]
is refuted by the loop $(41,65)$ at bank one. The proof pages of
[[theory/g1_tower/L3799_primitive_direction_transport/_proof|L3799]]
and
[[theory/g1_tower/L3800_prefix_content_convergent_cover/_proof|L3800]]
use the loop $(5,8)$ at bank one as a control, and L3800 also uses
$(46,73)$.
[[theory/g1_tower/pointwise_slack/L8865_uniform_threshold_consumers/_index|L8865]]
excludes every floor cycle at its joint cutoffs, at every bank and
length, conditional on the inequality of the open
[[theory/g1_tower/pointwise_slack/L8864_uniform_clock_threshold/_index|L8864]].
[[theory/g1_tower/pointwise_slack/L8862_small_source_supplier_consequences/_index|L8862]]
bounds the mean clock of floor cycles, conditional on the inequality
of the open
[[theory/g1_tower/pointwise_slack/L8859_finite_small_source_supplier/_index|L8859]].

The constant-bank clause (b) of
[[theory/g1_tower/L13692_wild_prime_zp_l580_funnel_and_constant_bank/_index|L13692]]
concerns anchor chains of the shortcut map with a common mantissa, a
different object, under provisional premises. The remaining hits
concern general floor cycles, in part under other open premises, or
use the search terms in unrelated senses, such as self-loops of
graphs. No literature search was made.

## Standing

Proved at tier 0. The card's author derived the argument from the
cited claims, writing out both branches in full; no review under
`docs/verification.md` is filed. The proof of the nonzero branch follows
the proof of L8872, and the constant-bank bound follows the one-edge
case of L3803 with a sharper chord estimate; neither claim is used.
The list of 33 pairs rests on an exact finite computation, run by the
[evidence](evidence/_index.md). The result rests on L328, on that
computation and on this card's own proof, not on any other
unreviewed claim.

**Dependency roles.** Tier 1
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the effective measure]]
$|\log_23-p/q|>1/(360q^{14.3})$ for all integers $p$ and $q\ge1$, used
at $p=K$, $q=D$ on the constant-bank branch to give
$K-D\log_23>1/(360D^{13.3})$. Its tier covers the derivation from
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's Proposition, a published lower bound for integer combinations of 1, ln 2 and ln 3]],
which that derivation consumes as published. The library holds the
Proposition at read status *claims checked; proof not verified*. The
L328 card also records a Lean proof of the measure,
`Collatz.L328.claim`, that does not consume Rhin's Proposition and
passes the axiom audit; no independent fidelity audit of its whole
statement is filed.

## How to verify

Read the [proof](_proof.md). Check the commutator formula, the
parity of $P$, $Q$ and $Qm+P$, the chord bound for $1-2^{-x}$, the
step of $\Phi$ and the stopping rule of the enumeration. Then run,
from the repository root,

```sh
uv run --no-sync python wiki/theory/g1_tower/pointwise_slack/L15004_commuting_tails_without_subspace_premise/evidence/main.py
```

with `--quick` to omit the largest nonzero-branch search. The
[evidence](evidence/_index.md) certifies the cutoff $3171$ and the
list of 33 pairs exactly, computes the banks each pair admits, and
searches commuting continuations from explicit sources.

## Roadmap

The stated result is closed at author standing. It works towards
the path exclusion L3797: a path of that claim has no eventually
commuting tail. What L3797 still needs is a payment for the
noncommuting joins, which this result does not touch.
