---
name: mint_stage/MARGIN_EVENT_SEARCH
desc: |
  ATTACK 21.1: the margin-event search record — exhaustive sweeps and the two raw-unit exhibits (heads 137 and 11072). Body verbatim from tmp/attack/; frontmatter added at staging.
created: 2026-07-29T23:51:10Z
updated: 2026-07-29T23:51:10Z
---

# mint_stage/MARGIN_EVENT_SEARCH

Outcome rung: **Computational evidence.**

The exact driver `margin_event_search.py` continues the base itinerary past an
earlier landing whenever a bump needs more symbols. It compares the base with
`l=1,2`, and whenever branches differ it checks that the B2 scaled slack is
nonpositive. It is a finite search, not a z-ladder termination argument.

## Results

1. Exhaustive over every 2-mod-4 unit head of each bit length 5 through 22:
   no bumped-itinerary divergence for `l=1` or `l=2`. These are raw stage
   heads; the result does not extrapolate past 22 bits.
2. Exhaustive over all unit heads of bit lengths 5 through 18: raw margin
   events do exist.
   - At bit length 8, head `137`, `l=2`, epoch 6, the base state is `47`
     (deep) and the companion state is `24625` (shallow). Their dynamic scale
     is `2^9`, drift is `561`, base margin is `1`, and scaled slack is `-49`.
   - At bit length 14, head `11072`, `l=2`, epoch 10, the recorded scaled
     slack is `-305`, again deep-to-shallow.
   Neither search found an `l=1` event or one head on which both `l=1` and
   `l=2` diverged.
3. At the constructor floor, among the 66,666 unit, 2-mod-4, 61-bit heads
   within offset `[-200000,200000]` of
   `3*2^59`, no event occurred.

The first item rules out a tempting but false explanation (“the search simply
never reaches the boundary at small scales”) only on its fenced domain. The
second item is the important obstruction: a proof that **all** legal unit
states are margin-free is false. Any closing proof must use the actual
z-ladder/rung inventory, the `2 mod 4` endpoint constraint, the high floor, or
another invariant absent from the raw unit state space. The exhibits are not
blocking z-ladders and therefore do not close the door's counterexample arm.

## Reruns

Single high-floor window:

```sh
attack=.fractal/main.collatz.g2p.wall_estate/tmp/attack
venv=.fractal/main.collatz.g2p.wall_estate/tmp/attack_venv
PYTHONPATH="$attack" gtimeout 180s "$venv/bin/python" \
  "$attack/margin_event_search.py" --bitlen 61 --min-head "$((1<<60))" \
  --radius 200000 --output /tmp/margin_event_search.json
```

The per-bit exhaustive JSON artifacts are
`margin_event_search_b5.json` through `margin_event_search_b22.json` and
`margin_event_all_units_b5.json` through
`margin_event_all_units_b18.json`; the compact run logs are
`logs/margin_event_small_sweep.txt` and
`logs/margin_event_all_units_sweep.txt`.

They are reproduced by:

```sh
for b in $(seq 5 22); do
  radius=$((1 << (b-1)))
  PYTHONPATH="$attack" "$venv/bin/python" "$attack/margin_event_search.py" \
    --bitlen "$b" --min-head 1 --radius "$radius" \
    --output "/tmp/margin_event_2mod4_b${b}.json"
done
for b in $(seq 5 18); do
  radius=$((1 << (b-1)))
  PYTHONPATH="$attack" "$venv/bin/python" "$attack/margin_event_search.py" \
    --bitlen "$b" --min-head 1 --radius "$radius" --all-units \
    --output "/tmp/margin_event_all_units_b${b}.json"
done
```

## Reopening condition

To promote this finite obstruction toward the door, either:

- construct a margin event at the `2^60` floor on an actual z-ladder rung and
  then show it blocks all three landing levels; or
- prove a rung-specific exclusion/certificate for every rung, using the exact
  recurrence and mod-9 steering table in `MARGIN_LEMMAS.md`.
