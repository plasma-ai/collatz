---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closure_route
title: "Two centers, coupled returns and the integer height gap"
desc: "Exact crossing transport, complete partial return exclusions, failed local repairs, and the remaining uniform crossing and height obligations."
tags: []
sources: []
created: 2026-10-27T14:26:00Z
updated: 2026-10-28T03:26:10Z
---

# Two centers, coupled returns and the integer height gap

***

The global shifted-gcd bound is open. This route retains the ordinary
closed sequence and common forcing. Its ingredient is a complete
cover of integer residue classes followed by exact affine returns.
It supplies a partial cycle separation result, with two missing inputs
before even the least consumer cell is excluded.

## The exact two-center comparison

Write B=2^delta and r=d/(B-1). Every allowed ordinary row satisfies

    B^k_i(U_(i+1)-r/2)=(3/2)(U_i-r/3).

For 0<r<1 both centered values are positive. Their logarithms modulo
log B have different relative order precisely when a phase pair crosses
at a level l>=1:

    U_i=B^l U_j-a,
    (r/3)(B^l-1)<a<(r/2)(B^l-1).

The offset a is an ordinary integer because both phases are ordinary
integers. For the least consumer pair delta=3,q=5 the level-one interval
contains only a=2. The
[[theory/g0_cycles/shifted_gcd/L2744_consumer_exclusion/_index|consumer formulation keeps delta distinct from the exact exponent gcd]];
its ordinary shifted values need not have common gcd one.

For simultaneous phase advance put l'=l+(e_j-e_i)/delta. Direct subtraction
of the two exact rows gives

    U_i'-B^l' U_j'+(r/2)(B^l'-1)
      =(3/2^e_i)[U_i-B^l U_j+(r/3)(B^l-1)].

This preserves the comparison with the opposite center, but does not by
itself prevent a crossing when the relative level changes through zero.
The local gap repair is false: at r=5/7 the separate exact rows
113->3 with e=7 and 114->171 with e=1 turn the consecutive pair into
171=64*3-21, with 15<21<22.5. These are two allowed paths, not a closed
cycle. A cyclic argument cannot discard the rest of either path.

## A complete return argument in the least cell

[[theory/g0_cycles/shifted_gcd/L2748_coupled_return_exclusion/_index|The coupled return theorem]]
proves that positive ordinary integer paths starting at u and 8u-2
cannot both continue forever. Its complete residue partitions imply
u=9 modulo 32 and, after two rows on each path, the pair v,8v-4.
Persistence of this pair requires v=1833 modulo 2048, and five exact
rows on each path return to the same relation by

    R(v)=(243v+1045)/2048,
    R(v)-11/19=(243/2048)(v-11/19).

Every returned v would be an ordinary positive integer, while R^h(v)
converges to 11/19. This is the contradiction. The unique infinite
2-adic pair, starting at 67/171 and 194/171, survives and verifies why
the integer hypothesis cannot be replaced by rational or 2-adic data.

The finite partitions cover every input cylinder and permit unbounded
exponents. A rejection records an exact forbidden valuation throughout
its cylinder; an unresolved or capped cylinder is never a proof. The
same method rejects all seven level-two offsets a=16,...,22, and the
specific level-four offset a=1440 by a complete 53-node cover. A bounded
exponent-alphabet carry graph did not supply that last closure; allowing
asynchronous paths in a complete residue partition does.

There is also an unbounded reduction. If l>=3 and a=15 modulo 64, put
a'=(a-15)/64. Then (U_high+15)/64 and U_low give a crossing at level
l-2, and the first path reaches the same next vertex with k reduced by
two. This excludes all odd-level offsets a=(47*64^h-5)/21 at l=1+2h.
It does not exhaust the other residues at larger levels.

[[theory/g0_cycles/shifted_gcd/L2749_arbitrary_paired_prefixes/_index|Arbitrarily long ordinary paired prefixes exist at the excluded crossing]]:
choose u=67/171 modulo 2^(4N), u=1 modulo five. This supplies two
positive reduced integer paths for N rows. Thus increasing a uniform
finite forward cutoff is not a repair. The return theorem instead uses
the complete recurrent relation and ordinary integrality.

[[theory/g0_cycles/shifted_gcd/L2757_higher_pair_exclusion/_index|Complete recurrent-component certificates exclude every level-three and level-four crossing]] in this cell. The 24-state certificate uses positive integer descent on all nonzero recurrent components and valuation descent on the zero-offset component. A second 59-state certificate, using [[theory/g0_cycles/shifted_gcd/L2758_pair_terminal_families/_index|coalescence and zero-offset terminal rules]], excludes 32 level-five offsets as distinct cycle phases. That narrower cycle-pair assertion does not exclude unrelated infinite paths allowed to merge.

