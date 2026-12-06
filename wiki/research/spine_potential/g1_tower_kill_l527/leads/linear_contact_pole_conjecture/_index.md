---
name: research/spine_potential/g1_tower_kill_l527/leads/linear_contact_pole_conjecture
desc: |
  Lead from unfiled notes on the linear-contact pole conjecture for staircases
  of binary ratios, an input to the log-depth family of L527. By the closing
  text of working notes of October 2026 it stays open; the notes refute
  ranges of its constants by explicit rows. No second reader has read any of
  it; the arguments are kept in working notes outside the corpus.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-12-05T08:50:00Z
updated: 2026-12-06T04:25:41Z
---

# research/spine_potential/g1_tower_kill_l527/leads/linear_contact_pole_conjecture

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

***

**Lead. Nothing on this page is a claim or a report of the corpus.** It records
what working notes of October 2026 prove, by their closing text, on a pole
statement that would serve
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|the log-depth family of L527]].
The notes end with a closing text, which re-derives the results of the notes'
proposals and settles the disputes over them; "by the closing text" below
means as that text states a result. The corpus has derived none of it and
holds none of the arguments.

## What the notes prove, by their closing text

A **staircase** is a sequence `c_0 = 1`, `c_(i+1)/c_i in {1, 2}`, and its word
is the sequence of the bits `log2(c_(i+1)/c_i)`. A **row** is a pair `(P, Q)`
of coprime integer polynomials with `Q(0) != 0`, of degree
`delta = max(deg P, deg Q) >= 1`; it has **contact** `K` when
`Q(z) sum_(i<K) c_i z^i - P(z)` is divisible by `z^K`. **(LP_rho)**, with
constants `kappa >= 1` and `rho > 1/4`: every row with `K >= kappa delta` has
every zero of `Q` of modulus at least `rho`. **(LP_weak)**: for some `rho` in
`(1/4, 1/2]`, `c` in `(0, 0.15]` and `delta_0`, the same holds for every row
with `delta >= delta_0` and `K >= c delta log2 delta`. The **exceptional
case** at the plateau of `M = 2^n` blocks is the configuration (J) of
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles/j2_substitution|the whole-plateau substitution]],
with its `q` and `d` and with `r_n = ceil(6.5 M/((log2 3 - 1/2 - beta) d))`,
which is that page's `r` at `beta = 1/10`.

1. **(LP_rho) and (LP_weak) are open** (Sections 0 and 9). The notes prove
   neither and refute neither.
2. **Constants that fail** (2.8). (a) For every `rho > 1/4` and every
   `kappa < 5/2`, `(kappa, rho)` fails on rows of every large `delta`: for
   `a >= 4` an explicit proper row has `delta = 2a + 3`, maximal contact
   `K = 5a + 5` and a real zero in `(0, 1/4)` (Theorem A1). (b) `(5/2, rho)`
   fails for every `rho > 0.2636024`. (c) Every pair with `kappa < 3` and
   `rho >= 0.3417554` fails at every large `delta`, on explicit rows with
   `delta = 2b + 7` and contact up to `6b + 6` (Theorem D). (d) `(3, rho)`
   fails for every `rho > 0.4671117`. (e) (LP_weak) with `c = 0.15` needs
   `delta_0 > 104019`. No pair with `kappa > 3` is refuted, and any pair
   that holds serves the family.
3. **Relative to unverified inputs** (3.1, 3.2). In the exceptional case at a
   large plateau of a positive integer with a word of the family, `Q` has a
   zero `z_0` with `|q - z_0| < 2^(-(2M - 2)/r_n) (1/2 + |z_0|)`. So, given
   also that `log2 3` has a finite irrationality measure, which the notes cite
   and do not prove, that case occurs at no large plateau if, for some
   `kappa`, every row with `K >= kappa delta` has every zero of modulus at
   least `1/4`; or if this holds for `K >= c delta log2 delta` and large
   `delta`, with one `c < 0.15`.
