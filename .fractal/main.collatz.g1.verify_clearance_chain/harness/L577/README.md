# L577 independent attack harness

Exact rerun from the worktree root:

```sh
python3 .fractal/main.collatz.g1.verify_clearance_chain/harness/L577/main.py \
  --seed-limit 1500 \
  --hop-cap 20000 \
  --max-threshold 64 \
  --output .fractal/main.collatz.g1.verify_clearance_chain/harness/L577/results.json
```

The bounds are explicit on the command line. The program uses only Python
integers and the standard library; no floating-point value enters a
claim-bearing check.

## Structural disjointness

The author advances every orbit one shortcut-`T` step at a time, stops at the
first `1`, and obtains every future maximum by one backwards suffix recurrence.
This harness instead jumps anchor-to-anchor with the closed batch map, rebuilds
only the depth skeleton of each odd run/even gap, computes each future maximum
by independent direct all-pairs comparison, and models the infinite `1 ↔ 2`
tail explicitly. Thus an odd-step transition error, first-`1` truncation error,
or reverse-recurrence error in the author's route is not shared here.

The one consolidated leg checks (A)–(E), the positional criterion, ownership of
every late pd time by a pd-anchor block, and the fixed-threshold
eventually-always equivalence. It includes all twelve mandatory saturation
skeletons `2^N−1`, `2^N−3`, `2^N−5` for
`N ∈ {32,64,128,256}`.

## Failing inputs

The claim-bearing leg exits nonzero and prints the exact seed/time/anchor as
soon as any asserted identity disagrees with the definition-direct
calculation. Its mutation control has the concrete saturation-family failing
input `seed = 2^32−1`: replacing the Mersenne carry `2^g−1` by `2^g+1` must
disagree with the independently computed left side. Separate mutation controls
for (A), (B), (C), carry rate, and (E) print their first concrete failing
inputs. The quantifier control uses the explicit infinite sequence
`1,2,1,3,1,4,…`: it is unbounded but fails the eventually-always tending
predicate at bound `1`.
