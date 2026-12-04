---
name: theory/models_computation/tao_power_rate/L13521_low_depth_stretch_defect_bound
desc: |
  A stretch of a shortcut orbit that parses into the blocks 110, 10 and
  0, with at most k blocks other than 110, has at most
  (1 + eta) log2(x_0 + 5) + C(k, eta) steps. It follows from clause (a)
  of L13511 by one change of variable. The constant is not effective
  and nothing is said on its growth with k.
tags: []
sources: []
id: L13521
statement: |
  T is the shortcut map on the positive integers: T(x) = x/2 for even x
  and T(x) = (3x + 1)/2 for odd x. From a positive integer x, a block is
  the next three steps when x = 3 mod 8, which are odd, odd, even; the
  next two steps when x = 1 mod 4, which are odd, even; and the next
  step when x is even. No block starts at x = 7 mod 8. A stretch from
  x_0 is a finite sequence of consecutive blocks along the orbit of
  x_0, each starting where the one before it ends; its defects are its
  blocks of two steps and of one step. For every integer k >= 0 and
  every real eta > 0 there is a constant C(k, eta) such that every
  stretch with at most k defects has at most
  (1 + eta) log_2(x_0 + 5) + C(k, eta) steps. The same bound, with
  C(k, eta) + 2, holds when the stretch is followed by one or two more
  steps of the orbit. The constant is not effective. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13511]
created: 2026-12-01T02:35:58Z
updated: 2026-12-04T02:20:16Z
---

# theory/models_computation/tao_power_rate/L13521_low_depth_stretch_defect_bound

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13521_low_depth_stretch_defect_bound/evidence/_index|evidence/]]: Exact checks of the reduction to L13511: the table of the three
blocks, the change of variable and the chain it gives on 23,999
stretches of orbits, and the runs of blocks without defects. The
bound itself cannot be tested.

***

## Statement

`T(x) = x/2` for even x and `T(x) = (3x + 1)/2` for odd x, on the
positive integers. Put `u = x + 5`. A **block** from x is

| Steps | Condition on x | Condition on u | Value of u after the block |
|---|---|---|---|
| odd, odd, even (`110`) | `x = 3 mod 8` | `u = 0 mod 8` | `9u/8` |
| odd, even (`10`) | `x = 1 mod 4` | `u = 2 mod 4` | `(3u + 6)/4` |
| even (`0`) | x even | u odd | `(u + 5)/2` |

No block starts at `x = 7 mod 8`. These are the x with
`v_2(x + 1) <= 2`. A **stretch** from `x_0` is a finite sequence of
consecutive blocks along the orbit of `x_0`. Its **defects** are its
blocks `10` and `0`.

**Claim.** For every integer `k >= 0` and every real `eta > 0` there is
`C(k, eta)` such that every stretch with at most k defects and V steps
has

    V <= (1 + eta) log_2(x_0 + 5) + C(k, eta).

The bound holds with `C(k, eta) + 2` when one or two more steps of the
orbit are counted after the last block. The constant is not effective.

## Proof

**The blocks.** For odd x, `T(x) + 5 = (3u - 4)/2`, and for even x,
`T(x) + 5 = (u + 5)/2`. Composing gives the last column of the table:
`(3 (3u - 4)/2 - 4)/2 = (9u - 20)/4` and then `(9u - 20)/8 + 5/2 =
9u/8`; and `(3u - 4)/4 + 5/2 = (3u + 6)/4`.

**The change of variable.** Take a stretch with blocks `B_1, ..., B_N`,
let `u_i` be the value of u after `B_i`, with `u_0 = x_0 + 5`, and let
`k_1` and `k_0` be its numbers of blocks `10` and `0`, so
`k_1 + k_0 <= k`. Let `j_1(i)` and `j_0(i)` count the blocks `10` and
`0` among `B_1, ..., B_i`, and put

    Y_i = 3^(k_1 - j_1(i)) 4^(j_1(i)) 2^(j_0(i)) u_i.

These are positive integers, and by the table

- a block `110` gives `8 Y_i = 9 Y_(i-1)`;
- a block `10` gives `Y_i = Y_(i-1) + 6 * 3^(k_1 - j_1 - 1) 4^(j_1) 2^(j_0)`;
- a block `0` gives `Y_i = Y_(i-1) + 5 * 3^(k_1 - j_1) 4^(j_1) 2^(j_0)`,

with `j_1 = j_1(i - 1)` and `j_0 = j_0(i - 1)`. Each of the two added
integers is positive and at most `6 * 4^k`.

