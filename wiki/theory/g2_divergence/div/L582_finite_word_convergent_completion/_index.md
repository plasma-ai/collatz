---
name: theory/g2_divergence/div/L582_finite_word_convergent_completion
desc: |
  L582 (finite-word convergent completion): every finite nonzero
  parity word has an honest positive-integer completion to a power
  of two -- the realizer is exact, (2^E - c_u)/3^O with E solving a
  primitive-root congruence -- so every finite pd/reset/tame
  transcript occurs on convergent orbits. Upgrades the
  forced_window_reduction route's 19/19 realizability probe to an
  all-words theorem; the brick under the transport-depletion
  verdict. Map: T, shortcut clock.
tags: []
sources: []
id: L582
statement: |
  Setting: positive shortcut orbit T(x) = (3x+1)/2 (x odd), x/2
  (x even); the parity word of an orbit records x_j mod 2 before
  each step. For a finite binary word u of length N with O >= 1
  ones, put O(j) = #{i < j : u_i = 1} and the affine carry
  c_u = sum over one-positions j of 3^{O-O(j)-1} 2^j, so that
  following u maps x to T_u(x) = (3^O x + c_u)/2^N. CLAIM:
  (i) gcd(c_u, 3) = 1 (the last one-position contributes 2^{j*},
  every earlier one a positive power of 3);
  (ii) ord_{3^O}(2) = 2*3^{O-1} = phi(3^O), i.e. 2 is a primitive
  root mod 3^O;
  (iii) hence there are arbitrarily large integers E with
  2^E == c_u (mod 3^O), and for every such E with E >= N+2 and
  2^E > c_u, the integer n_E = (2^E - c_u)/3^O is a positive
  integer whose T-orbit realizes u, satisfies T_u(n_E) = 2^{E-N},
  and therefore reaches 1;
  (iv) consequently EVERY finite nonzero parity word is realized
  by a positive-integer orbit that converges, and every D3/pd
  certificate displayed inside u remains valid on the completion:
  the tail 0^{E-N} (10)^inf places its first one at distance >= 2
  from the cutoff, so every tail contribution to a D3 score inside
  u is 3 - 2k < 0. [map: T, shortcut clock; parity-cylinder
  coordinates; the bijection step cites L260(T1)]
status: proved
tier: 0
lean: Collatz.L582.claim
depends_on:
  - L260
created: 2026-07-29T21:15:00Z
updated: 2026-10-07T20:26:40Z
---

# theory/g2_divergence/div/L582_finite_word_convergent_completion

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L582_finite_word_convergent_completion/_proof|_proof]]: Proof of L582: the carry-unit congruence, the primitive-root
order induction (with the evenness step displayed), the
bijection step through L260(T1), and the tail-score preservation
of displayed pd certificates.

[[theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence/_index|evidence/]]: Machine evidence for L582: exhaustive materialization over all
502 nonzero words of length 1..8 -- carry, discrete log over the
3-smooth order, realizer n_E, true T-orbit run with parity-word
match, power-of-two endpoint, and convergence to 1 -- plus the
primitive-root certificate at O = 3039. verify/ holds the adopted
independent verify legs and their in-repo rerun recipes. Exact
integer arithmetic; exit 0 = green.

***

**Significance.** The realizability side of the
[[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_minimum_bound/_index|windowed_minimum_bound]]
door's critical-mechanical-word fence, carried as a theorem for ALL
words: any finite transcript of pd/reset-seed certificates, tame
multiplier inequalities, depth and multiplier-peak witnesses, and exact
branch realization occurs on an honest CONVERGENT positive-integer
orbit — so no finite or local bound derived from such a transcript can
prove the door's clause (iii) (SC_HIRC), and a proof must consume one
fixed escaping integer at unbounded precision. This is the brick under
the transport-depletion verdict on the
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/reset_chain_transience/_index|reset_chain_transience]]
route (its first-increment coupling test, answered NEGATIVE), and it
upgrades the
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/forced_window_reduction/_index|forced_window_reduction]]
route's Obstruction 3 (its 19/19 realizability probe) to an exhaustive
statement.

