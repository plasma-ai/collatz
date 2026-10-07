---
name: research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument
desc: >-
  Route: prove (DECAY) via carry-ensemble collision flatness through
  L568(1)'s zero-run dictionary. The uniform (F-2adic) depth-flatness
  input is falsified-as-probed with a machine-audited candidate
  obstruction (collision excess 2^{(0.0528+o(1))g}); the live remainder
  is exact — a fixed-weight lemma restores conditional flatness with
  polynomial support loss, and the open bridge is a weight-tilted
  completion inequality whose main term still implies (DECAY); the
  archimedean/moment leg is untouched.
tags: []
sources: []
status: open
created: 2026-07-31T18:40:17Z
updated: 2026-10-07T21:01:58Z
---

# research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/_index|..]]

[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/evidence/_index|evidence/]]: The route's probe record and audits. Exact enumerations refute the
uniform (F-2adic) depth-flatness input (DP-exact through g=200); the
prefix-code/Hamming-tail obstruction memo survives an independent
four-leg adversarial audit; the LTE-only reconstruction and the
literal (-1)^v twist are refuted exactly; the fixed-weight lemma and
weight-divergence factorization isolate the repair fork. main.py
regenerates all five verdicts in a temp copy and checks their
expected fields.

***

**Target.** The financing residue (DECAY) on
[[research/g2_divergence/ks_mass_closing_composite_l565/routes/st_free_charge_financing/_index|the ST-free financing route]]:
`N_j(g, non-dipping, cheap) <= 2^{j-cg}` for some `c > 0` above the capacity
crossing. Section (D) there shows the exits-per-word factor saturated at `2`
on the whole class, so a census of the (admissible words) x (exits-per-word)
shape must draw any decay from an admissible-word count, which no filed row
supplies; this route is the non-census replacement. Tier-0 lead language
throughout; no claim of record is made here.

**Mechanism.** Two steps, both census-free.

1. *Reframe.* The growing term `2^{4.768+1.50658g}` in L341(v) is the union
   bound over admissible cheap words, each charged the `+1` half of the
   AP-ceiling `2^{max(j-E,0)}+1`; above word saturation the per-word AP count
   degenerates from the exact equidistribution identity `2^{j-E-1} ± 1` to the
   ceiling `1` — pure word counting. Replace the per-word ceiling by the
   family-level short-interval count `|A_{g,E} ∩ B_j|`, which by L568(1) (tier
   0, `wiki/lemmas.md`) is a zero-run digit condition of length `E-j` at offset
   `j+1` on the carry rationals `-c(w)/3^g`: realized words beyond the digit
   budget are least-representative events of the carry family.
2. *Count by moments.* Elementary domination
   `N_j(g,E)^k <= #{k-tuples of class words pairwise within 2^j}` turns
   (DECAY) on the whole range `g = O(j)` into ONE finite counting theorem —
   k-fold energy flatness (non-concentration) of the carry-sum ensemble at
   archimedean scale `2^j` — with `k = 21` sufficing at the certified deficit
   (`k = 13` at the measured corridor strip); no exceptional-window set, no
   scale-linking; the confinement hypothesis is consumed on the proof side.
   The far tail `g > ~13j` (the diagonal floor of any moment method) splits
   off as a least-representative repulsion leg on L568 coordinates
   (display-level bound on the periodic subfamily recorded in evidence).
   An equivalent completion-form split: Fourier completion on `Z/2^{E+1}`
   expresses the count as fair share (= (DECAY) with the full constant) plus an
   error carried by two pair statistics — 2-adic depth collisions and
   archimedean near-collisions — the completion pair at instrument level.

