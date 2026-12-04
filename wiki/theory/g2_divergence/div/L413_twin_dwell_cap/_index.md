---
name: theory/g2_divergence/div/L413_twin_dwell_cap
desc: |
  L413 (the twin dwell cap at full L343 strength): for the 3n-1
  map, dwell-_j(x) <= 2 L*(j) - 1 for every odd x in B_j and every
  j >= 2, or the run is eventually periodic (inhabited {5, 7} at
  j = 2) -- the SAME constant as the plus map. The refuted
  injectivity transposition is replaced by the chain-avoidance
  lemma: the backward chain of the twin cut avoids the width-1/4
  fold window through law depth (exact integers to j = 4499, all
  j >= 95 via L328). Proved; map: 3n-1 twin of T.
tags: []
sources: []
id: L413
statement: |
  The twin map T-(x) = (3x - 1)/2 for odd x, x/2 for even x;
  j >= 2, B_j = [2^j, 2^{j+1}); dwell-_j(x) = the number of odd
  points (x included) the T--orbit of odd x in B_j produces in B_j
  before first leaving it; E_min and L*(j) = ceil(2(j+1)/3) + 1
  exactly as on L343 (L* is map-independent). The twin cut is
  gamma- = (2^{j+2} + 1)/3, the twin block circle map is
  f = (3u - 1)/2 on [2^j, gamma-), (3u - 1)/4 on
  [gamma-, 2^{j+1}).
  (a) THE FOLD WINDOW (the sign's exact geometry): the branch
  images overlap on W_j = [3 2^{j-1} - 1/2, 3 2^{j-1} - 1/4), of
  width exactly 1/4 -- f is 2-to-1 exactly on W_j; for s = +-1 the
  sign identity inf f_s(R1) - sup f_s(R2) = s/4 makes the plus map
  a width-1/4 GAP (free injectivity, cut chains can only die) and
  the twin a width-1/4 FOLD (cut chains can only branch); and
  gamma- in W_j iff 2^j <= 5 iff j = 2 -- the cycle-hosting block
  is exactly the block where the cut is born inside its own
  window.
  (b) THE CHAIN-AVOIDANCE LEMMA (the injectivity repair): for
  every j >= 3 the backward chain of gamma- (the unique
  f-preimage path) stays in-block and outside W_j at every depth
  k <= L*(j) - 2, so the level-m cut sets satisfy |S_m| <= m + 1
  for every m <= L*(j) - 1 -- exactly the cardinality the counting
  law consumes. A window hit at depth k would force
  ||(k+2) log2 3|| <= (3(k+2) - 2) 2^{-(j+2)} (the window-hit
  price: Archimedean smallness bought by the 2-adic width 1/4
  against block scale 2^j); the price is refuted import-free for
  every 3 <= j <= 4499 (exact integer chain walk plus a j-uniform
  Diophantine table to q = 3001), and for ALL j >= 95 by the named
  effective irrationality measure L328 (10th-power certificate
  with base j = 95, true crossover, and a step certificate) --
  L328's provenance grade travels with that leg. LAW-DEPTH
  avoidance is the true form: the chain's first window hits
  t_j = 0, 35, 101, 52, 86, 460, 303, 1487, 1871, 2681
  (j = 2..11) all sit far above L*(j) - 2, and all-depth avoidance
  is FALSE.
  (c) THE TWIN DWELL CAP at full L343 strength: for every j >= 2
  and every odd x in B_j, dwell-_j(x) <= 2 L*(j) - 1, OR
  dwell-_j(x) is infinite and the T--orbit of x enters a cycle
  whose odd points all lie in B_j. The periodic branch is
  INHABITED: at j = 2 the odd block points {5, 7} form the twin
  in-block cycle, and a distinct-values twin orbit has no odd
  point in B_2 at all. Proof: the twin counting law
  N-_j(L) <= 2^{j - E_min(L)} + L (j >= 3, infinite-dwell points
  included) via (b)'s cut-set bound, integer no-11, arc
  realization, and twin Terras pinning; linearization
  N-_j(L*) <= L*(j); then L343's suffix composition verbatim.
  (d) COROLLARIES on distinct-values twin orbits: per-run dwell
  <= 2 L*(j) - 1 <= (4/3)(j+1) + 4 = O(j); per-block hover ledger
  <= L*(j)^2; hover mass at the SAME certified constants as L343
  (K1 = 1385/98 < 15, K2 = 787/98 < 9 -- the series depend only on
  the map-independent L*); the run-mass shape
  sum_runs dwell 2^{-j(run)} <= sum_j (2 L*(j) - 1) R_j 2^{-j};
  and in-block twin cycle sparsity: for j >= 3 at most
  N-_j(L*) <= L*(j) = O(j) odd points of B_j lie on in-block
  T--cycles, unconditionally [map: 3n-1 twin of T; the plus-map
  dwell cap and the sign-blindness mechanism kill are L343]
status: proved
tier: 0
depends_on:
  - L328
  - L343
created: 2026-07-24T17:20:00Z
updated: 2026-12-04T02:10:50Z
---

# theory/g2_divergence/div/L413_twin_dwell_cap

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L413_twin_dwell_cap/_proof|_proof]]: The twin (3n-1) dwell cap proved at full L343 strength: the fold
window (the sign's exact geometry, width 1/4, overlap not gap),
the chain-avoidance lemma replacing the refuted injectivity
transposition (the backward chain of the twin cut avoids the fold
window through law depth -- exact integers to j = 4499, all
j >= 95 via L328), the twin counting law and linearization, the
suffix composition, and the corollaries at L343's own constants.

[[theory/g2_divergence/div/L413_twin_dwell_cap/evidence/_index|evidence/]]: Machine evidence for L413: exact fold-window geometry and the s/4
sign identity, the cut chain walked in integer form through law
depth with a full-preimage-set cross-check, the j-uniform
Diophantine table covering every block to j = 4499 import-free,
the L328 closure certificates, the first-hit receipts, the
exhaustive twin census with cycle detection and the {5, 7}
inventory, and a falsifier control. Exit 0 = green.

***

**Significance.** The 3n-1 control instrument at full strength --
the twin half of the dwell-cap pair. Every j-uniform fixed-width
machine is provably sign-blind
([[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]](d):
the carry tables of the two maps are negation-conjugate with
literally equal path counts), so any DIV instrument that consumes a
dwell cap needs to know what the TWIN's cap costs -- an instrument
whose certificate silently asserts the same bound for 3n-1 must not
claim more than the twin can pay. This claim prices it exactly: the
twin cap holds at the SAME constant 2 L*(j) - 1 as the plus map,
but where the plus map gets its counting law free (a width-1/4 gap
between the branch images makes the cut set a chain that can only
die), the twin pays in Diophantine coin -- the branch images
OVERLAP by width exactly 1/4, the cut set is a tree that can only
branch, and the non-branching of the cut chain through law depth is
bought by lower bounds on ||q log2 3|| (import-free through
j = 4499; via
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] for all
j >= 95, its provenance grade traveling). The sign identity
inf f_s(R1) - sup f_s(R2) = s/4 is the entire sign-dependence of
the finite-branch geometry, and the j = 2 receipt (gamma- in W_j
iff 2^j <= 5) makes the {5, 7} cycle block structural: the twin cut
is born branching exactly in the block the counting law can never
own. There is no known import-free proof of the chain avoidance for
all j: the trivial |3^q - 2^p| >= 1 bound reaches only
q <~ 0.63 j while the law consumes q <= L*(j) ~ (2/3) j -- a
genuine 5.7-percent exponent gap; any effective irrationality
measure closes it past an explicit crossover in j, a crossover
inside the import-free range j <= 4499 suffices, and L328's 14.3
crosses at j = 95.

