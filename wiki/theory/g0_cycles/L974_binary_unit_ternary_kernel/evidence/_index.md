---
name: theory/g0_cycles/L974_binary_unit_ternary_kernel/evidence
desc: >-
  Exact finite tests of binary normalization, all unit ternary
  restrictions through depth six, positive inverse words, literal
  clocks, and closure in both bases. No kernel finiteness is inferred.
tags: []
sources: []
created: 2026-10-21T22:52:30Z
updated: 2026-10-21T22:52:30Z
---

# theory/g0_cycles/L974_binary_unit_ternary_kernel/evidence

[[theory/g0_cycles/L974_binary_unit_ternary_kernel/_index|..]]

[[theory/g0_cycles/L974_binary_unit_ternary_kernel/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L974_binary_unit_ternary_kernel/evidence/main.py
```

The driver uses exact integers and the shared `Checker`, has no external
data or private inputs, writes nothing, and normally takes under ten
seconds. It has no reduced mode. Its domains are:

- Every binary residue `0<=r<2^a` for `a=0..8`, with lifted arguments
  `n=0,1,2,7,31`: 511 residues. It checks the actual parity words,
  odd counts, unit constant terms and affine endpoints.
- Every ternary unit `0<r<3^k` for `k=1..6`: 728 restrictions. It
  constructs the positive inverse word, checks `k<=A<=4k` and
  `0<s<2^A`, and walks every step at the same five lifted arguments.
- The one-block predecessor for all positive units below 730, including
  the four-step case `7 <- 37`, and named whole words at `(k,r)`
  equal to `(1,1)`, `(1,2)`, `(2,5)` and `(2,7)`.
- All five digit restrictions on those 728 unit representatives,
  with literal evaluation and a check sensitive to deletion of `+1`.
  The all-one chain is checked through twelve digits.
- Every initial unit state at levels `e=1..3` and every target unit
  state at levels `e+k`, `k=0..2`: 4732 ordered state choices.
  The constructed binary origins, complete lifted words at the same
  five arguments and bound `A<=4k+2e+2*3^(e-1)-1` are checked.

These are finite controls of the
[[theory/g0_cycles/L974_binary_unit_ternary_kernel/_proof|uniform written proof]].
They neither enumerate distinct basin functions nor prove that a
binary, ternary or mixed kernel is finite. Incorrect parities, endpoints,
coefficient bounds or clocks fail the driver, including under `python -O`.