**Novelty, honestly.** No novelty is claimed. The parity-vector
bijection is folklore (L260's own WHAT IS NOT CLAIMED clause (4)
records this); the primitive-root fact is classical; the
completion-to-a-power-of-two construction is elementary and plausibly
folklore in the 3x+1 literature (Terras/Everett parity-vector
results, Lagarias's surveys). The survey debt rides the roadmap below
and is paid before any novelty language. What is corpus-new is only
the exhaustive form replacing the recorded probe.

**Dependency roles.**
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260(T1) is cited by the
bijection step, as the statement's map bracket records]]. L260 is
author-recorded (tier 0): its kernel declaration `Collatz.L260.claim` and a
reproduction leg under its `evidence/verify/` are retained, with an
independent whole-statement fidelity audit on file as of 2026-09-17,
whose verdict is refuted-as-stated (some clauses of L260's statement are
not conjuncts of its Lean statement; the T1 realizer and bijection legs
are) and whose grade, PASS, asserts no tier; no graded refutation review
is on file. The map bracket was reworded once to drop the stale tier gloss
on that citation ("L260(T1), tier 2" became "L260(T1)"); the statement's
mathematical content is unchanged, the text this card's fidelity audit
read, the statement as of 2026-07-31, is identical to the statement as of
2026-09-17, the last before the rewording, and `Collatz.L582.claim` is
untouched. On 2026-10-07 this paragraph's account of L260's audit and of
the audited text's date was corrected to match those records. This card
is author-recorded; its retained record (the kernel triple and an
ungraded fidelity audit) does not meet the tier-2 law.

**Standing.** Kernel-checked and author-recorded (tier 0).
(i) The named kernel declaration `Collatz.L582.claim` exists and passes
the universal axiom audit (standard trio, no sorry, no native_decide).
(ii) An isolated fresh-context non-author fidelity reviewer, auditing the
subject as it stood on 2026-07-31T05:07:52Z, returned
**fidelity-confirmed** — the declaration renders the ledger statement's
four clauses without a dropped quantifier, hypothesis,
fence, map convention, or certificate clause, with every total
definition fenced before it contributes to the conjunction; the full
audit report is adopted at `evidence/verify/fidelity_report.md`, and the
report itself says it is only the whole-statement correspondence half
and does not move the ledger tier. No separate fresh-context grader
graded it, no non-author clean-checkout gate is recorded, and no grader
or decider asserted the tier; the tier law has required all three since
2026-09-17, so the record warrants no tier 2. The statement was reworded
once after the audit (see the dependency roles above), so a fresh audit
should cover the current statement.
(iii) The adversarial history beneath it: the whole statement survived
the independent batch fresh-context adversarial verification charged to
refute the row frozen on 2026-07-29; its verdict is
**refutation-failed** on a structurally disjoint harness — residue-first
parity-cylinder enumeration, baby-step/giant-step discrete logarithms, and
a closed-form evaluation of the infinite D3 tail — covering all 2,036
nonzero words through length 10, including the clause (iv) surface the
author leg does not exercise. The adopted keeper leg, its exact witness
table, and the self-contained in-repo rerun recipe live under
`evidence/verify/` — the durable record of that verification. The
batch verification's grading record remains incomplete as annotated:
the adjudication was recorded only by a role phrase naming no grader —
the second grader is unnamed, and no durable pass/void grading record
accompanies that move (found by a later fresh-context verification,
reporting on 2026-07-30; annotated here, not repaired by invention — see
the verification record below). With no retained grade, that review
warrants no tier 1 either. The card asserts no tier of its own.

## Roadmap

- [x] **Verify leg:** independent fresh-context adversarial pass
  complete — the whole statement survived the batch verification's disjoint
  harness (refutation-failed).
- [ ] **Tier-2 gate:** a graded fresh-context fidelity review of the
  current statement, a non-author clean gate and an asserting grade or
  decision; the kernel triple (`Collatz.L582.claim`) and the ungraded
  non-author fidelity audit (fidelity-confirmed;
  `evidence/verify/fidelity_report.md`) are retained.
- [ ] **Survey debt:** the parity-vector completion literature
  (Terras 1976, Everett 1977 — *Iteration of the number-theoretic
  function f(2n)=n, f(2n+1)=3n+2*, Adv. Math. 25 (1977) 42–45 —
  and Lagarias's surveys) read before any novelty language is added
  here or at any consumer.

## Verification record

The L582 verification RECORD — this card's tier paragraph, the
evidence page's verify-leg entry, and the cited batch report/harness
— was adjudicated **refuted-as-stated** in the report of the later
fresh-context verification, filed on 2026-07-30 and retained as a
readable copy at
`theory/g2_divergence/L393_exact_factorization/evidence/verify/assets/batch_report.md`.
Record defects only: the row's mathematics and its ledger standing
were not re-adjudicated and are untouched. Defects found:

- the corpus-local adoption bundle was missing — no `evidence/verify/`
  tree existed, and the keeper leg was cited only at a
  path outside the repository (repaired: the bundle now lives at
  `evidence/verify/`);
- the second grader was unnamed — the recorded role phrase names no
  vehicle and carries no durable pass/void grading record (annotated
  honestly in the tier paragraph; no name is invented);
- the advertised literal rerun recipe depended on uncommitted runtime
  paths (a machine-local venv and frozen tree) and exited 127 from
  committed bytes (repaired: the `evidence/verify/` recipes use only
  in-repo artifacts).

What survives: the batch harness reconstructs green from committed
bytes — 9/9 grouped checks over 2,036 words, the regenerated table
byte-identical to the committed one, the negative control red — and
the independent record audit replayed all 2,036 certificates
by a third route (last-letter-first reconstruction plus direct integer
replay), confirming the stated author/verifier structural
disjointness. The defects are adoption-surface defects, not
mathematical ones.

## Later record reconciliation

A later fresh-context verification froze the L582 record as of
2026-07-31T10:06:08Z and returned **refuted-as-stated** on the record only:
at that freeze, the adopted bundle still named no second grader and carried
no durable verdict-bearing commissioning/grading record. The underlying
all-word completion theorem and its executable mathematics survived that
audit.

That defect is recorded, not erased. The later mainline adoption of
2026-07-31T14:08:07Z adopted the non-author
`evidence/verify/fidelity_report.md`, whose overall verdict is
`fidelity-confirmed` for the whole statement frozen on
2026-07-31T05:07:52Z, and paired it with the existing kernel triple
`Collatz.L582.statement` / `.claim` / `.refutation` on the
standard axiom trio. That audit is ungraded, with no non-author clean gate
and no asserting grade or decision, so the card is author-recorded (tier 0)
under the tier law, as the standing paragraph records. No statement repair
is owed by that verdict.
