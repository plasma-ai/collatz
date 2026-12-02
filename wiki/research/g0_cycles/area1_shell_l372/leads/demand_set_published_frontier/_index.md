---
name: research/g0_cycles/area1_shell_l372/leads/demand_set_published_frontier
desc: |
  The published frontier against the demand-set clauses and tail-gcd
  legs. HR horn: nothing in print gives Levy-type lower growth for
  log_2 3 or denies geometric thinning of its digits >= 3; measure
  plus prefix provably cannot supply the horn. Past it: effective
  quadratic separation (Cijsouw-Waldschmidt shape) forces the CF out
  of every periodic pattern, killing both countermodel families; the
  sharpened enemy is aperiodic {1,2}-runs. CP: bounded H_d
  elementary; DE(c)/moving-rho gcd: no fit.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T23:02:38Z
updated: 2026-12-02T09:47:43Z
---

# research/g0_cycles/area1_shell_l372/leads/demand_set_published_frontier

[[research/g0_cycles/area1_shell_l372/leads/_index|..]]

[[research/g0_cycles/area1_shell_l372/leads/demand_set_published_frontier/evidence/_index|evidence/]]: Primary-source citation audits for the gcd and continued-fraction
frontier rows (p1_gcd_citations.md, p2_cf_sunit_citations.md: every
assessed row with author, title, venue, year, statement locator, and
its verification status; UNVERIFIED rows quarantined), and
levy_measure_obstruction.md: the exact all-1-completion argument
showing an effective irrationality measure plus any finite prefix
cannot supply the demand set's lower-growth horn.

***

**Standing: a literature frontier map at primary sources with one
exact scope obstruction; author-recorded, no tier.** Consumers: the
demand-set clauses HR and CP and the tail-gcd legs DE(c) and the
moving-rho gcd object on this claim's doors (the door pages are
authoritative for what each clause demands; this entry maps what print
supplies against them and is consumed at claim level -- it edits no door).
Tiers below are read live from `wiki/lemmas.md`.

## The HR horn: specific-number denominator growth

The clause demands ladder growth (more than about one bit of log_2 q_j
per index) or geometrically-thinning large-digit positions -- a
disjunction whose exact forms live on the door pages. Against it, the
checked shelf:

| statement | source | status | effective? | fit |
| --- | --- | --- | --- | --- |
| a.e. Levy denominator growth | metric CF theory (repr. Hensley 1998) | proved a.e. | not a membership certificate | none: no theorem puts log_2 3 in the full-measure set |
| joint-log irrationality measure | Rhin 1987 (carried in-corpus by L328, tier 1, read live) | proved | YES (explicit mu, kappa, q_0) | fence only: caps the NEXT digit from above; no lower bound on growth |
| asymptotic exponent sharpening | Wu 2003 (Math. Comp. 72, p. 911) | proved asymptotically | no printed q_0 located | none for the lower-growth horn |
| finite certified expansion | Jackson-Matthews 2002 (1000 partial quotients, "likely" output) | finite computation | finite only | finite evidence; no tail quantifier |

`NO PUBLISHED FIT — nearest miss: the almost-everywhere Levy theorem —
gap: no checked theorem proves that the specific number log_2 3 is
generic, gives log_2(q_j)/j >= 1+epsilon for it, or forbids geometric
thinning of its digits >= 3.`

**The exact scope obstruction (evidence/levy_measure_obstruction.md):**
fix any finite CF prefix with partial quotients at most 358 and
complete it with an all-1 tail. The completion satisfies L328's
displayed effective inequality STRICTLY more strongly than log_2 3
does, yet its denominator growth is log_2 phi < 1. So no argument of
the form "effective irrationality measure + finite certified prefix"
can ever yield the 1 + eps lower-growth horn: an HR proof must use new
arithmetic special to the infinite digit stream of log_2 3. (This says
nothing about log_2 3 having such a tail; it bounds what the tool
class can prove.)

