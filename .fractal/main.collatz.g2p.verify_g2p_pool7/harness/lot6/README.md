# Lot 6 forward-first wall-chain audit

The committed L643--L646 programs enumerate heads and run the steered
backward itineraries. This independent leg reverses the search primitive:
it enumerates exact event states (3\cdot2^t+m), advances the forward odd
Syracuse map, and keeps a candidate head only when every reverse mod-9
steering condition is legal. On genuine first events it checks the drift,
carry-defect, P1/C1, governance, gate, boundary-layer, and window identities
with exact `Fraction`/integer arithmetic. It separately constructs the
(m=-1) family forward from its event state and computes its valuations
directly, without LTE.

The same leg exhibits the decisive counterexample: L645(T1) is stated for all
epochs, but its proof and author harness silently stop at the first margin
event. Immediately after the event for head 137 at level 2, the asserted
recurrence predicts `6535/6144` while the definition gives
`-30655/2048`.

From the worktree root (the search bounds are explicit on the command line):

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool7
/usr/bin/python3 "$NODE/harness/lot6/independent_wall_chain.py" \
  --t-max 14 --family-t-max 48 \
  > "$NODE/harness/lot6/independent_run.log"
cat "$NODE/harness/lot6/independent_run.log"
```

Mutation tooth (changes the concrete event epoch and must exit 1):

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool7
/bin/sh -c '/usr/bin/python3 "$0/harness/lot6/independent_wall_chain.py" --t-max 4 --family-t-max 4 --mutate-event-epoch > "$0/harness/lot6/mutation_event_epoch.log" 2>&1; test "$?" -eq 1' "$NODE"
cat "$NODE/harness/lot6/mutation_event_epoch.log"
```

No floating-point value enters a verdict comparison; the harness uses only
the Python standard library.

The pinned target outputs are preserved as `author_L643_main.log`,
`author_L644_main.log`, `author_L645_main.log`, and
`author_L646_main.log`; `json_regeneration_compare.log` records byte-for-byte
agreement of every regenerated committed JSON. A fresh target rerun is:

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool7
RERUN=$(mktemp -d "$NODE/tmp/lot6_target.XXXXXX")
git archive 9b36b5b9bea603d9a4b19902368e6f029dd66905 | tar -xf - -C "$RERUN"
for ID in L645_drift_threshold L646_spine_window_family \
          L644_drift_carry_identity_and_p1 L643_margin_gate_theorem; do
  (cd "$RERUN/math/wall/wallb/d2_d3/$ID/evidence" && /usr/bin/python3 main.py)
done
```
