---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/source_restrictions/evidence
desc: "Exact constants, complete finite boxes, compressed-source arithmetic and native controls."
created: 2026-10-29T05:11:14Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/source_restrictions/evidence

[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/source_restrictions/_index|..]]

[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/source_restrictions/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/source_restrictions/evidence/main.py
```

The full replay checks the 188667 two-block tuples, the complete small-forcing
graph in its stated height box, all 86736 combined sections of the retained
61-return source, the local 419-return witness, both compressed source words,
their exhibited prime sections, prefix refinements and eleven native controls.
It uses exact integers, Fraction and gmpy2. It writes only ignored output/.
Expected runtime is below two minutes, with peak memory below four GiB.

The main entry uses tools.Checker and explicit failure guards that remain
active under Python optimization. Helpers import the existing matched-path
source and lattice implementation by repository-relative location. Exact
inputs are in assets/ and in that existing owner's assets/words.json; no
cached output is evidence. The two compressed parameter tuples are the
accepted exact discovery inputs; the discovery's float scan is not needed.

**Limits.** The published Rhin premise and the mathematical reductions are
read in the proofs, not certified by this executable. The prime scan is
bounded by 5000 and the first 28 physical steps. The native tests comprise
412 actual prefix/complementary-content sections. No universal supplier,
independent tier or whole-conjecture claim follows from a successful replay.

`assets/README.md` and `util/README.md` describe the files in those
folders.
