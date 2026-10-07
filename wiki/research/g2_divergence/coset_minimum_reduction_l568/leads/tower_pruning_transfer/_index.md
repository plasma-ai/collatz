---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/tower_pruning_transfer
desc: |
  Open lead: L564's completeness mechanism -- least representatives
  monotone down the 3-power tower, so a threshold-pruned census is
  exhaustive -- holds verbatim for the cube-coset family
  M_n(k) = rep_{3^n}(2^{-1}8^{-k}) that L548's F1 weld makes the
  kernel-pointwise end-class object, turning an L564-style pruned
  tower census into a certified windowed-floor generator at
  power-of-three conductors. S-unit transport stays the recorded
  gap. Tier-0 lead material, not probed.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T20:51:23Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/tower_pruning_transfer

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

***

**Status: open.** The center gate's missing object is a repulsion
lower bound on windowed coset minima. At the power-of-three end of
the conductor family the object is concrete:
[[theory/g2_divergence/L548_pointwise_strata_floor_repair/_index|L548's F1
identity weld makes the f=1 kernel-pointwise end-class object, as an
identity and not an analogy, the coset-segment minimum
min_{k_2 in I} rep_{3^{2k_1}}(2^{-1}8^{-k_2}) at its own ladder
conductor 3^{2k_1}]], and
[[theory/g2_divergence/L561_coset_segment_dichotomy/_index|L561's fence says
exactly what is missing there: beyond the constant pointwise floor
M_n(k) >= 4, no conductor-growing lower bound for the minimum over an
arbitrary proper -- in particular short -- segment of k]]. This lead
observes that the corpus already holds, proved on the same cyclic
3-power tower, the mechanism that turns a threshold census into a
theorem for exactly this kind of object, and that no entry in this
collection consumes it.

