---
name: theory/g2_divergence/L786_local_row_storage_rigidity
desc: |
  A bounded-below finite-pattern energy of two adjacent binary carry
  rows, with constant or affine column weights, is bounded if every
  high finite Collatz segment increases it by at most a uniform
  constant plus odd reciprocal mass. This is a storage restriction,
  not a bound on certified pd events or a divergence exclusion.
tags: []
sources: []
id: L786
statement: |
  For the shortcut map T, let E be a two-row finite-pattern energy
  as defined in the proof: fixed finite-radius observations of the
  bits and addition carries of x and T(x), their two parities and
  genuine bottom/top markers, summed with fixed coefficients
  a(P)+i*b(P) over columns 0<=i<=h(x)+r+3. Here h(x) is binary
  length, the carries in an even row are zero, and no history or
  globally computed labels are allowed. Suppose there are constants
  X>=1, D>=0, B>=0 and C>=0 such that E(x)>=-D for all integers
  x>=X, and, for every M>=1 and positive integer x whose orbit
  x_j=T^j(x) satisfies x_j>=X for 0<=j<=M,
  E(x_M)<=E(x)+B+C*sum_(0<=j<M, x_j odd) 1/x_j.
  Then E is uniformly bounded on all positive integers. The radius,
  coefficients and constants are fixed independently of x and M.
  No bound on pd events, and no statement about divergence-only
  or history-dependent energies, is asserted. [map: shortcut T]
status: proved
tier: 2
lean: Collatz.L786.claim
depends_on: []
created: 2026-10-21T00:45:00Z
updated: 2026-11-04T23:12:29Z
---

# theory/g2_divergence/L786_local_row_storage_rigidity

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L786_local_row_storage_rigidity/_proof|_proof]]: On inputs with a long low zero block the two-row energy is a
one-row bit-window energy; exact odd-run segments, residues of
repunits modulo powers of 3 and maximal cyclic means make its slope
weight a coboundary and its linear growth rate nonpositive, which
bounds every admissible local energy.

[[theory/g2_divergence/L786_local_row_storage_rigidity/evidence/_index|evidence/]]: Exact finite controls for L786: the carry automaton of the rows x and
T(x) at the four parity pairs and its six-zero reset, its alignment
with the bits of T(x) and T(T(x)) for x up to 4096, exact odd segments
of repunit blocks at k=5, 7, 9 and odd runs of 2^(m+2)z-1 for m up to
16; controls, not the written proof's argument or the theorem.
verify/ holds the tier-2 fidelity record and the clean gate.

***

## Significance

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/carry_balance|finite-support
carry-balance sketch]] seeks nonnegative storage to pay completed
bounded-depth pd certificates from a finite initial reserve and the odd
reciprocal sum. Its zero-charge inequality already forces every energy
in the stated local class to be bounded. Increasing the fixed horizontal
radius does not create an extensive reserve in this class.

This conclusion does not refute the proposed balance: with bounded
storage it still asks for a direct reciprocal bound on completed
certificates. A reserve retaining the initial seed or the certificate
history, nonlocal top data, and an inequality assumed only on divergent
orbits are outside the claim.

## Proof

