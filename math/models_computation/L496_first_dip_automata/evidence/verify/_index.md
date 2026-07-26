---
name: models_computation/L496_first_dip_automata/evidence/verify
desc: |
  Second-route check for L496, preserved from the fresh-context
  adversarial verification round: three independent construction
  routes for the fresh-dip family (direct class-row subtraction
  with no automaton products, dip-within difference, running-union
  event difference) with the verifier's own Hopcroft and Moore
  minimizers: full statement size tables, C10c closure, oracle
  bridge, survivor identity, horizon push, and Myhill-Nerode
  minimality certificates in full mode. Exit 0 = green.
tags: []
sources: []
created: 2026-07-23T22:35:47Z
updated: 2026-07-23T23:12:32Z
---

# models_computation/L496_first_dip_automata/evidence/verify

[[models_computation/L496_first_dip_automata/evidence/_index|..]]

[[models_computation/L496_first_dip_automata/evidence/verify/aut.py|aut.py]]:
the verifier's own exact automata toolkit, written from the statement
text alone before any author evidence code was read: complete DFAs
with lazy abstract-state construction, products, Hopcroft and Moore
minimization, trimming, and canonicalization, all in exact integer
arithmetic.

[[models_computation/L496_first_dip_automata/evidence/verify/l436.py|l436.py]]:
the frozen independent checker, written from the statement and proof
prose before the author pipeline was opened: builds the fresh-dip
family by three construction routes that never share the author
pipeline's product order (direct class-row subtraction with no
automaton products, dip-within product, running-union event
difference), proves the three minimal automata pairwise isomorphic,
then checks chain containment and disjointness, the emptiness
staircase, the oracle bridge (exhaustive to 2^16 plus random 63- and
80-bit), the survivor identity, state counts against the statement
rows, the horizon push, Myhill-Nerode minimality certificates against
a pure orbit-simulation oracle, and three planted-mutation legs.
Exact integer arithmetic, no floats.

[[models_computation/L496_first_dip_automata/evidence/verify/run.py|run.py]]:
the entry point: runs the frozen checker with `--quick` in a scratch
cwd (still the full statement range plus push levels, ~5 minutes),
loads its JSON results, and gates on every boolean flag, with the
horizon-push pattern and the member-level h reading at (3, -1)
asserted false by whitelist. Exit 0 = green.

***

**Provenance.** `l436.py` was written by the fresh-context verifier
of the spectral band from the L496 statement and _proof.md prose alone,
preserved
before the author evidence code or outputs were opened, and is
committed here verbatim, together with the same verifier's automaton
toolkit `aut.py`. Its three
construction routes never share the author pipeline's product
order: route D builds one lazy trie/derivative automaton per
(rig, j) from per-class interval rows with the subtraction done at
the arithmetic level, route B intersects its own dip-within
automata, route E takes a running-union event difference — and the
three minimal automata are checked pairwise isomorphic before any
size is compared to the statement tables. The Myhill-Nerode leg
(full mode) certifies minimality algorithm-independently:
per-state representative words plus distinguishing extensions,
verified pairwise against a pure orbit-simulation oracle
(160,461 + 5,886 + 5,151 pairs at 567/109/102 states).

**Preserved labels.** The preserved checker's internal `L436` labels
are the ledger id this claim carried when the checker was written
(now `L496`); its docstring's statement path
`L436_first_dip_automata/` is that era's directory name for what is
now `L496_first_dip_automata/`. The labels, the path, and the
checker filenames are preserved as written and explained here
rather than rewritten; provenance is the origin commit and the
diff history against it — no hashes, no seals.

**Running it.** `python3 run.py` (~5 minutes; exact integer
arithmetic throughout): runs the preserved checker with `--quick`,
which still builds the FULL statement range (j <= 18, 18, 12) plus
the push levels (19, 20 at m = 3; 13, 14 at m = 5), and gates on
every boolean flag with the horizon-push pattern and the
member-level h reading asserted false by whitelist. Running
`python3 l436.py` bare in a scratch directory adds the
Myhill-Nerode certificate leg (substantially longer).
