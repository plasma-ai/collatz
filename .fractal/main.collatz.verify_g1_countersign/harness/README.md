# Countersign reproduction harness

All legs use only the Python standard library and exact integers.  Each search
bound is explicit on the command line.  From the repository root:

The booking-fidelity surface itself is reproduced, path-scoped and directly
from both pins via `git archive`, by:

```sh
python3 .fractal/main.collatz.verify_g1_countersign/harness/booking_fidelity.py \
  --output .fractal/main.collatz.verify_g1_countersign/harness/runs/booking_fidelity_results.json \
  > .fractal/main.collatz.verify_g1_countersign/harness/runs/booking_fidelity_stdout.txt
test "$?" -eq 2
```

Exit `2` means that at least one countersign defect was reproduced.  On the
booked bytes the failing-input control is a consistently booked card: if each
independent-verification box were checked, each stale re-verification Next item
were removed, and L580's source-carriage words agreed, the program would return
`0` and the final `test` above would fail.

The three mathematical reproduction legs are:

```sh
python3 .fractal/main.collatz.verify_g1_countersign/harness/disjoint_reproduction.py \
  --lot L578 --seed-limit 512 --step-cap 10000 \
  --output .fractal/main.collatz.verify_g1_countersign/harness/runs/L578_disjoint_results.json

python3 .fractal/main.collatz.verify_g1_countersign/harness/disjoint_reproduction.py \
  --lot L579 --exp-max 32 --type-max 15 --threshold-cap 1000 \
  --output .fractal/main.collatz.verify_g1_countersign/harness/runs/L579_disjoint_results.json

python3 .fractal/main.collatz.verify_g1_countersign/harness/disjoint_reproduction.py \
  --lot L580 --word-bound 3 --width-max 3 --source-m-max 255 \
  --endpoint-m-max 63 \
  --card .fractal/main.collatz.verify_g1_countersign/tmp/pin_docket/math/g1_tower/L580_bounded_bank_sunit_exclusion/_index.md \
  --output .fractal/main.collatz.verify_g1_countersign/harness/runs/L580_disjoint_results.json
```

Each run prints and serializes the concrete inputs that falsify the named
mutations.  Absence of any required witness is itself a nonzero failure, so
the legs do not pass independently of their subject.

- **L578:** raw shortcut trajectories through their exact `1 <-> 2` cycle,
  backward Bellman suffix maxima, and parity-discovered anchors.  A wrong
  closed anchor-batch map or reconstructed odd-window formula in the keeper
  cannot be shared.
- **L579:** fixed hop types followed by a right-exponent scan and exact
  quotient factorization; threshold inequalities are checked after clearing
  denominators.  The keeper instead generates carries from an `(a,b)`
  Cartesian grid and uses `Fraction` products.
- **L580:** forward exponent-word/source-mantissa enumeration, direct exact
  division in THEOREM U, exhaustive proper-subset sums, and recovery from
  integer valuation differences.  The keeper generates backward from the
  endpoint and recovers through `Fraction` prime-power ratios.

The L580 leg also runs the pre-registered card-internal consistency attack.
Its failing input is a repaired card on which “source-carried” and “no frozen
copy carried” no longer conflict.

## Keeper re-runs

The original keeper legs can be rerun fresh, directly from path-scoped pinned
archives, with:

```sh
bash .fractal/main.collatz.verify_g1_countersign/harness/keeper_rerun.sh L578
bash .fractal/main.collatz.verify_g1_countersign/harness/keeper_rerun.sh L579
bash .fractal/main.collatz.verify_g1_countersign/harness/keeper_rerun.sh L580
```

Each command prints the complete keeper stdout and then refuses success unless
the newly generated JSON is byte-identical to the committed `results.json`.
The L580 setup deliberately narrows the keeper README's old whole-tree archive
to the named L580 path; this is the search-hygiene-preserving form and produced
the same recorded JSON.