**The mechanism, proved next door.**
[[theory/wall/wallk/L564_backward_walk_duality_certificates/_index|L564's
completeness clause -- rep_{3^(|s|+1)}(gamma_{as}) >=
rep_{3^|s|}(gamma_s), because the deeper class reduces to the
shallower one, so "a backward tree pruned above a threshold Y
discards no class with representative at or below Y: the pruned
enumeration is exhaustive"]] is what makes that claim's finite census
a theorem rather than a sample (its clause (4): tau >= 55 forces
minpos > 5*10^9 off the two stems, with 55 optimal). L568's own sieve
lemma -- a nonprincipal coset minimum has no nontrivial divisor lying
in <2> -- is the same pruning philosophy at the S-unit end of the
family, though L568's defect record finds that the lemma does not
prove that a search may be restricted to least chain heads only; the
tower end holds only the F1-restricted slice recorded on L564's f1
off-stem census-floor lead -- the family-wide census generator, every
conductor level and every exponent position, has never been built.

**The transfer, stated.** The same monotonicity holds verbatim for
L561's family: reduction modulo 3^n is a homomorphism on units, so
for each fixed k the class 2^{-1}8^{-k} mod 3^{n+1} reduces to
2^{-1}8^{-k} mod 3^n, and

```
rep_{3^(n+1)}(2^{-1}8^{-k}) >= rep_{3^n}(2^{-1}8^{-k}),
```

i.e. M_{n+1}(k) >= M_n(k) for every k. Hence every fixed-window
minimum min_{k in I} M_n(k) is nondecreasing in the conductor level
n, and a census of exponent classes pruned above a threshold Y --
keep at level n exactly the k (mod P_n) with M_n(k) <= Y, extend each
survivor to its three lifts modulo P_{n+1} = 3 P_n -- discards no
exponent whose deeper value sits at or below Y. A finite pruned tower
census therefore certifies, at its deepest level n and every level
beyond, the floor Y on every exponent window whose reduction modulo
P_n misses the surviving set: L564's pruned enumeration re-run with
binary words replaced by exponent residues.

**What the census outputs.** Not L564's two-stem collapse. The family
has its stem -- k == -1 (mod P_n) carries M_n = 4 at every level,
L561's unique full-period minimizer, staying below every threshold
forever exactly as L564's clause (3) stems do -- and
[[research/g2_divergence/coset_segment_dichotomy_l561/leads/coset_is_full_mod9_fiber/_index|the
full-fiber lead's counting identity makes the survivor count below a
fixed threshold level-independent (about 2Y/9 exponent residues, each
value attained once per period)]], so the pruned tree neither empties
nor explodes: it tracks a sparse fixed population of surviving
exponents walking down the tower. The certified output is positional
-- which windows the survivors enter -- which is precisely the
visitation question the full-fiber lead relocates the open direction
to, and the windowed statement's exclusion of the stem is the same
shape discipline as L564's off-stem qualifier and this claim's pinned
offset-windowed form.

**Nearest recorded ground.** The
[[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_minimum_bound/_index|windowed_minimum_bound
door's opener "the prime-power analog at 3^tau (mechanical,
unblocks the kernel side)"]] names the conductor family but neither
L564's mechanism nor L561's coset;
[[research/g2_divergence/coset_segment_dichotomy_l561/leads/character_sum_long_window_law/_index|the
character-sum long-window lead caps the same orbit from above --
equidistribution past a crossover window length -- and cites L564
only as a passing from-below complement]]. This entry supplies that
from-below half as a mechanism: monotone floors certified level by
level, complementary to the long-window cap. Nearest of all,
[[research/wall/wallk/backward_walk_duality_certificates_l564/leads/f1_off_stem_census_floor/_index|the
f1 off-stem census-floor lead transfers clause (4) through L548's F1
identity to floor M_{2k_1}(k_2) at positions k_2 <= 9 and re-reads
clause (2) as conductor transport on the F1 family -- the
F1-restricted case of the transfer stated here, and exactly what
upgrade step (ii)'s census would certify at those positions]].

**Honest fence.** The gate's object lives at S-unit conductors, and
L548's own fence stands: 3^{2k_1} is never |2^A - 3^K|, and <8> has
index 3 in <2>, so no weld of the tower family to the S-unit family
is asserted. A certified tower floor pays the f=1 kernel-pointwise
residual directly; conductor transport to S-units remains the
recorded gap. And a census certifies floors, never growth: a
floor-growth law along the tower is the upgrade's third step, not
this observation. Nothing here proves or implies anything about
Collatz divergence.

**Chains toward.** A conductor-growing windowed floor at 3-power
conductors is a first inhabitant of the windowed coset-minimum genre
whose missing lower bound is
[[research/spine_potential/g2_prime_top_density_kill_l528/doors/coset_minimum_gate/_index|L528's
coset-minimum center gate, where one repulsion increment would advance
three programs together only through an inventory theorem that is not
proved]], and the same genre bears on
[[research/g2_divergence/carry_four_gap_reduction_l566/doors/coset_coherence_inequality/_index|L566's
coset-coherence gap on the CARRY carrier, tied to the windowed bound
only through L567's conditional transfer, not by a one-object
identity]] -- navigation only, with the S-unit transport gap fenced
above.

**Sign-site.** Both endpoints are plus-map objects with the +1
carried exactly: L564's gamma_w is the odd step's affine carry read
at the 3-adic exit, and L561's clause (e) retains the same +1 in the
carry identity 2^e M_n(k) = 1 + 3^n t. The transfer inherits the plus
map; the minus mirror is out of scope.

**Upgrade.** Three steps, in order. (i) State and prove the
tower-monotonicity and pruning-completeness lemma for the cube-coset
segment family modulo 3^n -- one page of unit-group arithmetic,
L564's clause (2) transposed. (ii) Run the certified threshold census
and produce the windowed-floor table with exponent witnesses,
extending the f1 lead's recorded k_2 <= 9 floors to every position.
(iii) Extract a floor-growth law along the surviving-exponent walk --
[[research/wall/wallk/backward_walk_duality_certificates_l564/leads/walk_survival_reformulation/_index|L564's
walk-survival reformulation lead, which re-reads that claim's census
minimum as the survival record of one deterministic walk]], is the
template for what the surviving exponents should become here.
