---
name: mint_stage/MARGIN_CERTIFICATION
desc: |
  ATTACK 21.1: the finite margin certification table over the seven committed chains plus a fresh 2^80 ladder (104,094 epochs, all certified). Body verbatim from tmp/attack/; frontmatter added at staging.
created: 2026-07-29T23:51:10Z
updated: 2026-07-29T23:51:10Z
---

# mint_stage/MARGIN_CERTIFICATION

Outcome rung: **Computational evidence.** The driver
`margin_certify.py` rebuilt all seven committed chains, checked the committed
start-bit envelopes and the two committed SHA-256 digests, forward-verified
every hop, and ran the B1/B2 ledgers on each accepted stage against companions
`l=1,2`. For each bump it continued the base itinerary conceptually past its
own earlier landing through every odd epoch the bumped stage required; it did
not truncate the comparison at the base landing. It also ran a fresh ladder from
`z0 = 2^80 + 10`, outside the committed `2^60 + 6` ladder.

`margin_bits` is the bit length of the exact minimum integer margin \(M\).
`window_bits` gives numerator/denominator bit lengths of the exact maximum
\(W=|d|/2^e\). `slack_bits` gives numerator/denominator bit lengths of the
exact minimum scaled slack \(2^eM-|d|\). The full exact integers and fractions,
including each individual stage comparison, are in `margin_data.json`.

| run | r | compared epochs | margin bits | max-window bits (num,den) | min-slack bits (num,den) | differing steering gaps | itinerary mismatches |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| committed | 1 | 79 | 56 | (31,8) | (58,1) | 56 | 0 |
| committed | 2 | 187 | 56 | (49,1) | (58,1) | 133 | 0 |
| committed | 3 | 354 | 56 | (75,1) | (58,1) | 244 | 0 |
| committed | 5 | 1,007 | 56 | (157,30) | (58,1) | 727 | 0 |
| committed | 8 | 3,584 | 56 | (458,15) | (58,1) | 2,561 | 0 |
| committed | 12 | 16,875 | 56 | (1961,44) | (58,1) | 8,630 | 0 |
| committed | 16 | 77,982 | 56 | (9207,1) | (58,1) | 44,286 | 0 |
| fresh `z80` | 8 | 4,026 | 79 | (529,59) | (84,7) | 2,446 | 0 |

For the committed rows the exact minimum margin is
`72057594037927885`; the exact minimum scaled slack is
`288230376151711539`. For the fresh row they are respectively
`402975273204876391568699` and
`14752543335105269051007989/64`. Every minimum slack is strictly positive.
The exact maximum windows, some thousands of bits long, remain in the JSON
rather than being rounded.

The run executed 104,094 same-branch recurrence checks and observed 59,083
different steering-gap choices. This demonstrates why the B1 ledger must
handle `a_j != a_tilde_j`: equal steering is not a valid hidden hypothesis.
No itinerary mismatch occurred on the certified domain. The negative control
`(x,y)=(23,97)` had scaled slack `-1` and opposite branches, so the comparison
can fail outside the strict certificate.

Rerun from the worktree root:

```sh
attack=.fractal/main.collatz.g2p.wall_estate/tmp/attack
venv=.fractal/main.collatz.g2p.wall_estate/tmp/attack_venv
gtimeout 180s "$venv/bin/python" "$attack/margin_certify.py" \
  --output /tmp/wall_estate_margin_data.json
```

Finite fence: this table certifies only the seven committed chains and the one
fresh ladder run. It neither closes nor refutes the all-rung door.