**The direction-asymmetry wall (why the shelf misses).** Every
effective instrument on the 2-3 corridor — Baker/LMN/Matveev linear
forms, Pade-approximation lines, Stewart-style digit counts,
Tijdeman-type gap bounds — bounds |u log 2 + v log 3| from BELOW,
i.e. caps how CLOSE the next convergent can come (the L328 fence
direction, tier 1, read live). The HR horn demands the opposite
inequality direction: a LOWER bound on denominator growth, i.e. a
guarantee that good approximations keep arriving. No shelf row runs
in that direction, which is why the table above closes empty.

**The first instrument strictly past the obstruction: effective
quadratic separation.** Every eventually-periodic continued fraction
is a quadratic irrational, and effective irrationality measures of
Fel'dman/Baker class for quadratics — the Cijsouw-Waldschmidt shape
(Compositio Math. 34 (1977), Thm 1; recorded as audited at the primary
source for statement shape only, no numerical constants extracted; neither
citation ledger under evidence/ carries the row, and the library holds no
card for it) — separate log_2 3 from every fixed quadratic
effectively. Consequence: the CF of
log_2 3 must LEAVE any fixed eventually-periodic pattern within an
effective depth — a digit-stream input that measure-plus-prefix
arguments provably cannot supply (the obstruction above), and it
kills exactly the two recorded countermodel families, since all-1
tails and 2-bar tails are quadratics. Exact quadratic mechanics
passed 8/8 bounded cases (certified log_2 3 interval width
< 1.92e-308, 160 common CF digits; both corpus-shaped completions
separated; empirical separation exponents ~1.026 and ~1.242 under the
stated non-theorem convention). The HR horn itself remains untouched:
the sharpened enemy is the APERIODIC {1,2}-run tail, which is not a
quadratic and which no shelf row reaches. What would upgrade this
instrument: extracted explicit kappa/c from the named source and
computed escape depths, or any instrument reaching aperiodic {1,2}
tails.

**Two probed reformulation dictionaries (corrected directions, exact
witnesses).** Both were surveyed as HR-equivalent restatements; exact
probes refute the equivalences and leave corrected
weaker-but-informative forms:

- **Leading-run dictionary.** The exact local bridge between
  |D_j| = |2^p - 3^q| and the leading constant run L of the binary
  expansion of 3^q survives in both directions on the certified CF
  prefix, but exact HR is q_j * 2^(r_j - 1) > 2^j — a predicate on
  the last past active depth — while the local run encodes |D_j| and
  FUTURE approximation; and the zero-slack threshold reading
  2^L >= 3q has the exact false positive (q,p) = (5,8): L = 4,
  2^4 = 16 >= 15 = 3q, next digit 2. The corrected dictionary is a
  local size gauge, weaker-but-informative, not an HR equivalence.
- **Record-count reformulation.** The claimed equivalence between
  positive additive ladder surplus (liminf_j (log_2 q_j - j) > 0) and
  a coefficient-gap record count (j(Q) <= (1 - delta) log_2 Q) is
  refuted by an exact adaptive continued fraction: its denominators
  satisfy 4 * 2^j <= q_j <= 8 * 2^j inductively (checked to
  j = 2000), so the additive surplus is uniformly positive, yet at
  Q = q_j the record count is j + 1, exceeding (1 - delta) log_2 Q
  for every fixed delta > 0 once delta(j + 3) > 2. The coefficient-gap
  statement is strictly stronger than the surplus; a coefficient-1
  additive record bound remains the candidate corrected form, its
  bridge unassessed.

## The CP clause: bounded-determinant gcds

CP consumes H_d = gcd(2^d - 1, 3^d - 1) at SPECIFIC small determinants
(the door's finite engine chooses d <= 667 through its certified
range). Published fit after an elementary bridge: binary powering plus
Euclid computes each bounded H_d exactly, and the door's determinant
identity turns it into the conductor-gcd decision -- no ineffective
asymptotic theorem is consumed anywhere in the bounded regime. Two
shelf rows sharpen the picture:

- **Exact order-support formula (UNVERIFIED 2026 preprint,
  Nguyen-Dang):** p | H_d iff lcm(ord_p 2, ord_p 3) | d, with an
  odd-prime valuation formula -- a local re-indexing that organizes the
  fixed-d computation as an arithmetic-progression support problem. It
  supplies neither a finite search bound for the relevant primes nor
  coprime determinant selection. Quarantined until independently
  audited.