**The chain.** Let the blocks `110` be `B_(i_1), ..., B_(i_f)`, in
order. Put `z_0 = Y_0 = 3^(k_1) u_0` and `z_r = Y_(i_r)`. Between the
blocks `B_(i_(r-1))` and `B_(i_r)` there are only defects, which add an
integer `delta_r` with `0 <= delta_r <= 6k 4^k`, and then the block
`B_(i_r)` gives

    8 z_r = 9 (z_(r-1) + delta_r) = 9 z_(r-1) + 9 delta_r.

So `z_0, ..., z_f` is a chain in the sense of
[[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|L13511]]
with `q = 8`, `P = {9}` and `D = 54k 4^k + 1`, and at most k of its defects
`9 delta_r` are not zero, since each of these needs a block `10` or `0`
of the stretch. Clause (a) of L13511, with `R = k`, gives

    f <= (1 + eta) log_8(z_0 + 2) + C_1(k, eta).

**The count.** `V = 3f + 2k_1 + k_0 <= 3f + 2k`, and
`z_0 + 2 <= 3^(k+1) u_0`. So

    V <= (1 + eta) log_2(u_0) + C(k, eta),
    C(k, eta) = (1 + eta)(k + 1) log_2(3) + 3 C_1(k, eta) + 2k,

which is the claim. One or two further steps add at most 2. ∎

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and no
Lean declaration covers the claim.

- **It rests on L13511.** Clause (a) of
  [[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|L13511]]
  is author-recorded at tier 0 and uses a published finiteness theorem
  for sums of S-units. The constant here is the constant there, so it
  is not effective either.
- **The derivation above has no reading on record.** It is three lines,
  and the [evidence](evidence/_index.md) checks each identity on
  orbits.
- **On record for the statement:** one adversarial reading, made on
  2026-12-01, accepted the statement in the form given here, with the
  count taken at the end of a block and the two further steps treated
  apart, and proved it directly from the same finiteness theorem. That
  proof is not filed. The reading is not a filed review, so it gives no
  tier.

**What it says.** While an orbit stays at the residues `3 mod 8`, each
block multiplies `x + 5` by exactly `9/8`, and the starting value must
be divisible by 8 once for each block. So a run of blocks `110` with no
defect has at most `log_8(x_0 + 5)` blocks. The claim says that a
bounded number of defects does not change this by more than a constant
and a factor `1 + eta`: the orbit cannot use k defects to renew its
supply of factors of 2 many times over.

**Relation to the corpus.**

- [[theory/g2_divergence/L4864_fixed_expanding_phase_budget/_index|L4864 bounds a fixed list of expanding words with arbitrary repeat counts, separated by fixed words]].
  A stretch with at most k defects is such a pattern, with the one
  expanding word `110` and the fixed words `10` and `0`. L4864 is
  conditional on a published theorem on subspaces; this derivation
  uses the theorem on sums of S-units behind L13511.
- [[research/models_computation/guarded_mod8_termination/integer_subcase|The research page on the integer subcase]]
  has the recurrence between the starts of consecutive runs of blocks
  `110` that end in a block `10`.

**What must not be concluded.**

- **Nothing uniform in k.** The constant `C(k, eta)` is not effective,
  and the claim gives no bound for its growth with k. An orbit whose
  defects grow in number is not constrained.
- **Nothing outside these blocks.** A stretch ends where the orbit
  reaches `7 mod 8`.
- **No orbit is excluded.** The claim bounds the length of a stretch by
  the size of its start. It does not say that an orbit leaves the
  blocks.

**How to verify.** The proof is above; clause (a) of L13511 is its one
input. Rerun the evidence from the repository root:

    uv run --no-sync python \
      wiki/theory/models_computation/tao_power_rate/L13521_low_depth_stretch_defect_bound/evidence/main.py

## Roadmap

The proof is complete at tier 0. What the claim leaves is the growth
of its constant with k. Two reports, not derived here, bear on it.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pole_five_blocks/_index|The research page on blocks at the pole -5 reports that cutting a stretch after every q-th defect and applying this claim to each piece gives `V <= C_theta theta^k (1 + log2(x_0 + 5))` for every `theta > 1`, with a constant that is not effective]],
which is still exponential in k. And
[[research/models_computation/guarded_mod8_termination/integer_subcase|the research page on the integer subcase reports the growth statement `x_N + 5 <= C (x_0 + 5)^c` for every stretch, which no claim proves, and a start of 1139 bits at which its sharp form, with `c = log_8 9` and `C = 1`, fails by 0.156... bit]].
