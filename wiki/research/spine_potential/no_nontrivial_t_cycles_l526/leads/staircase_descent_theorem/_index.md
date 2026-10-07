---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/staircase_descent_theorem
desc: |
  Open lead (designed, missing mathematics): a descent theorem for
  vanishing sums of the closure lift's staircase shape; the naive form
  is FALSE by the binary-expansion-of-3^k witness. The definition task
  is discharged (D1 defect-ledger rewrite, D2 uniform family with
  formula bound) but delivers NO descent: the ledger absorbs x, and
  the D1-coset lemma shows cell rewrites never shrink the K carry
  cosets. Next: a second exact relation crossing the D1 cosets.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T15:05:00Z
updated: 2026-10-07T21:12:39Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/staircase_descent_theorem

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/staircase_descent_theorem/evidence/_index|evidence/]]: The toy-cell decomposition census and the definition pair's checks.
probe.py: signed 2-3-monomial expansion of every exact toy closure,
zero-subsum enumeration and binary-witness calibration.
definition.md: the D1 defect-ledger rewrite and D2 bounded family;
checker.py verifies the non-post-hoc contract on the filed census;
orbit_obstruction.md and orbit_audit.py carry the D1-coset no-shrink
lemma and its finite check. All exit 0 from this location; logs end
PROBE_OK / ORBIT_AUDIT_OK.

***

**Status: open.** Tier-0 throughout; a designed lead — it names missing
mathematics in the anatomy contract's form, never asserts it exists.
Corrected 2026-10-07: the twin census reads ten minimal lifts and one
decomposable lift, as `evidence/assets/census.json` records, not nine
and two.

## What must exist

Via L2 (tier 1, read live from `wiki/lemmas.md`) the corner closure
demand is exactly a char-0 vanishing-sum event: the signed
2-3-monomial lift S(w) - x·2^A + x·3^K = 0, with the window rows
(L371 tier 0; the corner caps at their stated tier and hypotheses)
bounding the x-side to O(150) monomials beside the K-term staircase.
The missing theorem: every vanishing sum of this step-2 staircase
shape decomposes into (i) applications of the cell relation
2^A <-> 3^K and (ii) relations drawn from an explicitly bounded family
(bounded determinant strip, bounded order, or bounded height).

## What it delivers, and why it counts as new mathematics

Delivered, the hit event at the distinguished phase t = 0 routes into
enumerable strata — and both flanks already stand in-tree: the
small_order_strata_sieve's corner scan (orders through 100000 empty at
the full modulus) and the exact determinant-strip corollary kill the
bounded families the descent would route to, factorization-free. The
naive descent (no staircase constraint) is FALSE: the binary expansion
of 3^k yields vanishing configurations of unbounded minimal length
outside any bounded family, so the theorem must consume the staircase
constraint itself. No published parent exists — the
Mann/Conway-Jones/Lam-Leung/Dvornicich-Zannier classification is
char-0 cyclotomic at small length (dozens of terms), against a
staircase demand of length ~2·10^20 — so the gap is genuinely new
mathematics, the hardest step of its chain.

## First construction step — done, with a decisive output

The toy-cell decomposition census is executed (`evidence/probe.py`,
`evidence/assets/census.json`): every exact closure on the toy battery expanded
as a signed multiset of 2^a·3^b monomials (x in binary), every zero
subsum enumerated, and the smallest possible maximum block length of
an exact partition computed — exhaustive through the 203,490 words of
(13,21). The falsifier-sized proxy "every toy lift partitions into
zero blocks of length at most 6" is FALSE on the inhabited twin: ten
of (7,11)'s eleven lifts have NO proper zero subsum at all — they are
minimal zero relations of length 11, 13, or 17 — and the eleventh (of
length 17) has optimal maximum block length 11; the (2,3) controls need
at most 6, the trivial forward controls (1,2), (2,4) need 3 and 4. The
binary-expansion calibration reaches minimal length 18 by k = 19, 20,
non-monotonically: no fixed tiny bound is natural even before the
staircase constraint. The twin is not a counterexample to the
unrestricted designed statement — a true theorem may route inhabited
lifts into an explicit exceptional family or carry a cell-dependent
bound — but the census fixes the earliest unsupported joint: the
allowed "cell-relation application" and the quantitative meaning of
"bounded family" must be DEFINED before any further census, since
absent the definition any finite relation can be declared an
exceptional family post hoc.