**How to verify.** [_proof.md](_proof.md) is self-contained given
L343's page: the fold-window theorem (one-line endpoint algebra),
the four sign-blind lemma transpositions, the cocycle/distortion
lemmas and the window-hit price (with the certified rational
1/ln 2 < 13/9), the two-leg chain-avoidance theorem, the counting
law, and the suffix composition. `evidence/main.py --quick` (~0.5
s) exercises every leg: exact fold-window geometry for both signs,
the direct chain walk to j = 300 (full mode: j = 2000) in pure
integer form, the independent full-preimage-set cross-check, the
j-uniform Diophantine table q = 2..3001 covering every block to
j = 4499, the L328 closure certificates (base j = 95, crossover
honesty at j = 94, step certificate), the first-hit receipts, the
exhaustive twin census with cycle detection to j = 12 (full: 14),
and a falsifier control. L343's evidence independently censuses the
twin cap and the {5, 7} inventory to j = 18.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L413 as the twin instrument of its dwell-cap closure: the 3n-1 dwell
cap that prices what every sign-blind certificate silently asserts,
with its inhabited periodic branch excepted by name]].

**Current standing.** Recorded by its author in this corpus; tier 0
until an independent fresh-context adversarial verification
re-earns the scrutiny grade. Honest scope, load-bearing: (1) the
periodic branch is inhabited ({5, 7} at j = 2) -- consumers needing
constant-parity twin/plus comparisons must except j = 2 BY NAME;
(2) j = 2 is outside the counting law forever (the chain is born
branching -- T1(v)), structurally, not as an artifact; (3) the cap
is in-block and says nothing about the spray residual (S) -- entry
counts remain the sole DIV residual on the twin side exactly as on
the plus side; (4) the constant is not claimed sharp (census truth
in range: max finite twin dwell <= L*(j), saturating exactly at
j in {4, 10} -- x = 21 in B_4, x = 1029 in B_10); (5) for j >= 4500
the claim rides L328's leg alone, and L328's provenance grade
(load-bearing, primary-confirmed: Rhin 1987 carded and read
direct) travels with every such consumption; (6) whether any in-block twin
cycle exists for j >= 3 is not settled by this claim's own tree
(census-clean to j = 18 in this corpus's evidence; the sparsity
corollary bounds any inhabitant count by L*(j)). Item (6) is
answered outside this claim's tree:
[[theory/g0_cycles/L368_locked_block_exclusion/_index|L368]](vi) proves,
unconditionally and uniformly in j at its recorded tier 0
(author-recorded), that the only in-block cycles of the 3n-1 twin
are {1} in B_0 and {5, 7} in B_2 -- no in-block twin cycle exists
for any j >= 3. Consumed alongside this claim, that twin rigidity
empties (c)'s eventually-periodic alternative per run for every
j >= 3 (the dwell cap holds outright there), collapses (d)'s
in-block twin cycle sparsity bound L*(j) to zero, and certifies
that the j = 2 exception list every consumer of the L343/L413 pair
must name is complete.

