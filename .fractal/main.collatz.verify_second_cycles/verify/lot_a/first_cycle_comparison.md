# Lot A comparison with the preserved first cycle

This comparison was written only after
`attack_list_prefreeze.md` had been fixed on disk (SHA-256
`52d184a30b2ebb73c593049e086f9cefc694c8e04c94106e4719075321c3be17`).
The preserved first-cycle record read was exactly `README.md`, `_index.md`, and
`lot_d_disjoint.py` under the pinned package's `evidence/verify/` directory.

## First-cycle route and coverage

The first verifier's tape route is a **word-prefix endpoint automaton**.  It
starts from `(N,A,C,R,a)=(0,1,0,0,0)`, appends each possible next letter, uses
`(a+letter)&1` to select the residue lift, and propagates the endpoint and
carry.  It thereby checks all-low, closed/canonical residues, the digit formula,
and all-ones tightness through a command-line depth (17 in the documented
positive command).  Its anchor route enumerates anchor tuples, builds the tape
state with the same endpoint automaton, and compares it with a separately coded
`anchor_state` recurrence.  It checks the dictionary, ceiling, bounded boundary
implication, odd-gap scope equivalence, and existence of false converses on
173,766 stage-cases.  Its sole preserved mutation deletes the letter from the
digit formula.

The first anchor recurrence is materially the same primitive as the author's
`anchor_state`: both update
`carry = 3**d * carry + 2**H * (2**g - 1)`, then update `D,H`.  Therefore the
first leg is disjoint from the author's **tape lift search** but not a sufficient
second-cycle reproduction route for the anchor recurrence itself.

## Overlap decisions

1. The predeclared universal transition-table attack overlaps the first
   endpoint automaton.  I retain only the symbolic two-branch derivation and
   edge cases; I will not count a second endpoint-graph sweep as a new attack.
2. The predeclared seed-first residue census is absent from the first record and
   is retained.  It reverses both earlier generation directions: residues are
   the exhaustive domain and words are observed outputs, so no parity lift is
   selected by either the author's replay test or the first verifier's digit
   formula.
3. The backward/preimage candidate is not present, but a generic affine-matrix
   compositor is more disjoint on the anchor side and is selected instead.
4. The intermediate-parity attack partially overlaps the first verifier's
   append-letter simulation.  It is refocused to prefix congruence/oddness and
   generic matrix composition, with no copy of either `anchor_state` function.
5. A broad beyond-bound anchor sweep overlaps the first verifier's larger
   suites.  It is refocused to (i) an exact independent reproduction of the
   author's original 54,486/4,974/12,108/7,134 census and smallest witnesses,
   and (ii) algebraically generated arbitrary-order boundary cases rather than
   another cosmetically wider box.
6. The exact deficit-transition and backward-block proof audit is absent and is
   retained.
7. The first leg observes a false converse and a smallest tuple in its own
   mixed domain.  It does not reproduce all four original census counts by a
   distinct primitive, so that exact-count surface is retained.
8. The first leg checks the arithmetic equivalence between `carry % 3 != 0`
   and odd final gap on its finite tuples.  It does not check whether the cited
   transfer page actually defines the high branch/fence as quoted or whether a
   tier-0 assertion is consumed.  The entailment/dependency attack is retained.
9. No L601 definition-versus-equivalence audit appears; retained.
10. The preserved leg checks some displayed formulas but not each consequence
    sentence (especially branch identification and untouched marginals);
    retained.
11. No frozen author-driver rerun appears in the preserved leg; retained as a
    required reproducibility check.
12. Only the drop-letter mutation appears.  The per-report-site mutation-teeth
    audit, including the other three advertised mutations and every positive
    check, is absent and retained.
13. No finite-versus-universal proof-source audit appears; retained.
14. No live-ledger dependency audit appears; retained.

## Attack families absent from the preserved first cycle

At least four structurally new families are fixed and will be exhibited:

- exhaustive **seed-first** enumeration of the residue ring, deriving words as
  orbit outputs rather than choosing lifts from words;
- generic **affine 2-by-2 matrix composition** for word/block maps and anchor
  congruences, avoiding both copies of the custom anchor recurrence;
- a **definition/entailment and live-tier audit** of L601, L577, and the
  transfer-page consequences;
- a **17-site mutation-teeth audit** of the author driver rather than one
  advertised mutant.

The first two are computational attacks; the latter two target exactly the
proof/evidence surfaces a finite endpoint automaton cannot adjudicate.

## Selected disjointness triple

- **Author:** enumerate words; at each prefix search the two residue lifts by
  replaying `T`; compute anchors with a bespoke `(D,H,C)` recurrence.
- **First verifier:** enumerate word-prefix states; select a lift from the
  current endpoint and letter; compute anchors with the same bespoke
  `(D,H,C)` recurrence and compare to its endpoint automaton.
- **Second verifier:** enumerate every seed residue directly and observe its
  word/endpoint (no lift selection); independently compose generic exact affine
  matrices and solve their congruences for anchor tuples (no bespoke
  `anchor_state`).

The residue census cannot share a missed-lift or circular digit-selection bug
with either word-first route because it never chooses a lift.  The matrix leg
cannot share an index/update bug in the two custom anchor recurrences because it
has no `D,H,C` update routine: its constants are products of generic affine
letter/block matrices, checked back against direct integer orbit evaluation.
The common Collatz map and modular arithmetic are the statement being tested,
not an enumeration primitive.

