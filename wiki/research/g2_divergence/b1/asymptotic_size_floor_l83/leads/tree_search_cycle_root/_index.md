---
name: research/g2_divergence/b1/asymptotic_size_floor_l83/leads/tree_search_cycle_root
desc: |-
  Open lead: both hypothetical routes of the dormant
  cycle_root_effective_branch door exist in print in a carded library
  paper. Applegate-Lagarias 1995 (tree-search) Thm 1.2 is a
  general-target floor pi_a(x) >= c_a x^0.65 on signed integers for
  all x >= |a| and every a != 0 mod 3, no cycle exclusion, constant
  c_a unprinted and not stated effective, a signed-to-positive bridge
  still owed (route 2); the p. 417 proof
  of Thm 2.1 executes the off-cycle re-anchoring the door records as
  original (route 3). Cycle roots pass the mod-3 hypothesis by L77's
  corollary. Not probed.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-12-04T05:14:11Z
---

# research/g2_divergence/b1/asymptotic_size_floor_l83/leads/tree_search_cycle_root

[[research/g2_divergence/b1/asymptotic_size_floor_l83/leads/_index|..]]

***

**Status: open.** Author-recorded navigation, its load-bearing quotes
read off the live corpus pages and the source PDF; the literature
content is tier-0 context, and nothing here asserts standing.

**Where it points.** The
[[research/g2_divergence/b1/asymptotic_size_floor_l83/doors/cycle_root_effective_branch/_index|dormant
cycle_root_effective_branch door]] faces part (c)'s B_div
conditionality with three recorded routes, two of them hypothetical
as written. Both hypotheticals exist in print, in one paper already
carded in the library: David Applegate and Jeffrey C. Lagarias,
"Density bounds for the 3x+1 problem. I. Tree-search method",
Mathematics of Computation 64(209) (1995) 411-426
(the
source carded on the analytic shelf) -- the tree-search ancestor of
the Krasikov-Lagarias 2003 paper this claim consumes.

- **Route 2's object is Theorem 1.2.**
  [[../library/applegate_lagarias_1995_density_bounds_1/theorem_1_2|Theorem 1.2 supplies a signed predecessor bound]]
  (printed p. 413, with definitions on p. 411): for each integer
  $a\not\equiv0\pmod3$, there is $c_a>0$ such that
  $\pi_a(x)\ge c_a x^{0.65}$ for all $x\ge|a|$.
  The restriction already excludes zero; there is no positivity,
  parity, or cycle hypothesis on the target. The canonical extraction
  specifies the paper's map $T$ and its count of signed integers
  $n$ with $|n|\le x$ reaching $a$ at some iterate $k\ge0$.
  Read status: claims checked for the theorem and definitions (1.1)–(1.2)
  only, by author comparison to page images; the source proof is not verified.
  This remains a proposed input to the effective general-target floor
  needed for Step 5. The theorem statement asserts existence of $c_a$;
  it gives no numerical value or effectivity qualifier. The explicit
  threshold alone does not supply an effective constant. Direct substitution
  still requires the signed-to-positive counting bridge for the intended
  positive target and any effective or numerical constant needed downstream.
  Neither bridge, nor recovery of a constant from the source computation,
  is established by the statement extraction.
  For a positive target the counting bridge is one line, which a port
  can carry: $T$ sends a negative integer to a negative integer and
  fixes 0, so no start $n\le0$ reaches $a>0$, and $\pi_a(x)$ is the
  number of positive starts $n\le x$ that reach $a$. The constant is
  the part that takes work.
