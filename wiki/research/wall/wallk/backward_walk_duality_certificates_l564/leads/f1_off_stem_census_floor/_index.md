---
name: research/wall/wallk/backward_walk_duality_certificates_l564/leads/f1_off_stem_census_floor
desc: |
  Open lead: L548's F1 minimand m(w) on the words G^k1 F G^k2 is
  clause (4)'s census object — same carry, same alphabet, same
  orbit-order convention — and k1 >= 1 forces first letter 1, so
  every F1 word is off-stem. Clause (4) therefore floors the f=1
  pointwise end-class object: m(w) > 5*10^9 at every tau >= 55;
  via m(w)+5 = 3^(2k2+1) M it yields early-position segment
  floors for L561's M_n(k) at n = 2k1, beating the constant 4
  for k2 <= 9, inside the scope L561's fences leave open.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T20:44:47Z
---

# research/wall/wallk/backward_walk_duality_certificates_l564/leads/f1_off_stem_census_floor

[[research/wall/wallk/backward_walk_duality_certificates_l564/leads/_index|..]]

***

**Status: open.** Recorded by its author; tier 0. Everything here is navigation
and possibility: the identification is read off the two statements as they
stand, the transferred floor is a two-line composition of recorded results, and
nothing is promoted above the rung that reading earns. Every endpoint is
in-tree; literature plays no role.

**The identification.**
[[theory/g2_divergence/L548_pointwise_strata_floor_repair/_index|L548's F1 identity
weld]] works on the words `w = G^{k_1} F G^{k_2}` with `G = (1,2)`, `F = (2)`,
`k_1 >= 1`, `g = k_1 + k_2`, `tau = 2g + 1`, and its minimand is
`m(w) = rep_{3^tau}(gamma_w)`. Its carry
`c_w = sum_i 3^{tau-i} 2^{A_{i-1}}` at `sigma = +1` and its end class
`gamma_w = c_w 2^{-A_w} mod 3^tau` are letter-for-letter this claim's carry and
`gamma_w`, on the same orbit-order convention; every letter of
`G^{k_1} F G^{k_2}` is 1 or 2, so the F1 family sits inside `{1,2}^tau` at odd
depth. And `k_1 >= 1` forces the first letter to be `1`, while both stems
`2^tau` and `2^{tau-1} 1` begin with `2`: **every F1 word is off-stem**.

**The transferred floor.** Clause (4) — unconditional in `tau`, because clause
(2)'s monotone left-extension pruning and clause (3)'s stem closed forms extend
the finite enumeration to every depth — therefore applies to every F1 word at
`tau >= 55`:

```
k_1 >= 1,  k_2 >= 0,  k_1 + k_2 >= 27
    ==>  m(G^{k_1} F G^{k_2}) > 5*10^9.
```

That is the first nontrivial in-tree pointwise floor on the `f = 1` end-class
object over the whole `{1,2}` stratum — the object L548's own fence says F1
"supplies no lower bound" for, and the pointwise floor
[[research/wall/wallk/anchored_census_transport_l273/doors/kernel_k_program/_index|the
kernel-K door records as missing from every filing in the chapter]]. That door
already stages exactly this push — from L548, against this claim's certificate
terrain — at program level; the observation here is that its first concrete
yield is a one-line corollary. The read is coupled by construction, keeping the
census stratum's transport discipline: both endpoints carry the plus sign
inside the carry `c_w`.

**The L561 segment reading.** Through the F1 identity
`m(w) + 5 = 3^{2k_2+1} M` with `M = rep_{3^{2k_1}}(2^{-1} 8^{-k_2})` —
[[theory/g2_divergence/L561_coset_segment_dichotomy/_index|L561's M_n(k) at
n = 2k_1, the same expression and not an analog]], as L548's body records —
the floor becomes certified early-position data on the cube coset:

```
M_{2k_1}(k_2) > (5*10^9 + 5) / 3^{2k_2+1}   whenever k_1 + k_2 >= 27,
```

