---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/ifs_finiteness_reformulation
desc: |
  Reformulation lead (equivalent): the canonical-cell kill is
  equivalent to the attractor V of the 2-adic IFS {(8z-4)/9,
  (16z-8)/27} meeting Z_{>=1} finitely; the finiteness upgrade
  survived two-leg hostile verification (tier-0 grading;
  evidence/fd3_finiteness_probe/), so INEFFECTIVE finiteness
  suffices and the entry is route-shaped. Opens the Erdos-ternary
  genre; covering certificates audited through 2^60 (324,156
  leaves); the missing input is a uniform cross-rung finiteness
  statement. Tier 0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-08-01T05:19:25Z
updated: 2026-10-07T20:53:12Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/ifs_finiteness_reformulation

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/ifs_finiteness_reformulation/evidence/_index|evidence/]]: Covering-certificate evidence: price-then-construct-then-verify a
324,156-leaf exact congruence certificate excluding [4, 2^60] from
the IFS attractor, an implementation-independent audit, and the
twin sign-site control. Exit 0 = green; under a minute. Beside it,
fd3_finiteness_probe/ carries the hostile-verification record of
the finiteness-upgrade paragraph.

***

**Reformulation lead, tier 0 (author-recorded). Implication direction:
EQUIVALENT** (to the canonical-cell kill — the depth-{2,3} unit-gap family
face of L528, the cell where
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/_index|confinement_digit_ledger]]'s
I.5 identification is two-way). **Bridge obligation: near zero.** The
restatement is an exact unrolling of the ledger I.1; the single genuinely new
deductive step is the finiteness upgrade below, which has survived two-leg
hostile verification at tier-0 grading — the discharge and its evidence legs
are recorded at upgrade item 1.

## The frame