- **Route 3 is executed on p. 417.** The door's off-cycle
  re-anchoring -- anchor the T-count at a non-cycle tree vertex
  hanging off the cycle -- is recorded there as "original to this
  page rather than a recorded prior attempt". It is in fact a
  recorded prior success: the proof of Theorem 2.1's lower bound
  (2.15) reads, verbatim, "if a is in a cycle, then the tree T*(a)
  contains some a' not in a cycle, say at level l"; "in that case
  n*_j(a) >= n*_{j-l}(a') = N*_{j-l}(a')". The door's one unresolved
  obligation -- certifying 3 does not divide the chosen off-cycle
  anchor -- dissolves in this frame: the pruned tree T*(a) contains
  only labels ≢ 0 (mod 3) by construction, and the cycle root itself
  passes the hypothesis automatically --
  [[theory/g0_cycles/L77_cycle_valuation_balance/_index|L77's p = 3
  corollary: no element of any T-cycle is divisible by 3]] (for the
  specific anchor m'', part (a)'s m'' == 2 (mod 3) already
  suffices).

**What it rests on.** The door names route 2 as hypothetical and
route 3 as original, and no corpus claim consumes the tree-search
method;
[[../library/applegate_lagarias_1995_density_bounds_1/_index|the analytic
shelf card names this lead as the proposed general-target application,
still owing the signed-to-positive bridge and the constant]] -- this
lead is the wire between door and shelf. The
exponent geography makes the wire worth pulling: 0.65 sits strictly
above the certified cycle-root-inclusive size-floor rungs -- the 9/40
of L81 and the 27/64 of
[[theory/g2_divergence/b1/L104_sharpened_power_floor/_index|L104, a
certified effective cycle-root-inclusive size floor]] (the
root-uniform predecessor ladder itself reaches 41/64 = 0.640625 at
L149, still below 0.65) -- and
below (c)'s 0.84175, so route 2's substance, "raising such a floor
toward 0.84", which the door says coincides with
[[research/g2_divergence/b1/power_law_size_floor_l81/doors/theta_ladder/_index|L81's
theta_ladder door]], has a 0.65 rung already in print. One grade
split read off the source: Theorem 2.1's proof induction
N^-(k)^j <= N*_{jk+l}(a) (0 <= l < k) is finite and effective as
printed, with Table 2.1 supplying the minorant data
(g^-(30) = 1.302053), but alone it certifies only
~log2(1.302053) ~ 0.38; the 0.65 of Theorem 1.2 rides the weighted
leaf counting of the paper's §3 on the same trees -- so a port has a
cheap first rung (cycle-root-inclusive ~0.38, between L81 and L104)
and a full-strength second.

**Chains toward.** G2'. Substituted into Step 5 in the B = B_cyc
world, either route -- route 2 only once the signed-to-positive
bridge and an effective constant are supplied -- removes the
effective leg's B_div-only conditionality: the predecessor-pressure pinch then covers the whole
bad set B = B_div ∪ B_cyc at exponent 0.65-grade (the record 0.84
kept on the B_div branch), decoupling the divergence-side counting
program from any G0 assumption. A nonempty-B size floor is density
ammunition for the top-density front --
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528, the
G2' kill shell whose body names density facts as what a killer
consumes as ammunition]]. Possibility, not standing: no composition
is filed, and on the claim of record the B_cyc branch stays honestly
closed until a port lands.

**What would upgrade it.** Port Theorem 2.1's effective form -- the
proof's induction N^-(k)^j <= N*_{jk+l}(a), Table 2.1's data, plus
the p. 417 cycle-root step -- into an in-tree claim with
exact-rational re-derivation, verifying root-uniformity over classes
a mod 3^{k+1} (the tree structure to depth k depends only on that
class; the construction of the paper's §2 supplies it) and the
signed-count audit above; then substitute into Step 5 in the B_cyc
world. That executed port is the promotion to route; a walled
outcome -- a genuinely ineffective ingredient in the §3
large-deviations step, say -- is corpus fuel the same way, recorded
on the door.

**Fences.** Navigation only: nothing consumed, no statement touched,
no probe run; the route readings rest on the quoted door prose and
the source PDF as they stand, and the literature values are tier-0
context throughout.
