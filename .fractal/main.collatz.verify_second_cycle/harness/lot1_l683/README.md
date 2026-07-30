# L683 independent second-cycle harness

This standard-library harness is independent of the first-cycle
`verify_garcia_tal` docket: it uses new code, the explicit seed
`68320260730`, direct forward shortcut-orbit scans, and exact Abel
summation-by-parts. It does not import or execute any first-cycle keeper leg.
The first cycle instead used exact dyadic block summation, a Chernoff
certificate, reverse parity-word lifting, and a sign-twin control.

Run from the repository root:

```sh
.fractal/main.collatz.verify_second_cycle/tmp/venv/bin/python \
  .fractal/main.collatz.verify_second_cycle/harness/lot1_l683/check.py \
  --max-start 6000 --steps 240 --sync-depth 19 --subset-width 16 \
  --synthetic-seed 68320260730
```

Each printed leg names a falsifying input. The four negative-control flags are
also printed by the program; each must make the runner exit nonzero.
