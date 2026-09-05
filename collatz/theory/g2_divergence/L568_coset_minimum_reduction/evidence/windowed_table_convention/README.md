---
name: theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_convention/README
title: L568 maintained convention leg
desc: |
  Freeze and rerun recipe for the maintained convention leg: the two
  card fragments the semantic pin recognizes (quoted verbatim,
  whitespace-normalized on comparison), the frozen historical table's
  content digest, the exact invocation, and the re-freeze rule for
  deliberate card-clause edits.
tags: []
sources: []
created: 2026-08-05T00:00:00Z
updated: 2026-08-05T00:00:00Z
---

# L568 maintained convention leg

This is the maintained convention leg named by the steward's repair shape
on the claim's verification record: it audits that the card's live
`statement:` still carries the ruled table conventions and the live
recomputation sentence, and that the frozen historical harness's committed
table is byte-unchanged. The frozen historical leg at
`evidence/windowed_table_independent/` stays untouched — its aggregate
anchors on its own historical pin and is not this leg's object.

## Freeze

This README freezes the leg's pin by content; the commit that introduces
or re-freezes this file is the leg's convention pin. `main.py` recognizes
exactly these two card fragments (whitespace-normalized before
comparison):

1. `chain-head (least odd y with 2y < D per chain), per-prime (<2>-side
   family), chain-deduped, nine-rung reading`
2. `an independent exact recomputation in the live evidence tree`

and the frozen table by digest:

- `windowed_table.csv` sha256
  `0a54b76dee8e9d2e541540b56c2757ad07b8fb58300a670d391c037e9684b126`

A red run marks divergence between the live card (or the frozen table)
and this freeze. A deliberate card-clause edit re-freezes `main.py` and
this README together, at the owner's pen, in the same commit.

## Exact rerun

From the repository root:

```sh
python3 collatz/theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_convention/main.py
```

Expected terminal line: `CONVENTION_CURRENT PASS`. The leg reads only the
live card bytes and the committed table; no float, tolerance, or external
data enters the check.
