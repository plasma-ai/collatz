---
name: research/g2_divergence/b1/asymptotic_size_floor_l83/leads/kl_certificate_nexus
desc: |
  Open lead: the certificate nexus -- one exact-rational feasible
  point for the Krasikov-Lagarias LP at k = 3 (9 principal
  variables, the classes m = 2 mod 3 modulo 27) settles three debts
  at once: it discharges part (c)'s provenance flag at the
  certified-variant grade, supplies the certified lower bound L175's
  dormant kl_separation door waits on (modulo L148's identity door),
  and hands that identity a certified anchor. The machinery is
  proven in-tree (L137, L282, L278); k = 11 recovers 0.84 certified.
  Not probed.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T22:29:16Z
---

# research/g2_divergence/b1/asymptotic_size_floor_l83/leads/kl_certificate_nexus

[[research/g2_divergence/b1/asymptotic_size_floor_l83/leads/_index|..]]

***

**Status: open.** Author-recorded navigation, its load-bearing quotes
read off the live corpus pages and the held source; the literature
values are tier-0 context, and nothing here asserts standing.
On 2026-10-07 this page's k = 3 and k = 11 system sizes, its account
of the paper's appendix, and its L175 gap and warrant wording were
corrected against the held preprint, the exact_lp_certification door
and L175's card, and its certified bar was corrected from L104's 27/64
to L191's 41/64.

**Where it points.** Three cards in two areas -- this claim and
L148 on the b1 ladder, L175 on the wall -- wait on one finite
certificate, and the machinery to produce it is already proven three
times elsewhere in the tree (models_computation, g0_cycles, and this
area's div lane). Feasibility of a linear program is a finite
certificate -- "a single rational feasible point checked against
finitely many linear inequalities", as
[[research/g2_divergence/b1/asymptotic_size_floor_l83/doors/exact_lp_certification/_index|this
claim's own exact_lp_certification door]] records -- and one
exact-rational feasible point for the Krasikov-Lagarias linear
program at k = 3 (9 principal variables, one per class mod 3^3 with
m = 2 mod 3; the general program is printed as (2.7)-(2.14) on
pages 4-5 with index conflicts that the door requires reconciled
before a certificate supports the import, and the appendix on
pages 18-20 prints only the k = 2 difference inequalities and the
different L_2^EL program) settles three debts at once:

- **This claim's provenance flag, at the certified-variant grade.**
  A k = 3 certificate would give (c) a certified variant -- on (c)'s
  divergence hypothesis, at an exponent at most gamma_3 ~ 0.6113 --
  that stays below the 41/64 = 0.640625 of
  [[theory/g2_divergence/b1/L191_b_floor_theta4/_index|L191, the
  certified in-corpus bad-set floor, which needs no divergence
  hypothesis]]; the door records k = 4 (printed gamma_4 ~ 0.6891) as
  the least rung whose certificate would raise that floor, so k = 3
  is the cheap test of the harness rather than a new floor.
- **L175's missing bound, modulo one identity.**
  [[research/wall/format/windowed_format_infeasibility_l175/doors/kl_separation/_index|L175's
  dormant kl_separation door]] reopens the day a certified lower
  bound on the untruncated level-3 Perron value exceeding 0.6102
  lands anywhere in the tree: the published gamma_3 = 0.6112620 sits
  at least 0.0010620 above the certified windowed ceiling (exactly
  that far above its bracket's upper end 0.6102) of
  [[theory/wall/format/L175_windowed_format_infeasibility/_index|L175,
  whose K-L separation consequence is arithmetic on the quoted
  constant, carrying no warrant of its own]]. A
  certified k = 3 feasible point at rational lambda' with
  log2 lambda' > 0.6102 bounds the published constant's defining
  expression from below -- the 0.0010620 gap is exactly the
  perturbation budget a rational point must not spend -- and what
  remains is the identity connecting that expression to the
  untruncated operator's spectral radius, which is the next item's
  door.
- **A certified anchor for that identity.**
  [[research/g2_divergence/b1/kl_ladder_rung3_l148/doors/untruncated_advance/_index|L148's
  untruncated_advance door]] conjectures "untruncated C-native
  supremum = K-L gamma_k", whose k = 3 data point is that same
  0.611262 -- agreeing to six decimals with the printed 0.6112620,
  against the untruncated supremum computed on
  [[theory/g2_divergence/b1/L148_kl_ladder_rung3/_index|L148, the certified
  k = 3 rung whose float decomposition puts most of its ~0.029 gap
  below that supremum (~0.0268) in the advanced-term truncation]].
  Both sides of that comparison are floats today; a certified
  K-L-side point at rational lambda' gives a certified lower bound
  log2 lambda' on the K-L side (the supremum gamma_3 itself), not its
  value, so the identity's K-L side stays a float above that bound.

**What it rests on.** The certification machinery is proven in-tree,
three times, in claims that never touched this ladder:

- [[theory/models_computation/L137_macro_step_cone/_index|L137's committed
  certificates were produced by an exact rational simplex (Bland's
  rule) and its evidence verifies the on-disk Farkas duals
  simplex-free]];
- [[theory/g0_cycles/L282_degree2_quadratic_alias_verdict/_index|L282's
  verdict pattern is float-LP-proposes /
  exact-Motzkin-reconstruction-decides, over Q(L3)]];
- [[theory/g2_divergence/div/L278_welded_lp_feasibility_verdict/_index|L278
  committed 28 exact-rational LP feasibility certificates, each
  checked against every serialized row]].

The literature side is tier-0 context: I. Krasikov and J. C.
Lagarias, "Bounds for the 3x+1 problem using difference
inequalities", Acta Arith. 109 (2003) 237-258 (arXiv:math/0205002)
-- Table 2 (printed page 16) for the gamma_k ladder and the k = 10, 11
attribution to D. Applegate's numeric computation, pages 3-5 for the
program, the appendix (pages 18-20) for the k = 2 difference
inequalities and the L_2^EL program
([[../library/krasikov_lagarias_2003_bounds_difference_inequalities/krasikov_lagarias_2003_bounds_difference_inequalities.pdf|the
held source on the analytic shelf]]).

**Chains toward.** G2' via the bad-set size-floor ladder: a
nonempty-B size floor is density ammunition for the top-density
front --
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528, the
G2' kill shell whose body names density facts as what a killer
consumes as ammunition]] -- and on this ladder the corpus's
verify-by-re-running discipline currently stops exactly at the
numeric-LP-grade constants this lead would retire. Possibility, not
standing: no density-clash composition is filed, and the lead
asserts only that a certified-grade floor is ammunition a downstream
killer can consume without inheriting the provenance flag.

**What would upgrade it.** Run the L137/L282 harness genre -- float
LP seeds, rational perturbation, exact Fraction verification -- on
the reconstructed K-L inequality system at k = 3, and commit the
rational feasible point as an evidence asset under the
exact_lp_certification door: that executed probe would make this a
developed route. Then decide k = 9/11: 3^10 = 59049 principal
variables at k = 11 (one per class mod 3^11 with m = 2 mod 3) --
"this is work, not a wall" per the door -- recovers the record 0.84
exponent at certified grade.

**Fences.** Navigation only: nothing consumed, no statement touched,
no probe run; the three-debt reading rests on the quoted door and
roadmap prose of the endpoint cards as they stand.
