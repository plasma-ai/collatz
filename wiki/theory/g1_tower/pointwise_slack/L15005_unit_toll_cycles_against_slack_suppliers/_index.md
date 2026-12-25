---
name: theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers
desc: |
  Unit-toll cycles of arbitrarily large integer depth for
  every fixed lower bound on the clocks would refute L8833
  and L8843. Thus L10771 contradicts both. A seven-edge cycle
  refutes L8843 at every cutoff k0<=99. None of the three
  open statements follows, and L3797 and L527 remain open.
tags: []
sources: []
id: L15005
statement: |
  For an integer d>=1, a unit-toll cycle of depth d consists of a
  period t>=1, positive integers m_0,...,m_(t-1) prime to six and
  integers K_i>=1 with
  2^K_i m_(i+1 mod t)=3^d m_i+1 for 0<=i<t.
  (a) Fix an integer k0>=2. If some unit-toll cycle has d>=k0 and
  all K_i>=k0, then the inequality of L8843 fails at cutoff k0 for
  every real B0>=0. Fix an integer h>=2. If unit-toll cycles with
  all K_i>=h exist at arbitrarily large depth d, then the bound of
  L8833 fails at h for every finite A_h>=0. Hence L10771 and L8833
  are not both true, and L10771 and L8843 are not both true.
  (b) Start at m_0=1 and take the seven edges (D_i,K_i)=(189,183),
  (108,277),(137,192),(199,237),(124,252),(99,210),(115,188), with
  m_(i+1)=ceil(3^D_i m_i/2^K_i) and C_i=2^K_i m_(i+1)-3^D_i m_i.
  Then m_7=1, every bank and toll is prime to six,
  C_i^1000<=2^(951K_i) for every i, min D_i=99, min K_i=183,
  N=sum K_i=1539, and the toll product P satisfies
  36.8<(97/100)N-log2 P<36.9. Consequently the inequality of
  L8843 fails at every cutoff k0<=99 for every B0, so L8843 can
  hold only with k0>=100.
  [map: generalized positive integer reset paths]
status: proved
tier: 0
depends_on: [L8489, L8833, L8843, L10771]
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T11:12:54Z
---

# theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/_proof|_proof]]: Repeat a cycle from its own bank. A unit toll pays nothing, so
the segment inequality fails linearly. The pointwise slack bound
caps the mean clock, which the product identity forces above
d log2 3.

[[theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/evidence/_index|evidence/]]: Recompute the seven-edge floor cycle exactly, bound its margin
against L8843 by integer powers, and test the unit-toll product
identity on rational cycles.

***

**If unit-toll cycles exist at arbitrarily large integer depths
for every fixed lower bound on the clocks, as L10771 asks,
both L8833 and L8843 fail. One seven-edge cycle already forces
the cutoff in L8843 to be at least 100.**

## Statement

For an integer $d\ge1$, a unit-toll cycle of depth $d$ consists
of a period $t\ge1$, positive integers $m_0,\dots,m_{t-1}$
prime to six and integers $K_i\ge1$ with
$$
 2^{K_i}m_{i+1 \bmod t}=3^d m_i+1\qquad(0\le i<t).
$$

(a) Fix an integer $k_0\ge2$. If some unit-toll cycle has $d\ge k_0$
and all $K_i\ge k_0$, then the inequality of L8843 fails at cutoff
$k_0$ for every real $B_0\ge0$. Fix an integer $h\ge2$. If
unit-toll cycles with all $K_i\ge h$ exist at arbitrarily large
depth $d$, then the bound of L8833 fails at $h$ for every finite
$A_h\ge0$. Hence L10771 and L8833 are not both true, and L10771
and L8843 are not both true.

(b) Start at $m_0=1$ and take the seven edges
$$
 (D_i,K_i)=(189,183),(108,277),(137,192),(199,237),
 (124,252),(99,210),(115,188),
$$
with $m_{i+1}=\lceil 3^{D_i}m_i/2^{K_i}\rceil$ and
$C_i=2^{K_i}m_{i+1}-3^{D_i}m_i$. Then $m_7=1$, every bank and toll
is prime to six, $C_i^{1000}\le2^{951K_i}$ for every $i$,
$\min D_i=99$, $\min K_i=183$, $N=\sum K_i=1539$, and the toll
product $P$ satisfies
$$
 36.8<\tfrac{97}{100}N-\log_2P<36.9 .