Work in `z = ν + 1` coordinates. Inverting one block
(`z_{j+1} = (3^{d_j}z_j + 2^{d_j})/2^{d_j+1}`, I.1's proof) gives the two
branch maps

    Φ_0(z) = (8z − 4)/9     (ε = 0, d = 2)
    Φ_1(z) = (16z − 8)/27   (ε = 1, d = 3)

Both are contractions of `Z_2` (`|8/9|_2 = 2^{−3}`, `|16/27|_2 = 2^{−4}`)
AND of `R` (ratios 8/9, 16/27) — the same rational maps contract in both
completions. Let `V` be the attractor in `Z_2` and `z(ε)` the coding-map
limit (starter-independent). Unrolling the affine composition reproduces I.1
exactly: `z(ε) = −Σ_j 2^{p_j} 3^{−D_{j+1}}`, so `V = {1 + ν(W_ε)}` — bridge
price zero. I.5 in this frame: **the family kill holds iff
`V ∩ Z_{≥1} = ∅`** (a finite-support seed is a positive integer in `V`;
membership with `z ∈ Z_{≥1}` is exactly "all block depths of `z − 1` stay in
{2,3} with unit gaps forever").

**Exact structure (each machine-checked; `evidence/`):**

- **Branch separation (open-set condition, exact):** `Φ_0(Z_2)` has `v_2 = 2`
  identically, `Φ_1(Z_2)` has `v_2 = 3` — disjoint clopen images, matching
  `d_0 = v_2(z)`.
- **Bi-Lipschitz coding law (exact identity):** for codes first disagreeing
  at block `j`, `v_2(ν(ε) − ν(ε′)) = N_j + 2` EXACTLY (the `j`-th ledger
  terms differ by `2^{N_j+2}3^{−D_j−3}`; all later terms have
  `v_2 ≥ N_j + 5`). So `ε ↦ ν` is bi-Lipschitz Cantor → `Z_2`; `V` is a
  perfect compact set of Hausdorff dimension `s*` solving
  `8^{−s*} + 16^{−s*} = 1` (`s* ≈ 0.2878`).
- **The real attractor is strictly negative:** `Φ_0` fixes `−4`
  ([[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]]'s `(110)^∞` realizer
  `ν = −5`), `Φ_1` fixes `−8/11`, and `[−4, −8/11]` is invariant under both
  maps (exact rationals). Every REAL coding limit lies in `[−4, −8/11]`.
- **Coherence check:** for an eventually periodic code the composed
  contraction has ONE rational fixed point, so real and 2-adic limits
  coincide; the real limit is negative; hence no positive realizer — a
  one-line re-derivation of L260-T2's restriction to the family (recorded
  as a coherence check of the frame, never as new ground; L260 holds at
  tier 0 read live).

## The finiteness upgrade (the attack-surface change; the only new step)

> `V ∩ Z_{≥1} = ∅  iff  #(V ∩ Z_{≥1}) < ∞`.

Nontrivial direction: an integer `z ∈ V ∩ Z_{≥1}` realizes its code
(cylinder uniqueness, I.3); every tail `σ^J ε` is again admissible and its
block anchor `z_J` is an integer member of `V` — tail membership supplied
by I.3's cylinder packets + actual-orbit closure + I.1's block formula
applied to the tail orbit (equivalently, with no orbit at all, by the
coding-shift identity `z(ε) = Φ_{ε_0}(z(σε))` and branch injectivity),
anchor integrality and depth determinism by I.4's hop formula
`z_{j+1} = (3^{d_j}a_j+1)/2`, whose hypothesis seed is the odd
`x_J = z_J − 1`, never the even anchor itself; the block map is strictly
increasing (`(9z+4)/8 > z`, `(27z+8)/16 > z`), so `{z_J}` are infinitely
many DISTINCT members of `V ∩ Z_{≥1}`. Contrapositive: finiteness forces
emptiness. (The entry's one deductive obligation — survived hostile
verification; the discharge and its evidence legs are recorded at upgrade
item 1 below.) Consequence: **ineffective finiteness suffices** — the kill
consumes no constants; no effective engine is proposed anywhere in this
frame.

## The foreign shelf, with measured advantages and one corrected claim

The genre opened is Erdős-ternary finiteness — "a structured p-adic
self-similar set meets a countable arithmetic set finitely": Erdős's ternary
conjecture (open since 1979); Lagarias, *Ternary expansions of powers of 2*
(J. London Math. Soc. 2009), framing `{2^n}` against a 3-adic Cantor set;
Dimitrov–Howe's joint-covering finite-check (arXiv:2202.13256);
Abram–Lagarias on multiplicative translates of 3-adic Cantor sets. (These
attributions are frame-setting from recorded searches; none is load-bearing
and none is consumed.) Advantages this instance holds over the printed one,
each exact:

- **(i) Thinness:** `dim V = s* ≈ 0.2878` versus `log2/log3 ≈ 0.6309`; the
  per-level census is `3/16` per block against their `2/3` per digit — the
  demand outruns the supply by ≈ 2.4 bits per block here versus ≈ 0.58 bits
  per digit there.
- **(ii) Self-map with growth:** the enemy is a whole strictly-increasing
  forward orbit of integer points inside `V`, not one sporadic point — I.4
  determinism plus the exact anchor law pins every rung to one seed. In
  Erdős-ternary the ×2 map EXITS the Cantor set.
- **(iii) CORRECTED by probe: the 3-adic leg is exact but automatic.** Both
  rigidities are handed over per rung (`v_2(z_J) = d_J`;
  `v_3(z_J − 1/2) = d_{J−1}` from pure algebra) — but on every integer
  cylinder occupant the 3-adic identity holds AUTOMATICALLY (every
  noninitial tail is `2 (mod 3)`), so it supplies NO pruning: the
  Dimitrov–Howe-style *joint* compression is absent in this instantiation,
  and any successful finite certificate is purely 2-adic (probe evidence
  below, 5,689,943 exact 3-adic identity checks). The advantage that
  survives is the rigidity as a STRUCTURAL datum for a uniform argument,
  never as a covering-system discount.
- **(iv) Ineffectivity licensed** (the upgrade above).

## Covering-certificate evidence (bounded range; `evidence/`)

The cover-pricing question was tested before construction and the finite
target survives: an exact prefix-free certificate with **324,156
congruence-cylinder leaves** (deepest leaf 25 blocks) excludes every integer
`z ∈ [4, 2^60]` from `V`. Each leaf is one residue class modulo a power of
two, disjoint from the interval; the leaves tile all `2^25` code-prefix
units exactly. At depth 12 all 4,096 cylinders remain live with
2,176,782,336 occupants in range (the finite-cylinder pre-kill is respected,
not bypassed); pruning begins at depth 16 and completes at depth 25
(active-cylinder counts at depths 20–25: 3370, 665, 134, 26, 4, 0). An
implementation-independent auditor — reconstructing every residue from the
finite deposit sum, never from the constructor's formulas — checked all
leaves, 6,014,099 forward hops, the lattice-disjointness of every leaf, and
the exact tiling. Deepening: 878,597 leaves through `2^65` (also audited);
the exact price crosses `10^6` at `2^66` (1,072,243 leaves); the observed
log-count slope is close to `s* ≈ 0.2878` (computational observation, not a
complexity law). The corpus real-interval `N_occ/2` cover-pricing floor does
not price these leaves — that lemma concerns real intervals against a
fixed-spaced lattice, whereas these are 2-adic residue cylinders of varying
modulus; the exact tree count is the lawful price. At depth 24 only four
occupants of `[4, 2^60]` remain; all four fail at the next block (tail
valuations 0,0,1,0). **Limitation, stated plainly:** finite certificates
grow with the tested range and prove nothing at infinite scale; this
evidence supports the reformulation's tractability at bounded range and
simultaneously prices its next step as a uniform, cross-rung arithmetic
finiteness input — not more local joint-cover bookkeeping.

## Lens

- **Sign-site:** the translation `−2^d` in the inverse branches — the
  even-step deposit. Delete it and the frame's entire content (attractor
  strictly negative, real/2-adic decoupling on any enemy) evaporates.