The [[theory/g2_divergence/L786_local_row_storage_rigidity/_proof|proof]]
defines the local class exactly. On inputs with a long block of low
zeros the carries vanish and the energy is a one-row energy of bit
windows. A halving segment bounds the energy of every input above by
such a value. Exact segments of halvings and odd steps, ending at
repetend families whose low bits are chosen through residues of
repunits modulo powers of 3, compare a long family with a shorter
input. The lower bound and these comparisons make the slope weights a
coboundary and then force the maximal linear growth rate of the
remaining weights to be nonpositive, which bounds the one-row energy.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L786_local_row_storage_rigidity/evidence/main.py
```

The program checks finite instances only. It runs the carry automaton
of the rows x and T(x) at the four parity pairs, its components from the
zero state and the return of all 16 carry states to zero after six zero
bits; the automaton's alignment with the bits of T(x) and T(T(x)) for
1<=x<=4096; the order of 2 modulo 3^k and the exact odd segments from
2^k(a-1)-1, for a the repunit-block quotient (2^L-1)/3^k, at k=5, 7, 9;
and the odd runs of 2^(m+2)z-1 to 4*3^m z-1, the identity T(2A-1)=3A-1
behind the proof's odd segments, for m up to 16; mutation controls show
that the alignment and the endpoints can fail. These controls are not the
written proof's argument and establish neither the arbitrary-radius
conclusion nor the theorem; the theorem rests on the proof and on the
kernel declaration `Collatz.L786.claim`.

## Current standing

Proved, holding at tier 2: the declaration named in the `lean:` field,
`Collatz.L786.claim`, is kernel-proved, has type
`Collatz.L786.statement`, renders the whole statement, and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide; the card records no `assumes: compiler`). The independent
whole-statement fidelity audit of that declaration is retained under
[[theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/statement_fidelity/_index|evidence/verify/statement_fidelity/]]:
on the subject frozen at 2026-11-04T22:23:03Z (the `statement:` field
above with its `[map: shortcut T]` convention,
`lean/Collatz/G2Divergence/L786_LocalRowStorageRigidity/Statement.lean`,
the `claim` declaration of its `Proof.lean`, the Core modules, the L786
row of `lean/Manifest.json` and the toolchain files, and for the grade
the section "The exact class" of [_proof.md](_proof.md)), the reviewer
(fresh-context reviewer, Claude Opus 5.5; `report.md`, examined
2026-11-04) returned **refutation-failed** -- "Every convention the field
itself states is rendered exactly" -- and the grader (separately spawned
fresh-context grader, Claude Opus 5.5, distinct from author and
reviewer; `grade.md`, graded 2026-11-04) graded the report **PASS** and
asserted tier 2 for L786 as of 2026-11-04T22:23:03Z. The audit covered
declaration types only; proof bodies rest on the kernel and the axiom
audit. The statement defines the energy "as defined in the proof", and
the reviewer's assignment omitted the proof's definition section "The
exact class", which the report disclosed as unresolved; the grader read
that section, checked every convention it fixes against `Statement.lean`
and ruled the omission resolved and not material. The report discloses
reading the `Proof.lean` header comment, a few lines past the allowed
reading depth and the four opening lines of the `claim` proof body, all
supplied subject text; the grader ruled the exposure immaterial by the
content test, and the record's filing page states both rulings. The
warrant is bound to the non-author clean gate of 2026-11-04 (receipt
`wiki/theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/clean_gate/clean_gate.json`,
with the captured log `clean_gate_log.txt` beside it), run from
2026-11-04T22:30:17Z to 22:58:21Z over a fresh archive of the whole
`lean/` tree of the commit of 2026-11-04T22:23:03Z, the reviewed tree,
exit 0, which built the claim's modules, reported `AUDIT PASS` with 0
compiler axioms over 139 claims and matched the committed self-test
stamp. The warrant is keyed to the build inputs under `lean/`. Under the
carry-forward rule (`docs/verification.md` "Exact subjects and durable
evidence"), which overrides the grade's own wording about later changes
to them, the warrant carries forward over every later change to the
build inputs while (a) the ordinary gate passes and (b) the claim's
statement is unchanged in meaning: its declaration
`Collatz.L786.statement`, every definition it reaches, its manifest row
over every field both rows carry except `module`, and the `statement:`
field above. The field incorporates the section "The exact class" of
the proof by reference, and the grade binds that section with the
field: a change to its meaning ends coverage until the claim is
re-graded. A later change under `lean/` does not lower this card; only a
change that ends coverage is listed here, with what it touched, until
the claim is re-graded, and none is listed. The carry-forward check last
ran on 2026-11-04, from the bound tree to that day's tree, and found the
statement unchanged in meaning. No outside theorem or other claim is
used as a premise.

## Roadmap

The scoped storage restriction is closed: kernel-proved, and holding at
tier 2 on the fidelity record under `evidence/verify/statement_fidelity/`
and the non-author clean gate under `evidence/verify/clean_gate/`. The
linked carry-balance sketch still owes a nonidentity payment law for one fixed
positive integer orbit; this claim supplies no such law.
