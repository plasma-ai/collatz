---
name: research/g0_cycles/nonlinear_supported_generation/evidence
desc: "Exact nonlinear witnesses, cyclic fold and residue tests, finite-pool certificates and bounded balance-family optima."
tags: []
sources: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:28:46Z
---

# research/g0_cycles/nonlinear_supported_generation/evidence

[[research/g0_cycles/nonlinear_supported_generation/_index|..]]

[[research/g0_cycles/nonlinear_supported_generation/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/evidence/main.py

Default and `--quick` run the same fixed-domain check. Runtime is under a
minute in the repository environment. Arithmetic is integer or exact rational;
dependencies are the Python standard library, `tools.Checker`,
`evidence_parser`, and the repository's installed `z3-solver` for the finite
integer balance lower bounds. Z3 parallelism is disabled and each decision
has a ten-second timeout; timeout or unknown fails the check. No network,
private input or cached success output is used. All obligations remain active
under `python -O`.

The original checks cover literal positive path witnesses, quadratic escape,
recursive M17 identities, both characters, selected M5 occupation, all 21
rejected trade orders, changed-conductor controls, exact finite-pool face
certificates and exposing inequalities. They test two-row formulas through
ordinary start 501, the stated proper native block domains, M17 one-to-three
equal-clock blocks and all 203490 doubled-count words.

The fold checks replay all three exact rational affine repairs, the F13/F17
affine and polynomial controls, and all 17576 fixed-root words with $K\le8$
and $K\le A\le2K$. They rebuild the complete twelve-edge modulo-5 table,
check the exact strict mean comparison, mixed-tile carries and seven clock
condition, and replay the rational offset controls. The complete carry-fold
domain is $2\le K\le10$, $3^K<2^A<4^K$, with every phased positive
exponent word, including imprimitive presentations. The counts and limits
are stated in [the fold account](../folds.md).

The fixed positive witnesses start at 1673 and 156793. The latter fixes
source start 156793 and length 42 before target generation. Replay checks
all states, full support, literal positive occupation, exact prime balance,
both charges, rational ranks and the two explicit parity certificates.
It checks every donor resultant against every source position and verifies
the unpaid successor also against the complete 71-row source path to 1.
The local missing-prime gcd formulas are tested at all $z=7,15,\ldots,7999$.

## Retained inputs and their roles

`assets/faces.json` retains explicit finite pools, source families, integer
product multiplicities and integer dual characters. Replay rebuilds the
prime vectors from actual integer neighbors and checks their identities
and inequalities. No completeness among all supported neighbors is assumed.
`assets/controls.json` retains native cycles, words, supports and rejected
integral alternatives for the complete proper-block domains.

`assets/simultaneous_fold.json` retains the selected exact source path,
target path, support and separating prime sets. The witness was obtained
by a finite positive-path search; the search is not needed for its proof.
Replay regenerates the fixed source before testing the target, independently
of any discovery context length. Its rank and character fields are checked
against the regenerated integer vectors, not trusted as cached output.

`assets/balanced_families.json` retains exact native integer occupation
witnesses obtained by finite-pool integer optimization. For thresholds
$1,2,5,6,9,17,18,33$, replay validates the primal witnesses and asks a
fresh Z3 solver for any strictly smaller nonzero integer family in the
same 25-row M17 pool. The mathematical scope is precisely that finite
pool, at author standing; no solver result is a kernel verification.

The universal arguments are the claim proofs L9083–L9096. Finite replay
and the repository gate award no independent tier, no count-consumer premise
and no universal positive cyclic target.