**What this claim does NOT assert.** No twin analog of L330's
run-mass identity is claimed, so the plus side's reciprocal-floor
cashing of the run-mass shape has no twin counterpart here. The
Padovan-fallback route to a weaker import-free twin cap
(exponent 7/25, via L329-shaped word counts) is NOT part of this
claim and is not filed in this corpus. Nothing here decides whether
the twin's inhabited cycle branch has occupants beyond {5, 7}.

## Roadmap

- [ ] Tier 1: the independent fresh-context adversarial
  verification that re-earns the scrutiny grade has not run.
- [x] Whether any in-block twin cycle exists for j >= 3 is
  answered in the negative by
  [[theory/g0_cycles/L368_locked_block_exclusion/_index|L368]](vi), whose
  twin rigidity inventories the in-block cycles of the 3n-1 twin
  as exactly {1} in B_0 and {5, 7} in B_2, unconditionally and
  uniformly in j (tier 0 there, author-recorded); this claim's own
  census stays clean to j = 18, and the sparsity corollary's bound
  L*(j) is superseded by zero for j >= 3.
- [ ] The evidence page gives the rerun line as bare `python3 main.py` from
  the evidence folder. `main.py` imports the shared `tools` package, so that
  line runs only where the repository environment is active. Giving it as
  `uv run --no-sync python <path to main.py>` from the repository root, as
  L325's evidence page does, would close this.

**Next:**

1. Adversarial verification -- the twin instrument prices what
   every sign-blind dwell certificate silently asserts, so DIV
   consumers will lean on it.
2. Harden the j >= 4500 leg: the claim rides L328 alone there
   (provenance primary-confirmed on L328's card); any effective
   irrationality measure whose crossover falls inside the
   import-free range closes the genuine 5.7-percent exponent gap,
   so improving L328's provenance -- or landing a second measure --
   de-risks the leg.

## Research

Approaches and exploratory work concerning L413 are collected in
[[research/g2_divergence/div/twin_dwell_cap_l413/_index|its research collection]].
