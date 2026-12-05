---
name: theory/g1_tower/L605_toll_selected_subcritical_family
desc: |
  L605 (toll-selected sub-critical families): for (R,beta)=(4/3,1/4),
  each c in {0,2} and every d_0 >= 24, with gaps g_i in {G_i,G_i+1}
  toll-selected by L604's adjacent-gap lemma, the word
  prod 1^(d_i)0^(g_i) has all anchors pd with Q_i -> infinity (L577's
  TENDING H1), DIV*, sub-critical margin -> +infinity, toll-active
  density one, and least cylinder representatives R_N -> infinity: no
  nonnegative integer realizes it. A family-level kill of two
  engineered words. Candidate proof. Map: T.
tags: []
sources: []
id: L605
statement: |
  TOLL-SELECTED SUB-CRITICAL FAMILIES (candidate proof). Map:
  shortcut `T`. Fix `(R, β) = (4/3, 1/4)`, an offset `c ∈ {0, 2}`,
  and ANY `d_0 >= 24`. Define depths and base gaps by

      d_{i+1} = ceil(4 d_i / 3),      G_i = ceil(d_i / 4) + c,

  let `r(g) = [3^{−d_i}(1 − 2^g)]_{2^{g + d_{i+1}}}` be the least
  toll residue
  ([[theory/g1_tower/L604_toll_transfer_seed_lift/_index|L604]]'s `r` at
  `d = d_i`, `d' = d_{i+1}`), and choose `g_i ∈ {G_i, G_i + 1}` so
  that `r_i := r(g_i) >= 2^{g_i}`. Such a choice ALWAYS exists:
  simultaneous failure at `G_i` and `G_i + 1` would force
  `3^{d_i} ≡ −1 (mod 8)` (L604's adjacent-gap lemma, `d_{i+1} >= 3`),
  impossible. Consider the infinite parity word

      w_c = 1^{d_0} 0^{g_0} 1^{d_1} 0^{g_1} 1^{d_2} 0^{g_2} ···,

  write `t_i = Σ_{j<i} (d_j + g_j)` and `O_i = Σ_{j<i} d_j` for the
  start and ones-count of run `i`, and give a length-`N` prefix the
  finite carry `C_N` (`C_0 = 0`, `C_{N+1} = 3^{w_N} C_N + w_N 2^N`),
  `P_N = 3^{O_N}/2^N`, `S_N = C_N/3^{O_N}`, and
  `DIV*(w) :≡ P_N (1 + S_N) → ∞`. Anchor vocabulary is
  [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]'s: run `i`
  is an anchor with score `B_i = 3 d_i − 2 t_i`, positionally pd when
  `B_i >= B_j` for every `j > i`, with exit clearance
  `Q_i = max(0, max_{j>i} [3 d_j − 2 (t_j − (t_i + d_i))])`.

  THEOREM. For each `c ∈ {0, 2}` and EVERY `d_0 >= 24`:

  1. every anchor of `w_c` is pd, its clearance is exactly
     `Q_i = 3 d_{i+1} − 2 g_i → ∞`, and `w_c` satisfies the
     positional H1 predicate in L577(E)'s eventually-always TENDING
     form — equivalently, any integer realization would be an H1
     orbit;
  2. `w_c` satisfies DIV*;
  3. `w_c` is sub-critical: at its anchors
     `floor(O_i · log2 3) − t_i − d_i → +∞`;
  4. every boundary window is toll-active (`r_i >= 2^{g_i}`), so the
     toll-active density is exactly one;
  5. the least nonnegative representative `R_N` of `w_c`'s length-`N`
     parity cylinder tends to infinity — equivalently
     `β(N) = floor(log2 R_N) → ∞`; in particular the forecast parity
     disagrees infinitely often, and NO nonnegative integer realizes
     `w_c`. [map: T]
status: proved
tier: 0
depends_on: [L577, L604]
created: 2026-07-31T23:20:00Z
updated: 2026-12-05T03:44:34Z
---

# theory/g1_tower/L605_toll_selected_subcritical_family

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L605_toll_selected_subcritical_family/evidence/_index|evidence/]]: Structural checks of the theorem's five conclusions on ATS0 and
ATS2 (d_0 = 24, 25 run pairs each): toll activity with density one,
strictly decreasing anchor scores, positive growing clearances, the
carry contraction, the exact sub-critical test (first at pairs 20
and 23), growing seed floors, sampled and
whole-prefix seed lifts; the adjacent-gap brute audit with the
odd-U scope guard; the fixed-gap falsifier labeled finite
counterexample search. Three mutation controls must exit nonzero.

[[theory/g1_tower/L605_toll_selected_subcritical_family/verification_record|verification_record]]: Adopted verdict of record for the first independent adversarial cycle
on this card, graded accepted: refuted-as-stated on the evidence
surface plus the batch citation rule (forced-false subcritical
decisions accepted, clearance not independently recomputed, a
decorative selector count gate, and the declared L604 dependency
failing the batch rule), while the RESTRICTED-family mathematics
survived the independent attack whole and mint fidelity was exact at
the restricted scope. No tier move.

