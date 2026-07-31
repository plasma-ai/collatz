# Lot B PERTIF second-cycle keeper legs

All commands run from the repository root. `ROOT` must name a fresh
`git archive` extraction of pin
`009a3af42b189bd38eb6cf0a99a102c5c69b9313` containing the Lot B path.

```sh
ROOT=.fractal/main.collatz.verify_second_cycles/tmp/lot_b_107_2
OUT="$ROOT/reruns/manual"

python3 .fractal/main.collatz.verify_second_cycles/verify/lot_b/semantic_contradiction.py \
  --root "$ROOT" --output-dir "$OUT/semantic"

python3 .fractal/main.collatz.verify_second_cycles/verify/lot_b/linear_system_reproduction.py \
  --root "$ROOT" --output-dir "$OUT/linear" --max-period 7 --max-prefix 4

python3 .fractal/main.collatz.verify_second_cycles/verify/lot_b/page_mutation_blindness.py \
  --root "$ROOT" --output-dir "$OUT/page_mutation"
```

Each positive command exits 0 with `RESULT PASS`. The three explicit failing
inputs are, respectively:

```sh
python3 .fractal/main.collatz.verify_second_cycles/verify/lot_b/semantic_contradiction.py \
  --root "$ROOT" --output-dir "$OUT/semantic_negative" --expect-cp 20

python3 .fractal/main.collatz.verify_second_cycles/verify/lot_b/linear_system_reproduction.py \
  --root "$ROOT" --output-dir "$OUT/linear_negative" --max-period 7 \
  --max-prefix 4 --expect-witness-num -18

python3 .fractal/main.collatz.verify_second_cycles/verify/lot_b/page_mutation_blindness.py \
  --root "$ROOT" --output-dir "$OUT/page_mutation_negative" \
  --expect-identical 0
```

They must exit nonzero at S2, R3, and M3, respectively. The semantic leg is
the refutation certificate. The linear-system leg is the mandatory third
route: global cyclic row reduction, structurally disjoint from the author's
conductor/modular-residue route and the first verifier's affine-composition,
inverse-branch, rational-orbit, and Brent route. The page-mutation leg shows
that the false owner-grade consequence is not watched by the author evidence.
