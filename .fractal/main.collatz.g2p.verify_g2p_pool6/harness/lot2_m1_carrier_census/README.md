# Lot 2: independent M1 carrier-census attack harness

This harness grades clause (M1) of `all_odd_archimedean_budget`, frozen at
`2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50`.  It imports and executes no
author module.

## Exact rerun

From the worktree root:

```sh
python3 -m venv .fractal/main.collatz.g2p.verify_g2p_pool6/tmp/venv
PYTHON=.fractal/main.collatz.g2p.verify_g2p_pool6/tmp/venv/bin/python \
  bash .fractal/main.collatz.g2p.verify_g2p_pool6/harness/lot2_m1_carrier_census/run_all.sh
```

The command line bounds the exhaustive forward search at depth-word length
10.  There are no third-party dependencies.  All load-bearing calculations use
Python arbitrary-precision integers; there are no floats.

## Structurally disjoint reproduction

The author's gate loops over the 32 abstract residue cells and evaluates the
closed one-hop quotient with a modular inverse.  The disjoint leg here instead
enumerates every filed depth word through length 10, advances the true
`(D,H,C)` integer recurrence, and obtains each canonical representative
`[C 2^-H] mod 3^D` by repeated modular halving.  It collects actual recurrence
states realizing all 64 odd source cells
`(d, D_next mod 4, b mod 16)`, steps both next-depth choices through the true
recurrence, and only then projects the observations to the claimed 32
`D_next mod 2` cells.

A second, non-load-bearing comparison leg enumerates the small correction
integer directly (no modular inverse) and checks that this algebraic projection
agrees with every true-state observation.

## Consequence non-entailment attack

The page goes beyond the finite census when it says the mean-one table is why
no bounded-horizon forcing lemma can exist, why survival is not sustainable,
and why the parity constraint cannot supply a deep-letter bias.  The harness
constructs two finite transition completions with **the identical 64
phase-resolved source cells (hence the identical 32 projected cells) and
identical allowed-letter sets**:

- in one, the two `both` cells `(2,0,9)` and `(2,2,9)` form a depth-2
  two-cycle, giving an infinite path of depth-2 density 1;
- in the other, every allowed edge enters a dead cell with the structurally
  required new depth and conductor phase modulo 4, so every path dies after at
  most one edge.

Destinations are precisely the information the parity carrier does not contain.
Thus the census proves its exact one-hop counts, but cannot entail either
dynamical consequence without a further state-occupation/transition theorem.

## Discriminating inputs

- `flip-cell` changes the claimed classification of the concrete cell
  `(d,D_next mod 2,b mod 16)=(1,0,1)` from `both` to `only-1`.
- `phase-dependent` flips only the `d_next=2` result at the concrete mod-4
  phase `(d,D_next mod 4,b mod 16)=(1,2,1)`, so the two representatives of
  even conductor parity cease to agree.

`run_all.sh` first requires the exact census and the non-entailment
countermodels to pass, then requires both census mutations to exit nonzero.
