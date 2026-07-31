# Lot 1: independent parity-transfer attack harness

This harness grades the `parity_transfer_law` page frozen at
`2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50`. It imports no author module and
does not execute author code.

## Exact rerun

From the worktree root:

```sh
python3 -m venv .fractal/main.collatz.g2p.verify_g2p_pool6/tmp/venv
PYTHON=.fractal/main.collatz.g2p.verify_g2p_pool6/tmp/venv/bin/python \
  bash .fractal/main.collatz.g2p.verify_g2p_pool6/harness/lot1_parity_transfer/run_all.sh
```

There are no third-party dependencies. The run is bounded on its command line:
all depth words through length 10, 4,096 fixed-seed pseudorandom
representatives of at most 256 bits (plus deterministic boundary families), and
the finite 160-row carrier. Python arbitrary-precision integers are used
throughout. There are no floating-point operations or logarithmic
approximations on the claim surface.

## Why this is structurally disjoint

The author's primary route generates five long `P/Q` macro words and uses
modular inverses to obtain both canonical representatives and correction
residues. Its second route rebuilds those same five words and finds a correction
by scanning every candidate.

This harness instead:

1. enumerates **every** binary depth word through length 10;
2. computes `[C 2^{-H}] mod 3^D` by repeated modular halving, without a modular
   inverse;
3. obtains the correction one bit at a time from the divisibility of
   `A+jP`, without scanning candidates;
4. independently proves realizability of all 160 compressed carrier keys
   (and all 256 fixed mod-16/mod-4 keys) from the exhaustive depth prefixes;
5. re-derives the twin formula at every exhaustive transition and the complete
   four-cell dead-cylinder table from the independent bitwise carrier; and
6. attacks thousands of additional odd canonical representatives from tiny,
   near-power-of-two, near-`2^k-1`, and fixed-seed wide families.

Thus the reproduction leg differs in word generation and both central
algorithmic primitives. The small exhaustive uniqueness subcheck intentionally
does scan candidates, but it is not the disjoint reproduction leg.

The independently generated carrier is serialized as
`d,d_next,b_class,D_class,modulus,eta` and compared to SHA-256
`b62e948f4d7d416981cc49fb936732117c28fc88de409cbce1918aefcee6989f`,
computed from the cited frozen JSON's 160-row set. The digest is only the
author-route comparison target; all rows and all realizability checks are
generated independently.

## Discriminating inputs

- `flip-first-parity` changes the predicted bit on depth word `(1,1,1)`.
  `verify.py` must exit nonzero at that concrete transition.
- `drop-carrier-row` removes the concrete final sorted row
  `(d,d_next,b,D,modulus,eta)=(2,2,15,3,16,1)`. The 160-row census must exit
  nonzero.
- The nonclosure leg contains two exact pairs. Words `(2,1,2,1,1)` and
  `(1,1,2,1,1,1)` have the same fixed carrier key and the same higher
  conductor phase, but different extra representative bits produce next
  residues `10` and `14` modulo 16. Words `(1,1,2)` and
  `(1,1,1,1,1,1,2)` have the same fixed key and the same representative
  modulo 128, but different higher conductor phases produce next residues `5`
  and `13` modulo 16. Altering any recorded state or residue makes this leg
  fail.

`run_all.sh` first requires the unmutated harness to pass, then runs both
mutations as separate processes and requires each to go red (nonzero).
