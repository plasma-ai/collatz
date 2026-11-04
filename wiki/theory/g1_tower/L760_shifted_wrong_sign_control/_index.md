---
name: theory/g1_tower/L760_shifted_wrong_sign_control
desc: |
  A proper dyadic row can have the wrong real sign while its
  approximant satisfies the preceding-run 3-adic congruence.
  Its nontrivial reduced denominator supplies a separate exit.
tags: []
sources: []
id: L760
statement: |
  Put d=1990028, a=3154117, D=3^d, x=2^a, q=x/D,
  g=a-d, N=D-2^d,
  P=1-8z+6z^2+14z^3+16z^4, and
  Q=1-10z+24z^2-16z^3+16z^4-16z^5.
  Then a=floor(d log_2 3)-2, 1/8<q<1/4, and
  QH-P is divisible by z^9 for
  H=1+2z+2z^2+2z^3+4z^4+8z^5+16z^6+32z^7+32z^8.
  The polynomials are coprime, P(q)<0<Q(q), and
  xi=-(N/D)P(q)/Q(q) is positive, is a unit at 3,
  and satisfies 2^g xi+1=0 modulo 3^d in Z_(3).
  Its reduced denominator is greater than one.
  Thus wrong sign need not be accompanied by failure of the
  preceding-run 3-adic congruence. This finite control is not
  an integer realizer or a counterexample at the required
  logarithmic-window contact scale.
status: proved
tier: 2
lean: Collatz.L760.claim
depends_on: []
created: 2026-10-20T20:19:31Z
updated: 2026-11-04T23:12:29Z
---

# theory/g1_tower/L760_shifted_wrong_sign_control

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L760_shifted_wrong_sign_control/_proof|_proof]]: Shifting a known proper rational model preserves its wrong
sign while making its leading coefficients satisfy the
preceding-run congruence exactly.

[[theory/g1_tower/L760_shifted_wrong_sign_control/evidence/_index|evidence/]]: Evidence lane for L760, which holds only its verification records:
verify/ holds the independent whole-statement fidelity audit record that,
with the kernel proof `Collatz.L760.claim` and the non-author clean gate,
warrants the card's tier 2.

***

**Area frame.** This is a failure control for
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|evaluated
residual selection]].

## Significance

The real-sign test and the single preceding-run congruence
do not cover every proper dyadic row. This example passes
that congruence while retaining the wrong sign. Its
nonintegrality is a different arithmetic certificate.

The contact length is nine, far below the required window
length at the displayed depth. No uniform selector is
refuted, and no literal Collatz realizer is supplied.

## How to verify

Read [_proof.md](_proof.md) and run the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/evidence/_index|exact
evidence]]. The large powers are recomputed as integers.
No decimal approximation or cached sign result is used.

## Current standing

Proved, holding at tier 2: the declaration named in the `lean:`
field, `Collatz.L760.claim`, is kernel-proved, has type
`Collatz.L760.statement`, and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide; its
large-number facts are checked by `decide +kernel`, and the card
records no `assumes: compiler`). Its statement renders the whole
field: "The polynomials are coprime" is read for P and Q, as
coprimality of their images over the rationals; "not an integer
realizer" is the reduced-denominator conjunct; and the closing clause
about the required logarithmic-window contact scale, a scale the field
does not define, is an interpretive disclaimer that is not rendered.
The independent whole-statement fidelity audit of that declaration is
retained under
[[theory/g1_tower/L760_shifted_wrong_sign_control/evidence/verify/statement_fidelity/_index|evidence/verify/statement_fidelity/]]:
on the subject frozen at 2026-11-04T22:23:03Z (the `statement:` field
above,
`lean/Collatz/G1Tower/L760_ShiftedWrongSignControl/Statement.lean`,
the `claim` declaration of its `Proof.lean`, the L760 row of
`lean/Manifest.json` and the toolchain files), the reviewer
(fresh-context reviewer, Claude Opus 5.5;
`wiki/theory/g1_tower/L760_shifted_wrong_sign_control/evidence/verify/statement_fidelity/report.md`,
examined 2026-11-04) returned **refutation-failed** -- "There is no
fidelity defect" -- and the grader (fresh-context grader, Claude Opus
5.5, separately spawned and distinct from author and reviewer;
`grade.md` beside the report, graded 2026-11-04) graded the report
**PASS**, ruled the readings above faithful, and asserted tier 2 for
L760 as of 2026-11-04T22:23:03Z. The grader also found P, Q and H
pairwise coprime over the rationals, so every reading of the
coprimality clause is true. The audit covered declaration types only;
proof bodies rest on the kernel and the axiom audit. No exposure is
disclosed, and the grader found none. The warrant is bound to the
non-author clean gate of 2026-11-04, filed under L786 (receipt
`wiki/theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/clean_gate/clean_gate.json`,
with the captured log `clean_gate_log.txt` beside it), run from
2026-11-04T22:30:17Z to 22:58:21Z over a fresh archive of the whole
`lean/` tree of the commit of 2026-11-04T22:23:03Z, the reviewed tree,
exit 0, which built the claim's modules, reported `AUDIT PASS` with 0
compiler axioms over 139 claims and matched the committed self-test
stamp. The warrant is keyed to the build inputs under `lean/`. Under
the carry-forward rule (`docs/verification.md` "Exact subjects and
durable evidence"), which overrides the grade's own wording about
later changes to them, the warrant carries forward over every later
change to the build inputs while (a) the ordinary gate passes and (b)
the claim's statement is unchanged in meaning: its declaration
`Collatz.L760.statement`, every definition it reaches, its manifest
row over every field both rows carry except `module`, and the
`statement:` field above. A later change under `lean/` does not lower
this card; only a change that ends coverage is listed here, with what
it touched, until the claim is re-graded, and none is listed. The
carry-forward check last ran on 2026-11-04, from the bound tree to
that day's tree, and found the statement unchanged in meaning. The
general algebra is on the proof page; its one explicit large-depth
sign and size input is also checked by the retained executable
evidence.

## Roadmap

- [x] Tier 2: the independent whole-statement fidelity audit of
      `Collatz.L760.claim` as of 2026-11-04T22:23:03Z -- the
      reviewer's report (refutation-failed), the separate grader's
      grade (PASS, tier 2 asserted) and their assignments -- is filed
      under `evidence/verify/statement_fidelity/`, with the non-author
      clean gate of 2026-11-04 filed under L786's
      `evidence/verify/clean_gate/`.
- [ ] Keep both this control and the target-scale hypotheses
      in any proposed arithmetic-or-sign selector.