- **Twin:** the conjugation flips the translations (`(8z+4)/9`,
  `(16z+8)/27`); the twin real attractor is `[+8/11, +4]` and the twin
  all-zero code sums to `z = 4` exactly — the twin cycle `{5,7,10}`: the
  twin's `V ∩ Z_{≥1}` is INHABITED. The certificate mechanism respects
  this: on the twin the all-zero cylinder is `+4 (mod 8^j)` at every depth
  and never dies, while the plus-lane all-zero cylinder first misses
  `[4, 2^60]` at depth 21 (control checked through depth 64). The frame
  spends the sign; it does not transport. The finiteness upgrade consumes
  it at exactly its strict-increase step: the plus increments are
  `(z+4)/8` and `(11z+8)/16`, positive on all of `Z_{≥1}`, while the twin
  depth-2 increment is `(z−4)/8`, vanishing at the inhabited `z = 4` —
  the transported schema fails there with an integral witness, and the
  twin's global cardinality is neither needed nor claimed.
- **Ghost (L34, tier 1 read live):** `V` is built from the concrete
  deposits of one 2-adic object; the ghost carries no seed, no `ν`, no
  attractor — a mechanism phrased on `V ∩ Z` cannot run on it.

Distinctness note: this is not an approximant route — the reformulation
consumes INEFFECTIVE finiteness, so it is disjoint from the lacunary/
truncation closures recorded on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/carry_nonstabilization_principle/_index|carry_nonstabilization_principle]]
(those close rational-approximation lanes; this frame never builds an
approximant).

## What would upgrade this lead

1. Independent hostile verification of the finiteness upgrade paragraph
   (the entry's one deductive obligation) — surviving it, the entry is
   route-shaped with the uniform finiteness input as its posed sub-problem.
   **Discharged at tier-0 grading** (same-chain grading; never a tier
   promotion — the entry stays tier 0). The paragraph survived all five
   pre-registered hostile attacks — membership transport at every tail,
   anchor integrality and positivity, distinctness under arbitrary branch
   mixing, twin control, citation fidelity — on two evidence legs: a
   refute-first verification record with an exact bounded computation
   ([[research/spine_potential/g2_prime_top_density_kill_l528/leads/ifs_finiteness_reformulation/evidence/fd3_finiteness_probe/_index|evidence/fd3_finiteness_probe/]]:
   the verdict document beside the machine-checked probe, exit 0), and an
   independent re-derivation of the five attacks from I.1/I.3/I.4 read
   directly on
   [[research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/_index|confinement_digit_ledger]].
   The one repair found — a compressed citation, no mathematical gap — is
   folded into the paragraph's attribution above. With the discharge the
   entry is route-shaped: the posed sub-problem is item 2's uniform
   cross-rung finiteness input; re-shelving under `routes/` belongs to the
   owning program.
2. A uniform cross-rung argument consuming the structural data the probe
   validated (strictly-increasing integer anchors, exact per-rung
   rigidities, thinness `3/16` per block) — the named missing mathematics,
   of Erdős-ternary difficulty CLASS but not difficulty INSTANCE (the
   adaptivity/hop identity and anchor pin that the printed problem lacks
   are supplied here by I.4 and the anchor law).
3. Any integer point of `V` beyond the audited range would refute the
   reformulation's target outright (`evidence/` frontier data locates the
   four deepest near-survivors below `2^60`).