***

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames the kill
program whose engineered boundary these families probe]].

## Significance

The families sit exactly where the Archimedean side is powerless: the
sub-critical margin (conclusion 3) makes any digit bound of THEOREM
N1(3)'s kind eventually vacuous, and the families are not
super-critical either, so THEOREM R2 provably cannot kill them — this
row is not a re-derivation of existing ground. What kills them is the
arithmetic toll:
[[theory/g1_tower/L604_toll_transfer_seed_lift/_index|L604]]'s adjacent-gap
selector forces `r_i >= 2^{g_i}` at every window (the inactive
least-lift face never opens), and L604's exact seed lift converts
that into a divergent floor on every prefix realizer. The machine
names for the `d_0 = 24` instances are ATS0 and ATS2. The margin is
genuinely tiny — `3 log2 3 − 19/4` per unit `d_i`, about `0.005` — so
the exact sub-critical inequality first bites at checked pair 20
(ATS0) and 23 (ATS2); on both instances the selector's `g + 1`
fallback is never taken in the checked blocks, so the adjacent-gap
lemma's role here is proof-only. The parametric wedge generalization
— rational `(R, β)` with `α/(1+β) < R < α − β`, `α = log2 3` — is
recorded on the route page
[[research/spine_potential/g1_tower_kill_l527/routes/tracking_dictionary_excess_census/_index|tracking_dictionary_excess_census]]
at Proof sketch with named gaps (effective `d_0` and early-block
DIV* undischarged there); this row states only the verified instance.

## Candidate proof

Rung: Candidate proof (tier 0, author-recorded). Throughout,
`c <= 2`, `d_i >= 24` (depths increase), and
`g_i <= ceil(d_i/4) + 3`.

**Conclusion 1 (positional H1 and clearance).** From the recursions,

    B_{i+1} − B_i = 3 d_{i+1} − 5 d_i − 2 g_i
                 <= 3 (4 d_i/3 + 1) − 5 d_i − d_i/2
                  = 3 − 3 d_i/2 < 0,                              (1)

so anchor scores strictly decrease and
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](A)'s
positional criterion (with (B)'s positional form) makes every anchor
pd. At the even exit of block `i` the first later anchor has the
largest later score, so L577(B)'s closed form gives exactly

    Q_i = 3 d_{i+1} − 2 g_i.                                      (2)

Since `g_i <= ceil(d_i/4) + 3`,

    Q_i >= 4 d_i − 2 (d_i/4 + 4) = 7 d_i/2 − 8 → ∞.               (3)

L577(E), including its initial-segment and TENDING fences, now gives
H1. No merely-unbounded substitute is used.

**Conclusion 2 (DIV* and a uniform cylinder-height bound).** Put
`A_i = 2^{t_i}/3^{O_i}` and `c_i = C_{t_i}/3^{O_i}`. The exact finite
carry update through `1^{d_i} 0^{g_i}` gives

    A_{i+1} = A_i · 2^{d_i+g_i}/3^{d_i},
    c_{i+1} = c_i + A_i (1 − (2/3)^{d_i}).                        (4)

For `d_i >= 24` and `c <= 2`, `2 (d_i + g_i + 1) <= 3 d_i`, while
`3^{2 d_i} = 9^{d_i} > 8^{d_i} = 2^{3 d_i}`; hence

    2^{d_i+g_i}/3^{d_i} < 1/2.                                    (5)

It follows that `A_i <= 2^{-i}` and

    0 <= c_i < Σ_{j<i} A_j < 2.                                   (6)

The block-end value of `P_N = 3^{O_N}/2^N` is `1/A_{i+1} > 2/A_i`;
inside an odd run `P` rises, and across its zero gap it falls only to
that endpoint, which is still above the block start. Thus
`P_N → ∞` over all `N`, and since the deposit factor `1 + S_N` is
positive, DIV* follows. (Display (6) comes from finite carry updates
alone; no assertion from L601 is used.)

**Conclusion 3 (sub-criticality).** The ceiling error in the depth
recursion is bounded, so `d_{i+1}/d_i → 4/3`, and Stolz–Cesàro
applied to the two prefix sums gives

    O_i/d_i → 3,        (Σ_{j<i} g_j)/d_i → 3/4,                  (7)

because `g_i/d_i → 1/4` (the constants `c` and the one-bit selector
vanish after division by `d_i`). Therefore

    (O_i · log2 3 − t_i − d_i)/d_i → 3 log2 3 − 19/4 > 0.         (8)

The strict sign is certified without decimals by

    3^12 = 531441 > 524288 = 2^19.                                (9)

The floor changes the numerator by less than one, so the floored
margin tends to `+∞`: the family lies on precisely the sub-critical
side where an Archimedean digit bound is eventually vacuous.

**Conclusions 4 and 5 (toll activity and the divergent seed
floor).** By construction and L604's adjacent-gap lemma, every block
obeys

    r_i >= 2^{g_i},                                              (10)

which is conclusion 4. Apply L604's seed floor at anchor `i`: with
(6), `A_i <= 1`, and (10), every positive realizer `M` of a prefix
through the next run satisfies the strict bound

    M > F_i − 3,        F_i := 2^{t_i+d_i+g_i}/3^{O_i}.          (11)

Finally,

    F_{i+1}/F_i = 2^{d_{i+1}+g_{i+1}}/3^{d_i}.                   (12)

Since `g_{i+1} >= d_{i+1}/4` and `d_{i+1} >= 4 d_i/3`,
`d_{i+1} + g_{i+1} >= 5 d_i/3`; cubing (12) gives

    (F_{i+1}/F_i)^3 >= (32/27)^{d_i} → ∞,                        (13)

so `F_i → ∞`. Let `N_i` end immediately after the ones of run
`i + 1`. The least cylinder representative `R_{N_i}` is positive (the
word starts odd) and realizes that finite prefix, so (11) gives
`R_{N_i} → ∞`. Prefix compatibility is

    R_{N+1} = R_N + ε_N 2^N,        ε_N ∈ {0, 1},                (14)

so `R_N` is nondecreasing, and the subsequence lower bound upgrades
to `R_N → ∞`, equivalently `β(N) → ∞`; (14) then has infinitely many
`ε_N = 1`, which is the forecast-disagreement conclusion. A fixed
nonnegative integer realizing all prefixes would violate (11), so
none exists. ∎

## How to verify

The proof is on this card; it consumes
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] only for the
positional pd, clearance, and exact H1-iff vocabulary in conclusion
1, and [[theory/g1_tower/L604_toll_transfer_seed_lift/_index|L604]] for the
least-residue floor, the exact seed lift, and the adjacent-gap lemma
in conclusions 4–5. `evidence/main.py` (exit 0 = green; well under
two minutes) checks the five conclusions structurally on ATS0 and
ATS2 through 25 run pairs each — every displayed inequality is
asserted exactly, the sub-critical test holds contiguously from its
first index (pair 20 and 23), and sampled least-prefix
representatives satisfy the lift and the floor — then runs the
adjacent-gap brute audit with its odd-U scope guard and the
fixed-gap falsifier (labeled finite counterexample search). Three
mutation controls (`drop_sign_site`, `inverse_direction`,
`modulus_plus_one`) must exit nonzero. The finite runs are evidence
for the structural steps, never the theorem.