**Evidence (exact, small scale; decisive numbers inline).** Full-modulus
probes at `g = 13/14/15`: the zero-run dictionary validated with zero
exceptions against the true forward census; counts fair to `g/j = 1.56`;
depth-collision flatness within a factor `<= 3.46` of random at every depth
(a small-fiber record the larger fibers break — the probe verdicts below);
`k = 2` collision statistic `chi ~ 1.000`. Energy alone finances the strip
`(Theta_eps j, ~0.675j)`; the full flatness pair finances to `~1.33j`.
Fourier side: band-conditioned word-tree cancellation anchors at Tao,
arXiv:1909.03562, Prop. 1.17/eq. (1.28) — superpolynomial decay for the
unconditioned Syracuse residue (no band or digit-block hypothesis there),
insufficient as stated; the exponential upgrade must come from
band-truncation of the alphabet (a named mint obligation); Parseval/L4 alone
provably lose.
Adversarial side: every constructible kill family dies by exact arithmetic
(pure-2 cylinders on cheapness excess `0.415n`; ghost-guided strides on
L341(i) + the climb bound; periodic/motif on the effective two-term bound;
steering designs on the steering-deficit display); the unique surviving kill
mechanism is a carry-digit bias, scanned absent to conspiracy exponent `~0.03`
(flat profiles at `g = 120/240`). The count is fate-blind
(a per-`(j,g)` residue-in-interval statement), so the convergent-realizer battery does not
fire — and symmetrically, any proof must be valid for the convergent bulk:
orbit-layer machinery (H2 depth caps, tameness) cannot finance it.

**Sign-site and wall check.** The `+1` enters through the self-affine carry
recursion `r(vw) = (2^v r(w) - 1)/3`; the twin analog is not fatal
(census-layer divergence financing — the wall to check is the ghost, not the
twin), and the ghost answer is that the instrument consumes the actual 2-adic
digit law of the carry rationals, which L34's ghost class (tier 1) lacks.

**Probe verdicts (exact arithmetic; the record lives in `evidence/`).**

(i) *Depth-collision flatness at the near-critical fibers:
falsified-as-probed, with a machine-audited candidate obstruction.* The
small-fiber band `<= 3.46` does not persist: exact full-address enumeration
gives peak ratios `4.779, 5.518, 5.518, 6.305, 6.305` at `g = 18..22` and
`7.249` at `(g,E) = (23,37)` (250,945,398 words), and an exact prefix-code
DP that reproduces every enumerated `P_d` extends the ratio to `265,465.11`
at `g = 200`. The structural mechanism is the prefix-collision obstruction
(`evidence/prefix_collision_obstruction.txt`): congruence mod `2^d` is
equality of the composition code clipped at cumulative depth `d`; at
`d = floor(3g/2)+2` the support compresses into a Hamming upper tail of
limiting density `0.610025 > 1/2` while the cycle-minimum rotation forces
`K >= binom(E-1,g-1)/g`, so Cauchy–Schwarz forces collision excess
`>= 2^{(0.0528248796...+o(1))g}` — the route's uniform `rho(g) = 2^{o(g)}`
demand on the `(F-2adic)` leg is false as stated. The memo is a candidate
proof, lead language only: an independent adversarial four-leg audit
(clipped-code converse and rotation multiplicity exhaustive through
`g = 14`, 80-digit entropy recomputation `c_* = 0.052824879686482...`, DP
cross-check with zero mismatches through `g = 200`, mutation battery all
distinguished) found no gap — `evidence/q1_verdict.json`. Scope: this
obstructs ONLY the uniform 2-adic depth-flatness input; it refutes neither
(DECAY) nor the archimedean/moment leg.

(ii) *LTE-only two-defect reconstruction: falsified-as-probed.* On the
exact `(13,21)`/`(14,23)` fibers, two-defect pairs are `15/16851` and
`139/420114` of the `b = 12` bucket-collision pairs (a `>99.9%` miss), and
the identity `v_2(3^u - 1) = 2 + v_2(u)` the reconstruction used is false
at every odd `u` (the correct split: `1` for odd `u`, `2 + v_2(u)` for even
`u`). Only the LTE-only instantiation dies; the missing multi-defect
combinatorics is located precisely.

