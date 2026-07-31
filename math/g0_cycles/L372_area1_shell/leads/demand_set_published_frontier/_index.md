---
name: g0_cycles/L372_area1_shell/leads/demand_set_published_frontier
desc: |
  The published frontier against the demand-set clauses and tail-gcd
  legs. HR horn: nothing in print gives Levy-type lower growth for the
  specific number log_2 3 or denies geometric thinning of its digits
  >= 3; an all-1-completion argument shows measure plus finite prefix
  can never supply the horn. CP: bounded-determinant H_d is
  elementarily effective; eventual universal coprimality is false.
  DE(c)/moving-rho gcd: no published fit (BCZ ineffective,
  Ailon-Rudnick open, Grieve-Wang legs unproved).
tags: []
sources: []
status: open
created: 2026-07-30T23:02:38Z
updated: 2026-07-30T23:06:40Z
---

# g0_cycles/L372_area1_shell/leads/demand_set_published_frontier

[[g0_cycles/L372_area1_shell/leads/_index|..]]

[[g0_cycles/L372_area1_shell/leads/demand_set_published_frontier/evidence/_index|evidence/]]: Primary-source citation audits for the gcd and continued-fraction
frontier rows (p1_gcd_citations.md, p2_cf_sunit_citations.md: every
graded row with author, title, venue, year, statement locator, and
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
sells against them and is consumed at claim level -- it edits no door).
Tiers below are read live from `math/lemmas.md`.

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
- **Unconditional lower bound (Cohen-Sonn line):** infinitely many d
  carry very large H_d, so the tempting strengthening "H_d = 1
  eventually" is FALSE. This does not refute CP: CP asks for the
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

The confirmed shelf state behind both lines: Bugeaud-Corvaja-Zannier
proves gcd(2^n - 1, 3^n - 1) <= exp(eps n) for all large n with NO
computable threshold (ineffective, subspace-theorem provenance); the
integer Ailon-Rudnick statement (gcd = 1, or bounded, infinitely
often) remains a conjecture; the function-field analogues do not
transfer; Vojta/abc-conditional rows carry their hypotheses on their
face.

## What would upgrade this map

1. A published theorem giving Levy-type growth for log_2 3 itself (or
   a class provably containing it), or denying geometric thinning of
   its digits >= 3 -- either collapses the HR horn; escalation-grade.
2. An effectivization of the BCZ bound (computable threshold), or a
   proof of the integer Ailon-Rudnick statement -- reprices DE(c).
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