4. **Relative to the same inputs, without (LP_rho)** (Corollaries P, 10a and
   P_k). No positive integer has a word of the family with infinitely many
   plateaus whose word is made of the pairs `01` and `10`; or is a factor of
   a mechanical word, one with the partial sums
   `floor(rho i + sigma) - floor(sigma)`; or is made of two distinct blocks of
   one length `k >= 3` and one weight (the closing text's own).

**The rest.** Four basic facts; five explicit families of rows and eleven
further rows with certified zeros; thirteen subsections on the exceptional
case; five on general pole inequalities, of which the closing text says that
none reaches either statement; four on structure; four reductions to open
hypotheses; nineteen settled disputes; seven open items; and an exact census
of 140,514 rows with `delta <= 12`, at `delta = 12` the proper ones only,
whose zeros were found in floating point with only the extremes certified.

## Standing, and where the arguments are

No second reader has read any of it; the closing text's header calls it
unverified. The closing text was written within the work that produced the
proofs, and the two-block result is its own: no reader within that work read
it. Statements 3 and 4 are relative to lemmas of the closing text of earlier
working notes, as unverified as these, and to statements at author standing on
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|the pages on primitive interval approximation]].
A statement above must be derived on a claim card, or read by a second reader,
before anything is built on it. The closing text records:

- **Open:** both statements; the exceptional case at a general plateau of
  small oscillation; and whether `K/delta` can be unbounded over rows with a
  zero of modulus below `1/2`.
- **Rejected statements of the proposals,** in nineteen disputes that it
  settles for the readers who tried to refute the proposals within that work:
  among them that (LP_rho) follows from a bound on inverse Hankel rows, and a
  table of a search that Theorem D contradicts.

The arguments are not in the corpus: they are kept in working notes outside
the corpus. The notes consist of the closing text, in nine sections with the
proofs and a log of ten groups of computations; the statement of the problem;
the five proposals with the reports of their readers; and the programs that
the closing text cites, with their outputs.

## How it meets what the corpus has

- **The statements.** The corpus states neither. Its open statement is
  [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles/_index|(WP): from some degree on, `K >= (delta/8) log2 delta` gives every zero a modulus of at least `1/4 + delta^(-1/4)`]],
  of the weak kind, with `c = 1/8` and a radius that tends to `1/4`. The rows
  of statement 2 have `K <= 3 delta`: they meet its threshold only up to a
  bounded degree and bear only on `delta_0`.
- **Statement 2.** The pages on (WP) have one family,
  [[theory/g1_tower/L858_short_binary_contact_small_poles/_index|L858 (tier 0), with contact exactly twice the degree and a zero that tends to 0]],
  and name no row with more contact and a zero below `1/4`.
- **Statement 3.** The substitution page has the exceptional case excluded on
  (WP), and with no hypothesis when all zeros have one modulus, by
  [[theory/g1_tower/L857_binary_contact_pole_product/_index|L857 (tier 0)]].
  For a radius of exactly `1/4` it has nothing.
- **Statement 4.** For pair words the corpus has the conclusion as a claim,
  with none of the unverified inputs:
  [[theory/g1_tower/L13513_fixed_depth_hop_bounds/_index|L13513 (tier 0), clauses (b) and (e)]].
  Its clauses (c) and (d) and
  [[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_index|L13487 (tier 1)]]
  bound the followers of plateau words of small spread. Whether they cover
  the other two kinds at infinitely many depths only is not derived here.
- **The search,** on 2026-12-05, of the ledger, the research and theory pages
  and the library for the fixed strings `LP_rho`, `linear-contact pole`,
  `binary-contact pole`, `two-block plateau` and `mechanical plateau`: only
  the third is on a page, on two of the pages linked here. For the general
  pole inequalities no search was run;
  [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles/proof_sketch|the proof sketch of (WP) has two of them, as its displays (1) and (3)]].
- **No statement of the closing text was found to contradict a page of the
  corpus.**
- **Formalized statements on Padé approximants and Hankel determinants.** A
  scan of an outside Lean library, made on 2026-12-06, found nothing there
  that bears on (LP_rho): by one reading of its files on the two subjects,
  which was not checked against the Lean text, its theorem of Edrei's kind
  is over the complex numbers with a fixed degree of the denominator, so
  that the ratio of contact to degree tends to 1, inside the range
  `kappa < 5/2` that statement 2 refutes, and its Hankel criterion measures
  an order in `1/z` of a formal Laurent series and not a 2-adic valuation
  ([[../library/paperlib_2026_formalized_papers_lean_library/_index|the library's card says what was read]]).

**What would make it usable.** Theorem A1 is an exact identity: derived first,
it would stand beside L858 as a control that any pole statement must respect.
Statement 3 would lower the radius that the substitution needs to exactly
`1/4`. Neither moves L527.