$$
Consequently the inequality of L8843 fails at every cutoff
$k_0\le99$ for every $B_0$, so L8843 can hold only with
$k_0\ge100$.

## What it says

A unit toll $C_i=1$ satisfies every toll hypothesis of the
pointwise-slack suppliers: it is prime to six and
$\log_2 1=0\le .951K_i$. So a unit-toll cycle is a floor cycle at
every floor up to $\min(d,\min_iK_i)$, and repeating it from its
own bank gives finite paths of every length $rt$, $r\ge1$, with
fixed endpoints and a fixed envelope constant.

For L8843 one such cycle at the cutoff suffices, since its toll sum
is zero and the left side exceeds the right by $.97$ times the
total clock for each repetition. For L8833 one cycle is not
enough: the bound allows a logarithmic entropy term, so it only
caps the mean clock $N_0/t$ in terms of $A_h$. The product
identity of L8489 forces $N_0/t>d\log_2 3$, so cycles at
unbounded depth break any $A_h$.

Part (b) is a finite witness. In the seven-edge cycle the banks
are $1$, a 117-bit bank, $1703$, banks of 36, 115 and 59 bits,
$53$ and $1$; every next bank is the least integer above
$3^{D_i}m_i/2^{K_i}$. The per-repetition margin
$\tfrac{97}{100}N-\log_2P$ is $36.81\ldots$ bits; the toll
exponents $\log_2C_i/K_i$ all lie below $.9504$. The value of the
margin is a recorded diagnostic. The conclusion needs only that it
is positive, and the floor alone gives at least
$(.97-.951)N=.019\cdot1539=29.241$ bits.

## What it does not give

It proves none of L10771, L8833 and L8843; all three stay open.
Part (a) says only that L10771 is incompatible with each supplier.
It does not touch the target
[[theory/g1_tower/L3797_pointwise_growing_path_exclusion/_index|L3797]],
for which L8833 and L8843 are sufficient suppliers with no converse
established, nor L527.

Part (b) refutes L8843 only at cutoffs $k_0\le99$. It says nothing
for $k_0\ge100$, where the existential statement stays open. The
word-return evidence named below, which holds this cycle, holds two
others, of minimum depth 5 and 4. The different seven-edge cycle of
[[theory/g1_tower/L3790_positive_generalized_cycle_loss/_index|L3790]]
also meets the toll floor; its minimum depth is 11 and its minimum
clock is 10. None of these three gives a larger threshold.

The cycle in part (b) also forces a lower bound on the constant
of L8833. For $2\le h\le99$, repeat its seven edges and apply
L8833 with $M=1$ and $c=\max_{0\le i<7}\log_2 m_i$. This one
choice covers every repetition since all the banks recur.
Divide by the number of laps and take the limit. The toll
product contributes $\log_2 P$ per lap to the left side of
the bound, with a minus sign. The cost on the right before
multiplication by $A_h$ is $\log_2 H$ with
$H=2^7\prod_i(K_i+1)=3034391654724046848$.
By integer comparison, $H^5<2^{307}$. Since $0.99N-\log_2 P>36.8+0.02N=67.58$,
$$
 A_h\ge\frac{0.99N-\log_2P}{\log_2H}>\frac{67.58}{61.4}>1.10.
$$
This finite lower bound does not refute L8833.

Neither part constructs a unit-toll cycle; part (a) is a pure
implication and uses none.

## What was on file and what is new

The ingredients are on file. The product identity
$2^N=\prod_i(3^d+1/m_i)$ and the bound $N/t>d\log_2 3$ are
[[theory/g1_tower/L8489_unit_toll_cycle_inclusion/_index|L8489]],
whose last sentence already excludes such cycles under the
generalized-cycle supplier
[[theory/g1_tower/L3789_uniform_separated_cycle_loss/_index|L3789]];
the [[research/spine_potential/g1_tower_kill_l527/periodic_structure/coupled_selection|coupled
selection sketch]] records that L10771 would refute L3789 through
L8489. The roadmap of L8843 and the
[[research/spine_potential/pointwise_slack/profiles|scope analysis]]
derive by repetition that L8843 excludes every floor cycle at its
cutoff and that L8833 bounds the mean clock of floor cycles; the
scope analysis adds that unit tolls give extra exclusions at large
depth. The floor-cycle clauses of
[[theory/g1_tower/pointwise_slack/L8862_small_source_supplier_consequences/_index|L8862]]
and
[[theory/g1_tower/pointwise_slack/L8865_uniform_threshold_consumers/_index|L8865]]
play the same role for the suppliers L8859 and L8864; with L8489
they give the same incompatibility with L10771, which this card
does not state.