[[theory/g0_cycles/shifted_gcd/L2755_general_sibling_reduction/_index|The general sibling identity]] supplies the corresponding reduction in every cell, with a uniform half-integer endpoint argument. It transfers infinite-path exclusions to lifted inputs. A conclusion requiring initial membership in one cycle needs that hypothesis justified separately after replacement.

**Open crossing input.** Complete all levels and cells, including the nineteen residual level-five shadow offsets in (3,5), beginning at 8048. Finite capped trees supply no conclusion. A uniform decreasing first-crossing size rank is false even at one fixed state in (2,1). [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/mixed_returns|The mixed-return argument]] retains the expanding family, its successful shifted-valuation repair for repetition, and the exact open closing divisibility question under switching. This is a tested continuation, not a global crossing exclusion.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/complete_return_components|Exact component potentials and their limits]]
exclude two finite internal components while retaining every external exit.
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/mixed_closing_repairs|The mixed-closing repairs]] exclude all
two-run return words with the stated Rhin qualification and all paired-block
words by an elementary interval. Neither supplies an exhaustive return
cover or the crossing-free height input.

## What circle order supplies, and what it does not

[[theory/g0_cycles/shifted_gcd/L2750_crossing_free_rotation/_index|The no-crossing theorem]]
shows that absence of all crossings implies gcd(K,m)=1, m=sum k_i.
The phase advance acts as a coprime rotation on the circle order.
For h_i=floor log_B(U_i-r/2), a balanced binary word b_i satisfies

    k_i=b_i+h_i-h_(i+1).

This does not identify k with that balanced word. Defining
V_i=B^(-h_i)(U_i-r/2) gives the exact transformed equation

    B^b_i V_(i+1)=(3/2)V_i+r/(4 B^h_i).

**Open height input.** Control the phase-dependent forcing and the
ordinary integrality of U_i sufficiently to exclude a closed cycle at
r<1. The unit-cancellation lemma for a literal balanced exponent word
cannot be applied after suppressing these factors. The relaxed control
with word (1,1,1,1,1,3,1,3,1,3), r=499/3 and tau=13 has no crossing
and a coprime rotation count. It
[[theory/g0_cycles/shifted_gcd/L2751_crossing_free_cancellation/_index|refutes the unrestricted inference to tau=1]],
while leaving a theorem genuinely using r<1 open.

Combining the finite exclusions with circle order gives
[[theory/g0_cycles/shifted_gcd/L2757_higher_pair_exclusion/_index|a necessary amplitude of at least 21066]]
for a hypothetical delta=3,q=5 cycle with noncoprime K,m. This excludes
neither arbitrary amplitude nor the coprime case.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/window_obstructions|The aligned-window tests]] retain the full defect identity, the exact failure of termwise divisibility, and the refuted single- and double-defect size suppliers. An adjacent-defect gcd identity recovers tau but does not bound it. All supplier counterexamples have r>1; the ordinary height and forcing problem at r<1 remains open.

## Controls and other failed repairs

The ordinary unit cycle lies at the excluded boundary. The q=5 word
(1,1,3) has ratio d/M=5/3 and exact H=2; it is not a delta=3,q=5
consumer cycle. The denominator-13 and denominator-47 controls have
delta=3 but r>1. The path 169,32,48,72,108,162,243 at ratio 5/7 has
one exponent four followed by exponents one, but its next exponent is
two and leaves the permitted alphabet. It has no closing row.
Offset-five and offset-59 clearings retain their actual offsets. The
sign-changed controls have different forcing sign. The multiplier-five
strict cycle is preserved: the return factor here specifically uses
3^5<2^11, an inequality reversed on replacing three by five.

The exact-size route has a separate, decisive failure:
[[theory/g0_cycles/shifted_gcd/L2739_union_certificate/_index|the union certificate is false]].
L2740's compression identity remains valid. The witness rules out that
supplier, not every finite local expression. Likewise the balanced
subset zero in L2747 has q>7 and does not settle small-q dissociation.
The all-width obstruction in
[[theory/g0_cycles/shifted_gcd/L2745_restricted_digit_potential/_index|L2745]]
rules out a linear length term plus fixed additive digit windows and
finite-image corrections on every permitted edge. It leaves adaptive,
nonadditive and cycle-only inequalities open.

All these results are author-recorded. The global target, all-level
crossing exclusion and height bridge remain open. Even a proof of the
global gcd bound supplies only the all-phase exclusion branch of the
shared-value moment route; its further whole-cycle bridge is not supplied.