(iii) *The `±1`-twisted band automaton: falsified-as-probed.* The twist is
an exact gauge coboundary, `T_j = (-1)^j D A_j D` at every registered
width, so every twisted product is a signed `D`-conjugate of the untwisted
product and the contraction ratio is exactly `1`. Only the literal
`(-1)^v` twist dies; a viable mirror-Tao automaton must enlarge its state
to carry the accumulated residue phase rather than project it to valuation
parity.

**The repair fork (exact; the route's live remainder).** Fixing the weight
`k` (the number of proper partial-sum marks) restores conditional flatness
by an elementary candidate lemma (`evidence/fixed_weight_lemma.txt`,
DP-audited over 811,543 nonempty canonical cells through `g = 200`,
brute-checked through `g = 12`, and extending to arbitrary nonempty
`E`-fibers across 224,273 cells): at fixed `(d,k)` every feasible code has
the same completion multiplicity, so
`P_{d,k} = K_{d,k}^2/F_{d,k} <= (d-1-k) K_{d,k}^2/binom(d-2,k)` —
within-weight support compression is at most the polynomial factor
`d-1-k`. Weight-alone conditioning is NOT sufficient: ambient fixed-weight
peaks still grow (`2.946` to `6.878` over `g = 13..22`, slope `0.1251`
bits/`g` — `evidence/global_verdict.json`), and the exact factorization
(`evidence/weight_divergence_factorization.txt`) makes the remainder
precise: with `mu_k = K_{d,k}/K` and `nu_k = binom(d-2,k)/2^{d-2}`, the
all-code collision multiplier equals
`sum_k (mu_k^2/nu_k)(binom(d-2,k)/F_{d,k})`, so its logarithm is the
Rényi-2 divergence `D_2(mu||nu)` of the actual weight law from
`Binomial(d-2,1/2)` up to `O(log d)`. The live bridge, this route's open
obligation: a short-interval completion inequality relative to a
weight-tilted (Johnson-scheme-like) completion whose main term still
implies (DECAY). The periodic S-unit grid remains the mandatory red
fixture for any such induction.

**Standing obstruction (named).** Multi-term 2-adic near-vanishing at
exponential precision: bounding solutions of `sum_{i<=k} ±3^{a_i} 2^{b_i} ≡
small (mod 2^{Theta(g)})` — unconditional tools are two-term and logarithmic
(LTE; Stewart's two-base digit theorem is doubly-logarithmic against a linear
demand); the moment reduction shrinks the demand to order 21 at one
archimedean scale — a finite target, but off-the-shelf arithmetic does not
cover it. The probe verdicts sharpen where the demand now points: the
uniform all-weight 2-adic form of the flatness input is refuted, so the
finite target is the weight-tilted completion inequality above, with the
archimedean/moment leg untouched.

**Review of the rewrite (tier 0 throughout, no tier promotion; not an
independent verification).** The rewrite stands as the route's current
form. Its standing, rung by rung: the uniform all-weight (F-2adic) flatness
input is dead at its stated strength — the recorded prefix-code/Hamming
obstruction forces collision excess `2^{(0.052824...+o(1))g}`, and that
obstruction refutes neither (DECAY) nor the archimedean/moment leg
(computational evidence plus the machine-audited candidate obstruction
memo); the fixed-weight lemma is a candidate proof; the weight-tilted
completion inequality is the live load-bearing remainder — a genuine new
obligation, not something the old obstruction refutes. The route stays live
as L565's repaired completion route, with no claim that (DECAY) has landed.
What was and wasn't checked, exactly: the review audited the rewrite against
its own stated proof chain, its lens (the completion pair — 2-adic depth
collision versus archimedean near-collision — and the `+1` in the
self-affine carry recursion, which the ghost's digit law lacks) and fresh
evidence, and re-ran the gate three times (`evidence/main.py` exit 0, marker
`OK: all five recorded verdicts reproduce`); the fixed-weight lemma's proof
content — the cyclic-minimum bound `F >= binom(d-2,k)/(d-1-k)` and the
Rényi-2 mixture step — was re-run, never proof-walked. This assessment
stands on an unwalked proof and is recorded saying so. The review was made
by a reader other than the rewrite's author; the author's own assessments
were treated as inputs, never conclusions.
