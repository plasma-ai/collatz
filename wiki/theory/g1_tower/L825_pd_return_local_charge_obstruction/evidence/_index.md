---
name: theory/g1_tower/L825_pd_return_local_charge_obstruction/evidence
desc: |
  Exact carry-cycle, finite-dual, terminal-completion and keyhole controls
  for L825. The universal obstruction is proved in prose; these retained
  witnesses provide finite executable checks.
tags: []
sources: []
created: 2026-10-20T11:47:35Z
updated: 2026-10-20T11:47:35Z
---

# theory/g1_tower/L825_pd_return_local_charge_obstruction/evidence

[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_index|..]]

[[theory/g1_tower/L825_pd_return_local_charge_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L825_pd_return_local_charge_obstruction/evidence/main.py
```

Default and `--quick` run the same small checks, expected to take a few
seconds. The dependencies are Python's standard library and the shared
`tools.Checker`/`evidence_parser`. All arithmetic is exact; no solver,
network, private input, or saved success output is used. A failed check
returns nonzero, including under `python -O`.

`assets/witnesses.json` retains the four explicit transducer cycles,
their fixed boundary contributions, the four-row finite dual, and
the compact terminal-seed parameters. The cycle and dual witnesses
were obtained by finite author exploration; the general terminal
family was obtained algebraically. The checker re-derives their
claimed properties from the inputs rather than replaying a search.

The checked scope is:

- Four exact carry cycles, their reachable prefixes and full-word
  feature differences at repetition counts `1,2,5,31`.
- Four selected pd returns, with pd established using the infinite-score
  upper bound, and the exact positive weighted sum `(33,0,0,0)`.
  This finite dual alone excludes nonnegative weights only at thresholds
  `D<=2`.
- Every binary parity prefix of lengths `0` through `8`, checking the
  canonical seed's branch guards, affine carry and its unit property
  modulo three when the prefix has a one.
- Every admissible rung at heights `2` through `10`, every seed residue
  at each such rung, both signs of `2^A-3^K`, and the zero-reading
  criterion with the permanent `{0,1}` collision.
- The depth-4 terminal witness, reconstructed as
  `(2^5115-208043)/177147`, through its full terminating parity word
  and two periods of the trivial tail. Beyond that tail each two-step
  shift lowers the score by four, so this establishes its infinite
  pd inequalities and exact selected return.
- Two further terminal-exponent shifts at that fixed depth, checking
  the same prefix, terminal power and increasing binary lengths.
- Modular exponent lifting and exact peak inequalities for depths
  `4` through `24`. Only the modular powers are computed at these
  larger depths; the very large ordinary seeds are not constructed.

The positive carry is checked against its recurrence and closed form;
deleting or reversing it fails the retained terminal congruence.
These controls distinguish the actual affine construction from a
homogeneous one.

No finite test asserts H1 or excludes every coefficient, repetition
count or threshold. Those quantifiers are supported by
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|the pumping and terminal-completion proof]].
The evidence is author-recorded and confers no independent tier.
