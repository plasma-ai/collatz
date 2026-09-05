---
name: research/spine_potential/reaching_one_iff_kills_l315/leads/keyhole_information_ledger/evidence
desc: |
  Exact stdlib evidence for the corrected keyhole information hierarchy:
  exhaustive first-two-rung fiber tables, sampled deep coherence and sheet
  checks, the preperiod and lift counterexamples, the anchor-membership
  certificate through (149,94), and the cylinder-inhabitation witness
  driver (diagonal TIF*-class words in every cylinder, exhaustive at
  (8,5)), with two scratch-copy mutation audits.
tags: []
sources: []
created: 2026-07-31T02:58:33Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/reaching_one_iff_kills_l315/leads/keyhole_information_ledger/evidence

[[research/spine_potential/reaching_one_iff_kills_l315/leads/keyhole_information_ledger/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/leads/keyhole_information_ledger/evidence/main.py|main.py]]: ...

[[research/spine_potential/reaching_one_iff_kills_l315/leads/keyhole_information_ledger/evidence/mutation_audit.py|mutation_audit.py]]: ...

[[research/spine_potential/reaching_one_iff_kills_l315/leads/keyhole_information_ledger/evidence/tif_witness.py|tif_witness.py]]: ...

[[research/spine_potential/reaching_one_iff_kills_l315/leads/keyhole_information_ledger/evidence/tif_witness_mutations.py|tif_witness_mutations.py]]: ...

***

`main.py` is stdlib-only and takes `--output-dir`, defaulting to `output/`
beside itself. It runs thirteen named checks, and exits 0 only if every one
passes (check 13 runs the witness driver as a subprocess and fails on its
nonzero exit or a truncated run):

1. the prefix/residue bijection exhaustively at lengths 8 and 19;
2. residue and bare-label count laws, including exact label counts through
   \((84,53)\);
3. all 18 two-rung label-sequence fibers;
4. the pigeonhole quantifier correction;
5. unit-stratum canonical-lift collisions;
6. cross-rung coherence, exhaustive at \(8\to19\) and sampled at the two
   deeper transitions;
7. all-threshold equivalence classes at both exhaustive rungs;
8. single-threshold \(D/64\) equivalence classes;
9. the universal preperiod counterexample at four rungs;
10. the corrected unit/gcd-stratum sheet criteria;
11. the integer-versus-eventually-all-one finite-reading witness;
12. the exact anchor-membership certificate through \((149,94)\);
13. the cylinder-inhabitation witness driver `tif_witness.py` beside it —
    nine further named exit-determining checks: construction
    wellformedness; cylinder/rung-reading agreement with the integer seed
    (seed-1 prefix at \(A=84\): the residues and canonical numerators at
    all four certified rungs); the diagonal certificates (a verified kill
    position per handled integer, the forced branch demonstrably firing);
    exact pd decisions from built suffix maxima plus a proved future
    bound, with the \(5d\ge3j+9-2z_j\) necessity at every pd time and zero
    shallow pd times past block \(\lfloor(5V-5)/3\rfloor\) for
    \(V\in\{3,5,8\}\); exact-rational strict DIV\* growth at every block
    end plus the integer certificate \(3^{O_N}\ge2^{N+\lfloor N/5\rfloor}\);
    a support tally labelled finite-evidence-only; the general-\(A\)
    \(1^\infty\)-extension identity at all four certified rungs for three
    prefixes; the sweep over ALL 256 cylinders at \((8,5)\); and 64
    deterministic cylinders at \((19,12)\).

`mutation_audit.py` edits scratch copies only and requires seven planted
mutations to fail at their named checks; `tif_witness_mutations.py` does
the same for five mutations of the witness driver (the diagonal choice,
the carry sign-site, the run schedule, the pd future bound, the
\(1^\infty\) sign).

Exact rerun:

```sh
python3 evidence/main.py --output-dir /tmp/keyhole-ledger-output
python3 evidence/mutation_audit.py --output /tmp/keyhole-ledger-mutations.json
python3 evidence/tif_witness_mutations.py --output /tmp/keyhole-tif-mutations.json
```
