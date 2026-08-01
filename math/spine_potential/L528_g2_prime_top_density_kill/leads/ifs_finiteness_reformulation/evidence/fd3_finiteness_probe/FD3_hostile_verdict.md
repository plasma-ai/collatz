---
name: spine_potential/L528_g2_prime_top_density_kill/leads/ifs_finiteness_reformulation/evidence/fd3_finiteness_probe/FD3_hostile_verdict
title: FD3 hostile verdict
desc: |
  Refute-first verdict document for the finiteness-upgrade paragraph:
  all five pre-registered attacks held (membership transport,
  integrality/positivity, distinctness, twin control, citation
  fidelity); the sign is consumed at the strict plus increments,
  killed on the twin by the fixed point z=4; the compressed I.4
  citation expanded (tail membership from I.3 + orbit closure + I.1;
  I.4's seed is the odd x_J = z_J - 1). Tier-0 lead record.
tags: []
sources: []
created: 2026-08-01T07:38:16Z
updated: 2026-08-01T07:38:16Z
---

# FD3 hostile verdict

Scope: tier-0 hostile verification of only the finiteness-upgrade paragraph in
`ifs_finiteness_reformulation`.  This is a lead record, not a tier promotion.

## Statement tested

Let `V` be the coding image in `Z_2` of the two inverse block branches

```text
Phi_0(z) = (8z - 4)/9,       Phi_1(z) = (16z - 8)/27.
```

The paragraph claims

```text
V intersect Z_{>=1} is empty  iff  V intersect Z_{>=1} is finite.
```

Its nontrivial implication is that one positive integral point of `V` produces
infinitely many distinct positive integral tail points of `V`.

## Verdict table

| item | verdict | hostile conclusion |
|---|---|---|
| (A) membership transport | HELD | The coding shift identity sends the `J`-th block anchor exactly to the coding point of the tail.  Cylinder uniqueness gives the same conclusion in seed coordinates. |
| (B) integrality and positivity | HELD | Branch separation forces `v_2(z_J)=d_J in {2,3}`; the inverse block formula is therefore an ordinary integer, and both plus-sign formulas increase every positive input. |
| (C) distinctness | HELD | Each of the two possible plus-sign block maps has a strictly positive increment on `z>=1`; arbitrary mixing cannot create equality or a descent. |
| (D) twin control | HELD | On the twin, `z=4` is fixed by the depth-2 block map.  Thus the transported distinct-anchor step is false, and strictness is exactly where the plus sign is consumed. |
| (E) citation fidelity | HELD, with attribution and coordinates clarified | I.4 alone does not assert tail membership, and its positive odd seed is `x_J=z_J-1`, not the even `z`-anchor itself.  The sentence is valid after expanding the cylinder/actual-orbit step from I.3 and the block identity from I.1.  Those ingredients are present on the cited ledger page; no additional theorem is needed. |

## Refute-first derivation

Write `d_j=2+epsilon_j`, and let `z(epsilon)` denote the coding limit.  With
the standard outermost-first coding convention used in the entry,

```text
z(epsilon) = Phi_{epsilon_0}(z(sigma epsilon)).
```

Consequently the first tail point is obtained by the inverse branch

```text
F_0(z) = (9z+4)/8,          F_1(z) = (27z+8)/16.              (1)
```

This already settles the potentially dangerous part of (A): iterating (1)
gives

```text
z_J = z(sigma^J epsilon) in V                                      (2)
```

as an equality in `Z_2`, not merely an approximation by finite cylinders.

Now suppose `z=z(epsilon)` is an ordinary positive integer.  The exact branch
separation recorded on the entry says that a point in the image of `Phi_0`
has valuation 2 and a point in the image of `Phi_1` has valuation 3.  Thus, if
the first digit selects depth `d`, write `z=2^d a` with `a` odd.  Formula (1)
becomes

```text
d=2: F_0(z) = (9a+1)/2,
d=3: F_1(z) = (27a+1)/2,
```

so the tail point in (2) is an ordinary integer.  Induction applies the same
argument at every tail.  Positivity and strictness follow from the exact
increments

```text
F_0(z)-z = (z+4)/8 > 0,
F_1(z)-z = (11z+8)/16 > 0                                  (z>=1). (3)
```

Therefore `z_0<z_1<z_2<...`, and (2) places every one of these distinct
positive integers back in `V`.  Hence a nonempty `V intersect Z_{>=1}` is
infinite.  The reverse implication needed for the displayed iff is the
tautology that the empty set is finite.

### Independent cylinder reading of (A), (B), and (E)

Set `x=z-1`.  Because every grammar word begins with an odd step, equality
`x=nu(W_epsilon)` in `Z_2` puts the ordinary integer `x` in the unique residue
class for every finite prefix; hence the actual positive shortcut orbit of
`x` realizes the whole word.  At block boundary `N_J`, let
`x_J=T^{N_J}(x)` and `z_J=x_J+1`.  The orbit remains integral and positive,
and its suffix realizes `W_{sigma^J epsilon}`.  Applying cylinder uniqueness
to every finite suffix prefix gives

```text
x_J = nu(W_{sigma^J epsilon}) in Z_2,
```

which is (2).  Here the positive odd tail seed to which I.4 applies is `x_J`;
`z_J=x_J+1` is the corresponding even block anchor in the shifted coordinate.
I.4 correctly says that the next depth is determined by `x_J`.  It is not, by
itself, the source of tail membership or integrality.  Thus the paragraph's
phrase "by I.4" is compressed attribution (and its word "seed" is being used
in the shifted `z` coordinate), but the asserted step follows from I.3 plus
actual-orbit closure and I.1's block formula.  The hostile pass found no
circular appeal to the finiteness claim.

## Twin sign-site

After the sign flip the forward block maps are

```text
F^-_0(z)=(9z-4)/8,           F^-_1(z)=(27z-8)/16.
```

For the all-zero code,

```text
F^-_0(4)=4,                  Phi^-_0(4)=(8*4+4)/9=4.
```

Thus `4` is an integral twin-attractor point whose entire anchor sequence is
constant.  This directly refutes the sign-blind transport of the paragraph's
claim that every integral attractor point yields infinitely many *distinct*
anchors.  The plus proof consumes its sign precisely in (3): on the twin the
first increment is `(z-4)/8`, which vanishes at `z=4`.

This control does **not** establish that the twin's entire positive integral
intersection is finite; that global cardinality question is unnecessary here
and is not claimed.  What is falsified is the transported proof schema, with an
explicit integral witness.

## Executed exact probe

Command (the search ranges are part of the command line):

```sh
python3 .fractal/main.collatz.scout/tmp/experiment/129_6/fd3_exact_probe.py \
  --max-z 1000000 --blocks 64 --code-depth 12
```

Artifacts:

- `fd3_exact_probe.py` — integer/Fraction-only checker;
- `fd3_exact_probe.out.json` — complete output from the bounded run;
- `SHA256SUMS` — hashes of the checker and output.

The run checked 4,096 depth-12 block codes, 49,152 exact block hops, and
45,056 tail-cylinder cuts.  Every finite tail anchor matched the independently
recomputed suffix residue, and every plus block hop was integral and strictly
increasing.  The explicitly bounded integer search found no plus survivor of
64 blocks for `1 <= z <= 1,000,000` (the longest prefix was 7 blocks) and found
exactly the twin survivor `z=4` in that same range.  These search outcomes are
finite evidence only; the derivation above, not exhaustion, carries the
paragraph.

## Overall verdict

**SURVIVES.** All five registered attacks held after expanding the one
compressed citation.  The exact sign-consumption site is the strict positivity
of the increments in (3); its twin transport is killed by the fixed point
`z=4`.