The seven-edge cycle is the first retained cycle of the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/evidence/_index|word-return
evidence]], and the proof of
[[theory/g1_tower/L3803_uniform_floor_return_price/_index|L3803]]
records it as admitted for every floor $h\le99$. L8865 uses it to
force $k_\star\ge184$ in L8864 when $h\le99$. For L8843 the one-edge
loop of
[[theory/g1_tower/pointwise_slack/L8844_small_cutoff_segments/_index|L8844]]
refutes the cutoffs $k_0\le41$. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/_index|endpoint-directions
page]] records both the seven-edge cycle as admitted for every floor
$h\le99$ and the bank-one loop $(D,K)=(46,73)$ with toll
$2^{73}-3^{46}$ as admitted for every floor $h\le46$. The proof of
[[theory/g1_tower/L3802_fixed_length_floor_cycle_bound/_index|L3802]]
records the same loop for every $h\le46$ and adds that any proposed
supplier excluding it from those hypotheses alone is false. With the
roadmap of L8843 this loop already implies $k_0\ge47$, although no
page states that bound.

New here: the stated implication from L10771 to the failure of
L8833 and of L8843, with the quantifiers per floor; and the
threshold $k_0\ge100$ for L8843 from the seven-edge cycle. The
threshold is a short step: it combines the floor-cycle exclusion in
the roadmap of L8843 with the admission for $h\le99$ recorded in the
proof of L3803.

**The search behind "new".** On 2026-12-24 the ledger
`wiki/lemmas.md`, `wiki/theory`, `wiki/research` and the library
cards were searched for L10771, L8843, L8833 together with
"unit-toll" and "unit toll", for the cutoff forms k0>41, k0>=42,
k0>=47, k0>=100 and k0>99, for the bank-one loop (46,73), and for
the seven-edge cycle's edge list. Outside the generated claim lists
no page named L10771 together with L8833 or L8843, and no page gave
a cutoff for L8843 above 41. No literature search was made: the
statements concern suppliers defined in this corpus.

## Standing

Proved at tier 0. The card's author derived the argument from the
cited claims and recomputed the cycle; no review under
`docs/verification.md` is filed. The implications hold whatever
the truth of the open statements they relate.

**Dependency roles.**
[[theory/g1_tower/L8489_unit_toll_cycle_inclusion/_index|L8489]]
(proved, tier 0, unreviewed) supplies, for $(q,s)=(3,1)$, the
clause "For s=1, N/t>d log2 q", used in part (a) to force the mean
clock of a deep unit-toll cycle past the cap that L8833 imposes;
the clause for L8833 rests on this unreviewed tier-0 claim. The
open
[[theory/g1_tower/pointwise_slack/L8833_uniform_pointwise_slack/_index|L8833]]
and
[[theory/g1_tower/pointwise_slack/L8843_source_independent_segments/_index|L8843]]
enter as the hypotheses that the proof contradicts: their
statements are applied to repeated cycles. The open
[[theory/g1_tower/L10771_unbounded_depth_unit_toll_cycles/_index|L10771]]
enters as the hypothesis of the final sentence of part (a), at
floor $h$ or $k_0$ with depth bound chosen in the proof.

## How to verify

Read the [proof](_proof.md). From the repository root run

    nice -n 19 uv run --no-sync python wiki/theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/evidence/main.py

with optional `--quick`. The [evidence page](evidence/_index.md)
says what the program checks; part (a) is checked on paper.

## Roadmap

Nothing is open in this implication. It records a conflict between
open statements: a construction for L10771 would close the
supplier routes L3789, L8833 and L8843 to L3797, and a proof of
either supplier would refute L10771. A proof of L10771 would leave
L3797, and the route through it to
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]], open. A
floor cycle through any bank with minimum depth and minimum clock at
least 100 would raise the cutoff of L8843 further.
