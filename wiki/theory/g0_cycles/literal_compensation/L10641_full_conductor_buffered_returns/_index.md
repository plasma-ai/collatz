---
name: theory/g0_cycles/literal_compensation/L10641_full_conductor_buffered_returns
desc: "Explicit buffered return families preserve the entire admission gcd and lower the complete original maximum; a separate short-run grammar has no ordinary cycle."
tags: []
sources: []
id: L10641
statement: |
  Put u=(1,2), P=(1,2,1,2,1,2,2,1,2,2). Let a positive odd integer
  3x+b cycle, with b a positive odd integer, have original primitive
  odd word w given by a cyclic concatenation of P and u, containing
  both types. Each of the following separate hypotheses admits the
  explicit same-count positive literal target in the proof, at the
  original b, with all phases integral and odd and strictly smaller
  complete maximum: (i) every nonzero u run has length at least eight;
  (ii) every nonzero u run has length four; (iii) every nonzero u run
  has length at least six and is followed by at least two consecutive
  P packets; (iv) for one fixed j in {2,3,5}, every nonzero u run has
  length j and is followed by at least two consecutive P packets.
  The target preserves every factor, with multiplicity, of
  G=gcd(2^A-3^K,N(w)). For b=1 it is nontrivial and has smaller
  lexicographic rank (primitive odd period, maximum). Separately,
  no positive ordinary cycle has a cyclic word over P and the packets
  u^j P^(j+1), 1<=j<=7. These conclusions assert no general source
  coverage or ordinary selector outside their stated grammars.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T20:11:52Z
---

# theory/g0_cycles/literal_compensation/L10641_full_conductor_buffered_returns

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10641_full_conductor_buffered_returns/_proof|_proof]]: Author proof of the smooth full-conductor charts, all-phase descent bounds and ordinary contractive short-run exclusion in L10641.

[[theory/g0_cycles/literal_compensation/L10641_full_conductor_buffered_returns/evidence/_index|evidence/]]: Exact return certificates, native targets, safe-menu witnesses and complete finite common-chart and admission checks.

***

The [[theory/g0_cycles/literal_compensation/L10641_full_conductor_buffered_returns/_proof|self-contained proof]] gives each literal target, the common boundary
chart, the all-length inequalities, and the ordinary short-run exclusion.
The hypotheses are separate: the four-run chart and the long-run chart
cannot simply be combined on a mixed source.

The significance for
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|the still-open positive cycle target]]
is exclusion of these grammars from a globally least hypothetical
nontrivial ordinary cycle. A target may leave the source grammar, so
descent alone does not exclude every ordinary cycle in that grammar
without the global leastness premise. The separate contractive
short-run argument excludes its grammar directly.

## Standing and evidence

Author-recorded tier 0. No independent whole-statement verification,
Lean proof, or higher-tier warrant is asserted. The
[[theory/g0_cycles/literal_compensation/L10641_full_conductor_buffered_returns/evidence/_index|executable evidence]]
recomputes the exact finite identities and inequalities used by the
unbounded proofs, complete native targets, full-modulus counterexamples
and repairs, and the required controls. Native examples test the
constructors; they are not ordinary examples or a supplier theorem.

## Roadmap

The stated result has no open clause. The
[[research/g0_cycles/higher_support_literal_descent/full_conductor_selection/_index|whole-proof sketch and failure analysis]]
retain two open links: a source-conditioned zero-residue supplier at
the entire ordinary determinant, and arbitrary ordinary-source
coverage. Neither is a dependency silently assumed by this claim.