- **Unconditional lower bound (Adleman-Pomerance-Rumely, as recorded
  in Cohen-Sonn's introduction):** infinitely many d carry very large
  H_d, so the tempting strengthening "H_d = 1 eventually" is FALSE. This does not refute CP: CP asks for the
  actual conductor gcd, which can be 1 even when H_d > 1.

## DE(c) and the moving-rho gcd object: no published fit

`NO PUBLISHED FIT — nearest miss: Ailon–Rudnick integer conjecture /
BCZ — gap: DE(c) needs coprime alignment at the particular continuant
determinant selected at every failing level, whereas BCZ only bounds
magnitude and Ailon–Rudnick would only give infinitely many unselected
exponents.`

`NO PUBLISHED FIT — nearest miss: Grieve–Wang moving-target gcd
theorem — gap: one must prove its slow-growth and nondegeneracy
alternatives uniformly for the growing-rank Collatz staircase rho,
control the exceptional locus, and obtain the quantitative threshold
the door consumes.`

The slow-growth gap does not close in the direct encoding. For a
parity word of length m with K odd letters at the positions
`j_1 < ... < j_K`, the cycle equation is `Delta x = rho` with
`Delta = 2^m - 3^K` and `rho = sum_i 2^(j_i) 3^(K-i)`. Take the one
unit `u = 2^m/3^K`, with `S = {2, 3, infinity}`, and the coprime pair
`f = X - 1`, `g = X - 1 + rho/3^K`. Their values at u are
`Delta/3^K` and `(Delta + rho)/3^K`, and outside S their common
divisor is `gcd(Delta, rho)`. Theorem 1.2 of Grieve and Wang asks that
the heights of f and g be `o` of the height of u (its statement, read
on 2026-12-02 in arXiv:1902.09109v2). But `rho = 2^(j_K) mod 3`, so
`rho/3^K` has reduced denominator `3^K` and `h(g) >= K ln 3`; and on a
positive integer cycle `2^m` is the product of `3 + 1/x` over the odd
terms x, at most `4^K`, so `h(u) = m ln 2 <= K ln 4`. On every
positive integer cycle, therefore,

    h(g)/h(u) >= ln 3/ln 4 = 0.7924...,

a fixed share of the height and not a vanishing one. Writing rho as
the sum of its K units removes the tall coefficient and makes the
number of coordinates grow with K, where the theorem fixes it.

The confirmed shelf state behind both lines: Bugeaud-Corvaja-Zannier
proves gcd(2^n - 1, 3^n - 1) < exp(eps n) for all large n with NO
threshold its proof computes (ineffective, subspace-theorem provenance); the
integer Ailon-Rudnick statement (gcd = 1, or bounded, infinitely
often) remains a conjecture; the function-field analogs do not
transfer; Vojta/abc-conditional rows carry their hypotheses on their
face.

## What would upgrade this map

1. A published theorem giving Levy-type growth for log_2 3 itself (or
   a class provably containing it), or denying geometric thinning of
   its digits >= 3 -- either collapses the HR horn.
   Short of that: explicit kappa/c for the quadratic-separation
   instrument above (computable escape depths from every periodic
   pattern), or any instrument reaching aperiodic {1,2} tails.
2. An effectivization of the BCZ bound (computable threshold), or a
   proof of the integer Ailon-Rudnick statement -- reshapes the DE(c) leg.
3. Independent verification of the order-support formula -- promotes
   the CP re-indexing row from UNVERIFIED.
4. A moving-target gcd theorem whose hypotheses the Collatz staircase
   provably satisfies -- the Grieve-Wang legs above are the named gaps.

## Lens, twin, fences

All objects here (H_d, the CF of log_2 3, gcd magnitude bounds) are
twin-symmetric: they transport to the 3n-1 twin unchanged and carry no
kill content alone. The sign is spent only by the consumers (the
demand set's window/renewal legs and the realized-window comparisons
on this claim's ground); every row above names its consumer. No
probabilistic independence, positivity, or unbounded Delta-consumption
is inferred from small H_d (L5, L118, L167 respected). L575(iii): N/A
(no corner word family designed). Fixed bar: N/A (no fixed-conductor
certificate proposed).