a position-indexed floor that beats L561's constant pointwise floor 4 exactly
for `k_2 <= 9` (since `3^19 < (5*10^9 + 5)/4 < 3^21`), at every conductor
`3^{2k_1}` with `k_1 >= 27 - k_2`; for any segment `I` of positions inside
`{0,...,9}` and any `k_1 >= 27`, the coset-segment minimum F1 displays obeys
`min_{k_2 in I} M_{2k_1}(k_2) > (5*10^9 + 5)/3^{2 max(I)+1}`. This lands
exactly in the scope L561's fences leave open: its clause (d) proves a
conductor-growing floor cannot live on a full period, and beyond the constant
4 it gives no bound, in either direction, on any proper — in particular short
— segment. The segment `{0,...,9}` is proper in every period
`P_{2k_1} = 2*3^{2k_1-2}`, and the floors are per-position constants, not
conductor-growing — honest scope. One congruence rides along: modulo 9,
`2^{-1} == 5` and `8 == -1`, so `M_{2k_1}(k_2) == 5*(-1)^{k_2} (mod 9)` and
the value 5 can occupy only even positions, where the weakest transferred
floor is `(5*10^9+5)/3^17 > 38`; at the lone position whose floor excludes
only 4 (`k_2 = 9`, floor `(5*10^9+5)/3^19 = 4.30...`), the congruence
excludes 5. What the floors and that congruence certify is visitation-order
data in precisely the sense
[[research/g2_divergence/coset_segment_dichotomy_l561/leads/coset_is_full_mod9_fiber/_index|L561's
full-fiber lead relocates the open proper-segment question to — the order of
visitation, never which values occur]]: at every conductor with `k_1 >= 27`
neither 4 nor 5 occurs in the canonical window's first ten positions — floors
alone leave 5 open only at `k_2 = 9`, and the congruence closes it
there. One further piece rides clause (2)
directly: growing `k_1` at fixed `k_2` is left extension by `G`, so
`m(G^{k_1} F G^{k_2})` — hence `M_{2k_1}(k_2)` — is non-decreasing up the
conductor ladder: the pruning lemma re-read as conductor transport on the F1
family.

**Where it chains.** The G2' center gate.
[[theory/g2_divergence/L567_deep_funnel_identification/_index|L567, refuted as
stated and re-scoped, keeps the depth-mantissa identity and transfers windowed
coset-minimum bounds to the inventoried stratum only under an unproved
inventory/transport theorem — no one-object identity of the kernel's pointwise
gap and the CARRY-DEEP residual — and records that L548's f = 1 identity stops
at conductor 3^{2k_1}, not an L568 window]];
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568, likewise
re-scoped, holds its coset dictionary unconditionally and transfers
windowed-minimum lower bounds to the residual geometries only under an
exhaustive bidirectional inventory theorem]]; and
[[research/spine_potential/g2_prime_top_density_kill_l528/doors/coset_minimum_gate/_index|L528's
coset-minimum center gate]] names two missing pieces, the lower-bound
mechanism for windowed coset minima and that inventory theorem. This lead feeds the composition lane L548's
roadmap names (L343 → L533 → L534, L547, L548 → L557), with L561 and L562
beside it:
[[theory/g2_divergence/L557_any_defect_pointwise_identity/_index|L557 telescopes the
F1 identity over every defect f, with every resulting conductor a power of
three]], so certified `f = 1` early-segment floors are the base-case terrain
of the object family a windowed bound must price. One seam remains, and it is
L548's own fence: for `k_1 >= 1` the conductor `3^{2k_1}` is never of the form
`|2^A - 3^K|`, and no weld from the power-of-three ladder to the gate's S-unit
coset family exists in this corpus. The transfer supplies floors on the ladder
side of that seam, never across it. Beside it,
[[research/wall/wallk/backward_walk_duality_certificates_l564/leads/walk_survival_reformulation/_index|the
sibling lead restates the chapter's residual pointwise gap as one deterministic
orbit question]]; this lead is the quantitative in-tree slice of the same
residual, on the one stratum where the end-class object has a name in another
area.

**What would upgrade it.** Three steps, in order. (i) Verify the
word-convention identification by a finite check — the two carries and end
classes rebuilt independently from L548's and this claim's displayed formulas,
compared word-by-word on a `(k_1, k_2)` grid — and record
the one-line corollary `m(w) > 5*10^9` on the F1 family at `tau >= 55` as its
own author-recorded claim, carrying the inputs' actual standing and
qualifications. L564 remains author-recorded at tier 0;
filing the corollary does not itself trigger review
or confer verified standing.
(ii) Run this claim's threshold-pruned enumeration restricted to
the F1 subfamily, together with clause (5)'s exact minima below `tau = 55`, to
extract exact conductor-indexed early-segment floors an L561-successor can
state with explicit segment quantifiers. (iii) Raise the census threshold past
`5*10^9` (this claim's first open roadmap item): every raise lifts every
position's floor and widens the window where the transferred floor beats the
constant 4.
