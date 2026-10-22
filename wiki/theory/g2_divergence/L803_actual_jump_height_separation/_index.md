---
name: theory/g2_divergence/L803_actual_jump_height_separation
title: An actual jump with no short escape and a later small selector
desc: |
  L803: a literal qualifying r=8191 window has every integral escape
  and every full rational spanning family above 2^(5r). Its first
  recurrence failure gives an actual qualifying r=12287 selector
  of height 385, so the finite obstruction does not prevent selection.
tags: []
sources: []
id: L803
statement: |
  For the literal sign word a_0,...,a_36861 in evidence/assets/window.json,
  put M_r[i,k]=a_(2r+1+i-k), 0<=i<r, 0<=k<=2r, and
  Lambda_r=ker_Z M_r. Let h_23(r) be the least infinity norm of
  Q in Lambda_r with Q(1) nonzero modulo23, and let lambda(r) be
  the least maximum norm of a finite integer family spanning ker_Q M_r.
  At r=8191, the difference sequence starting at g_2=a_2-a_1 has an
  actual F_23 complexity jump at N_1=16380, from8190 to8191, and
  M_r and its appended all-ones row have F_23 ranks8191 and8192.
  The complete signed-agreement score satisfies E_r<14630/250<r/10.
  Both h_23(r) and lambda(r) are strictly above 2^(5r) and below
  2^41023. More precisely, a primitive generator R of the degree-below-8192
  kernel has ||R||_infinity=|R_40| with41023bits, sum R=17 modulo23,
  and the R_40 coordinate of monic remainder modulo
  G=(1-X^8144)(1+X^16+X^32+X^48) has coefficient 1-norm258.
  The exact inequality |R_40|>258*2^(5r) certifies both lower bounds.
  The same literal word first breaks the G recurrence at N=24574,
  with discrepancy -2. At r'=12287=floor(N/2) it has an actual
  difference-complexity jump at N'_1=24572, from8191 to at least16382,
  both required F_23 ranks r',r'+1, E_(r')<14630/250<r'/10,
  and an explicit integral Q in Lambda_(r') of height385 and sum-2.
status: proved
tier: 0
depends_on: [L804]
created: 2026-10-20T23:49:06Z
updated: 2026-10-20T23:49:06Z
---

# An actual jump with no short escape and a later small selector

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L803_actual_jump_height_separation/_proof|_proof]]: Monic division identifies an integral rank-one quotient of a literal
kernel. A complete remainder row gives an all-witness height lower
bound; the first nonzero convolution supplies a later actual selector.

[[theory/g2_divergence/L803_actual_jump_height_separation/evidence/_index|evidence/]]: Reconstruct the literal r=8191 primitive quotient, certify its
all-witness lower bound, and check the later r=12287 integral escape,
including both actual jumps and complete signed-agreement scans.

***

**Standing.** Exact finite author evidence and elementary arguments by
Plasma AI, tier 0, in [_proof.md](_proof.md) and
[[theory/g2_divergence/L803_actual_jump_height_separation/evidence/_index|the
evidence page]]. No independent verification is recorded.

The index of the maximizing coefficient is specified by the retained
exact certificate and reconstructed from all coefficients. All norms
and height comparisons use integer arithmetic. The certificate gives
an all-witness lower bound, rather than the height of a selected basis
or a sampled minor. The height-one shifts of G account for r independent
nonescaping directions; the primitive quotient accounts for the last
direction.

For the signed score, k is a positive separation: the agreement is
a_(i+k+j)=sigma a_(i+j) for 0<=j<R, with i,k,R>=1 and
i+k+R-1<=3r. Both signs are included. The fixed height rate used by
the later construction is c=9/2, uniformly supplied by
[[theory/g2_divergence/L804_first_failure_modular_selector/_index|L804]].
Its first-failure and minimality hypotheses are checked here.

The result refutes an estimate of height at most 2^(cr), c<5, at
**every** actual qualifying level. It also refutes every all-level
anchor-completion predicate whose conclusion is such a full span.
It does not refute an eventual or per-source unbounded-level selector.
The second level exhibits why those quantifiers matter, at the same
prime and with a literal extension of the first input. Any further
aperiodic continuation retains both finite certificates; no unbounded
recurrence or infinite sequence of bad levels is claimed.

G is a squarefree cyclotomic polynomial of weight eight. Unbounded
occurrence of such bounded-weight prefix relations is already covered
by the held bounded-weight rational-value alternative. The contribution
here is the exact finite all-witness separation and the quantitative
integral selector at the later actual jump, not a new exclusion class.

## Roadmap

The finite comparison is complete at author tier 0. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/first_failure_selection|editable
investigation]] asks for the source-arithmetic alternative still needed
to make this construction or anchor completion occur at unbounded levels.