**Consumed rows.**
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] (tier 0,
read live) — the anchor stream, positional pd, closed clearance form,
and the exact H1-iff in its TENDING form.
[[theory/g1_tower/L604_toll_transfer_seed_lift/_index|L604]] (tier 0,
provisional within the authoring subtree) — the least toll residue,
the exact seed lift and floor, and the adjacent-gap lemma. L601,
L602, and L603 carry no weight here; no census cap is consumed.

## What this does NOT establish

A family-level kill of two engineered words (one per `c`, each swept
over every `d_0 >= 24`): it proves nothing about arbitrary
sub-critical H1 schedules and does not clear the universal rank-1
door; it is NOT a divergence statement about integer orbits — it
excludes realizers of two designed words. Every member of the family
selects its gaps from its own toll digits, so nothing here forces
toll activity on an orbit-selected schedule. Nothing about
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]'s truth.

## Current standing

Proved, tier 0 — author-recorded candidate proof; standing is
provisional while
[[theory/g1_tower/L604_toll_transfer_seed_lift/_index|L604]] (tier 0) is
unverified, and propagates its verification state. Independent
fresh-context adversarial verification is owed: the first independent
cycle (the card as it stood on 2026-08-01;
[[theory/g1_tower/L605_toll_selected_subcritical_family/verification_record|verification record]])
returned refuted-as-stated on the evidence surface and the batch
citation rule, the restricted-family mathematics surviving whole, and
moved no tier.

## Known consumers

None yet.

## Roadmap

- [x] Statement, proof on the card, and runnable evidence with three
  firing mutation controls.
- [ ] Independent fresh-context adversarial verification, jointly with
  L604. The first independent cycle discharged
  refuted-as-stated on the EVIDENCE surface plus the batch rule: the
  exact subcritical predicate accepts forced-false decisions at two
  pairs, the checker never independently recomputes the suffix-max
  clearance (a corrupted `Q_i` stays green), a selector count gate is
  decorative, and the declared L604 dependency fails the batch
  citation rule (L604's own row was refuted-as-stated on evidence in
  the same batch); the RESTRICTED-family mathematics itself survived
  the independent attack (see the verification record).
- [ ] OPEN ITEM (repair debt, exact shape): exact-vector assertions
  on the subcritical decisions and selector counts, independent
  suffix-max clearance recomputation in the checker, named firing
  controls each demonstrated red (the `pd_horizon_check.py` pattern);
  the (e) leg clears when L604's row passes a future independent cycle.
- [ ] The parametric wedge upgrade lives on the route page
  ([[research/spine_potential/g1_tower_kill_l527/routes/tracking_dictionary_excess_census/_index|tracking_dictionary_excess_census]]);
  closing its named gaps (effective `d_0`, early-block DIV*) would
  widen this row from the instance to the wedge.

**Next:**

1. Fresh-context adversarial verification of the five-conclusion
   proof against L577's fences.