## The definition pair, discharged — and what it does not deliver

The definition task is discharged by an exact pair
(`evidence/definition.md`, checked mechanically by
`evidence/checker.py` against the filed census; aggregates regenerated
into `evidence/checker_output/results.json` on each run, uncommitted;
summary `evidence/checker_report.md`):

- **D1 (allowed cell-relation application).** A ledger state is a
  pair (M, d) — a finite signed multiset M of monomials 2^a·3^b and
  an integer defect ledger d — with the exact invariant
  ev(M) + d·(2^A − 3^K) = 0. The oriented application removes a
  signed occurrence at (A+u, v), inserts it at (u, K+v), and pays
  d -> d + sigma·2^u·3^v; the invariant is preserved exactly, so
  2^A <-> 3^K is never falsely treated as a characteristic-zero
  equality — its nonzero defect is carried by the ledger.
- **D2 (bounded family, formula bound).** The cell-normal family
  F_(K,A): exactly the K positive staircase monomials 2^(q_i)·3^(K−i)
  with 0 <= q_1 < ... < q_K < A, ledger of sign opposite to Delta,
  1 <= |d| <= Q(K,A) = floor(2^(A−K)·(3^K − 2^K)/|Delta|), and state
  height at most B(K,A) = max(A, K, bit_length(Q(K,A))) — a formula
  uniform in (K, A), never a list.

All five non-post-hoc criteria hold on the filed census (7 cells,
205,174 words, all 18 closing lifts): the definition is uniform in
(K, A) with no reference to any specific lift; B is explicit; every
closure reduces in popcount(x) legal moves to its K-term normal state
inside the B bound with the invariant intact after every move; all
eleven (7,11) twin lifts route into the same uniformly defined family
(router duty, honestly); and every binary-expansion witness for
k <= 20 is excluded by a checkable graded-staircase predicate (mixed
signs, no positive K-term support at 3-grades K−1, ..., 0), never by
a list.

The limitation is load-bearing and exactly measured: the definition
delivers NO descent. Before the invariant is imposed, the normal
family has exactly binom(A, K) staircase supports — the original word
domain — and imposing the invariant with d = −sign(Delta)·x is
exactly S(w) = x·|Delta| again: the canonical rewrite merely moves x
into the ledger. Deciding membership in F_(K,A) still contains the
original containment question member by member.

## The D1-coset obstruction (why no second census can repair this)

The no-shrink obstruction is structural
(`evidence/orbit_obstruction.md`, its finite check
`evidence/orbit_audit.py` verified on all 18 closures, its JSON written
under `evidence/output/`): a D1 move keeps every monomial
coordinate inside its coset (a, b) + Z·(A, −K) and preserves the
signed mass of every coset. The K carry coordinates (q_i, K−i) lie in
the fundamental rectangle [0, A) x [0, K), occupy K DISTINCT cosets
of mass +1 each, and the terminal state admits neither orientation of
D1 — every D1-equivalent state has l1 norm at least K. The only
cosets the canonical rewrite cancels are the zero-mass high pairs
(A+b, 0) / (b, K). Cell rewrites alone therefore can never descend
below K terms or merge two staircase terms; iterating 2^A <-> 3^K
produces census after census under the same move and shrinks nothing.
The earliest unsupported joint moves accordingly: what must exist is
a SECOND exact relation or invariant that crosses the D1 cosets and
shrinks the cell-normal family without evaluating its members — that,
not another census, is the lead's next step.

## Lens, twin, fences

Sign-site: the +1 enters as the carry monomials of the lift (the
staircase exists because each odd step adds +1); the descent, if it
lands, is a router — twin fibers transport as correctness controls,
never as exclusions (the twin's inhabited cells must decompose
honestly). Names no divisor, consumes no expected count, makes no real
relaxation (L5/L118/L167 respected, tier 0 read live). Not a carry
form; no cover constructed.
