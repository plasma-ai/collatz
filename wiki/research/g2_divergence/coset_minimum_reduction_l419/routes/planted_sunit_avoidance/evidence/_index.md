---
name: research/g2_divergence/coset_minimum_reduction_l419/routes/planted_sunit_avoidance/evidence
desc: |
  Deterministic bounded D6 probe of the planted-S-unit-avoidance route:
  the nine-rung transport ladder and mediant identity rebuilt, both-sign
  sweeps run, Euclid remainders factored against the confinement boundary,
  A,K <= 12 exhausted. Disclosed A,K <= 8 terrain passes every gate; A,K
  <= 12 fails the coset-minimum gate with unconditional witnesses -- the
  route's declared kill condition. Route evidence only; exit 0 iff every
  gate passes and the obstruction reproduces exactly.
tags: []
sources: []
created: 2026-07-27T14:00:00Z
updated: 2026-12-04T02:12:50Z
---

# research/g2_divergence/coset_minimum_reduction_l419/routes/planted_sunit_avoidance/evidence

[[research/g2_divergence/coset_minimum_reduction_l419/routes/planted_sunit_avoidance/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l419/routes/planted_sunit_avoidance/evidence/main.py|main.py]]: ...

***

## Outcome

**Computational evidence with one reproducible obstruction.** Both modes run all
eleven checks and exit 0 with all 77 checker rows passing. The two
`A,K<=12` rows verify that the recorded obstruction reproduces exactly — counts,
conductor spread, and smallest witness — rather than gating on its absence: the
route page locates its kill clause "at larger conductors", beyond its disclosed
`A,K<=8` caps, so the unplanted minima found there are the probe's intended
obstruction search ("sharpen or kill"), not a data-integrity failure of the claimed
terrain. The obstruction, one fact at two thresholds:

- the `A,K<=8` terrain the route page discloses **passes every gate** — 89 of 89
  nonprincipal coset minima below `D/(8I)` are planted, 19 of 19 below `D/(32I)`,
  224 of 248 (90.3 pct; 216 of 248 = 87.1 pct in the nondegenerate `a,b>=1`
  subfamily) below `D/(2I)`;
- the expanded `A,K<=12` terrain **fails**: 317 of 1126 coset minima below
  `D/(8I)` are unplanted, at 27 of 113 testable conductors, and 168 of 684 below
  `D/(32I)` at 21 conductors.

That is the route page's own declared kill condition — "an unplanted coset
element below `D/(8I)` at larger conductors (the caps above are disclosed)". The
program writes the killing implication and changes nothing else: no tier, no
route status, no ranking.

## The complete witness, and why no cap can explain it away

`m = 35`, `D = |2^10 - 3^9| = 18659 = 47 * 397`, realizer `(A,K) = (10,9)`,
`phi = 18216`, `ord_D(2) = 1012`, `I = 18`, and `8 * m * I = 5040 < 18659`. The
coset of 35 has length 1012, does not contain 1 (nonprincipal), and its minimum
is 35 exactly. `free23(35) = 35`, so the witness is its own chain-dedup head and
survives the route's dedup fence. The `D/(32I)` witness is `m = 35` at
`D = |2^7 - 3^10| = 58921`, `I = 40`, `32 * m * I = 44800 < D`.

`m = 35` is unplanted **unconditionally**, not merely outside the disclosed
exponent box — an elementary theorem, so the obstruction carries no truncation
dependence:

- `3` does not divide 35, so `v = 0` and `35 = |2^a - 3^b|` is forced;
- `2^a - 3^b = 35` with `a >= 3` needs `3^b == -35 == 5 (mod 8)`, impossible
  since `3^b mod 8` is 1 or 3;
- `3^b - 2^a = 35` with `a >= 3, b >= 2`: mod 8 forces `b` odd; mod 9 forces
  `2^a == 1`, so `a == 0 (mod 6)`; then `2^a == 1 (mod 7)`, so
  `3^b == 36 == 1 (mod 7)`, forcing `b == 0 (mod 6)` — `b` even, contradiction;
- `a <= 2` or `b <= 1` is checked directly.

## Killing implication, written

The route reduces the windowed bound to (A) Poisson-bulk avoidance plus (B)
planted-value window avoidance, on the premise that the anomalous small-value
supply of the coset family is *exhaustively* the planted two-term S-unit orbit.
At `A,K<=12` that premise is false: the witnesses are unplanted, 2-3-free (so
not dedup shadows of planted values), and unplanted unconditionally. So bounding
the planted family bounds nothing about the windowed coset minimum, and the
unplanted supply falls entirely to leg (A), which the page itself rates
calibration grade.

This does not contradict the page's `A,K<=8` numbers, which the program
reproduces exactly. "89 of 89" is a small-sample fact: at `A,K<=8` the
conductors are below 6561 with small index, so few minima clear `D/(8I)` at all.

## Sign-sites

Every claim-bearing report section names both `+1` sites.

1. **S1 (realizer).** `D = |2^A - 3^K|` is the realizer conductor, the `+1`
   shadow: the membership modulus and the scale in every strict threshold.
2. **S2 (carry ledger).** The planted membership congruence
   `P * D' == sigma * 2^t (mod D)` is the digit recurrence's state equation at
   offset `t` — the carry ledger itself, with `D'` the previous rung's conductor.

Both are engaged only in the ladder membership leg and in each smooth Euclid
row's derived carry-state congruence. **The grid and residual statistics carry
no `D'`/offset anchor and are therefore labeled sign-blind finite calibration**
in the program's own output, not evidence about the carry ledger.

## Bands, made exact

At conductor `D` on rung `(A,K)`:

| band | condition | status |
|---|---|---|
| transport window | `2^t < D` | kill provably vacuous (carry floor) |
| anchored window | `t <= A` | — |
| **fireable band** | `2^t >= D` **and** `t <= A` | the only band a kill can fire |
| period bulk | `2^t >= D` and `t > A` | control data, never a kill |

The anchored carry floor `y_t D' >= D - 2^t` forces any planted `P` at a
transport-window offset to satisfy `P >= (D - 2^t)/D'` — conductor scale, never
small. So the declared kill cannot fire in the transport window at all, and an
empty transport-window sweep carries no information. Transport-window
occurrences are printed with their exact floor ratio as disclosure, never as
kills. The disclosed tight cell `P = 3^2|2^6-3^1| = 549` at `(19,12)`,
`sigma = -1`, `t = 4` sits exactly at the floor: `P * D' = 7137 = D - 2^4`,
floor ratio 1. The planted element `1` at `(19,12)` first meets the congruence
at `t = 370` (`2^370 == 13 == P * D' (mod 7153)`), which is period bulk
(`t > A = 19`), the page's own disclosed non-counterexample.

## Two elementary theorems the probe proves on the way

- **Smooth-remainder vacuity.** For every Euclid row `i >= 1` of a consecutive
  conductor pair, `r_i <= r_1 = D' < D` and `2^{v_2(r_i)} <= r_i`, so every
  smooth remainder's induced offset satisfies `2^t < D`: the transport window.
  Hence **no 2-3-smooth Euclid remainder can ever reach the fireable band**, at
  any rung or any scale. The route's posed finite certificate (no accidental
  early smooth remainder) therefore certifies nothing about the fireable band,
  and the finite equivalence with planted window avoidance holds with **both
  sides empty** — a consistency check, not a certificate. The program says so
  rather than banking it.
- **Coset-minimum parity.** Every minimum of a `<2>`-coset mod odd `D` is odd:
  if `m` is even then `m/2` lies in the same coset and is smaller. Checked on
  every coset of every conductor of both grids — 136 unique conductors, the
  expanded grid containing the old grid's 56.

## The trailing-unwind boundary, made exact

The route page's phrase "smooth remainders ONLY in the trailing ladder-unwind
segment ... never mid-chain" is a *confinement* claim (smooth implies trailing).
The gate implements it at the canonical Euclid midpoint: a positive remainder is
**early** iff `r_i^2 >= D` and **trailing-unwind** iff `r_i^2 < D`. Under that
boundary no accidental early smooth remainder exists at any of the eight
consecutive pairs. The strictly stronger *saturation* reading (smooth rows must
form a contiguous suffix — trailing implies smooth), which the page never
asserts, is computed and printed as a **disclosure**: it breaks at three pairs
on trailing nonsmooth noise (15, 7, 11) after the smooth rows `r[8]=16`,
`r[31]=12`, `r[42]=18`, while every smooth remainder stays deep-tail. The
complete census bounds every 2-3-smooth remainder in the eight chains by **18**,
against a `D` of 143 bits at the top pair.

## Exact caps, arithmetic model, enumeration order

- Planted family: `3^v |2^a - 3^b|` with the box `0 <= v <= 24`, `0 <= a <= 40`,
  `0 <= b <= 26` — the smallest conservative box containing every named
  `(46,29)`/`(65,41)` check. Completeness inside the grid is disclosed: no
  planted value below any grid conductor needs `a > 40`, since the minimum of
  `|2^a - 3^b|` over `41 <= a <= 399` is `342842572777`, far above the largest
  grid conductor `531439`.
- Ladder sweeps retain planted values with `8P < D` and offsets `0 <= t < 20000`
  in quick mode, `0 <= t < 200000` in full mode. Both modes run every check
  and the entire `A,K <= 12` grid; only the period-bulk control cap differs,
  and truncation is printed.
- Thresholds are decided only by integer cross multiplication `m * c * I < D`
  for `c` in `{2, 8, 32}`; no division, no float.
- Enumeration order is deterministic throughout: rungs in ladder order, planted
  values by increasing value, conductors by increasing `D`, cosets by increasing
  minimum, residues increasing. There is no randomness.
- Counts, for reproduction: 164,330 `(planted value, sign)` membership tests
  across the eight ladder pairs; `A,K<=12` accounts as 144 ordered pairs = 0
  with `D=0` + 3 with `D=1` + 136 unique `D>1` + 5 duplicate surplus, of which
  113 are testable (`I>1`) and 23 index-one; `A,K<=8` gives 42 testable
  conductors.

## The residual, and its null

Sample: all nonprincipal coset-minimum events with `2 m I < D`, deduped by
`free23(m)` with head `min(m,D)`. `A,K<=8` gives `N = 28` heads, lower-half 1,
exact one-sided tail `29/268435456`. `A,K<=12` gives `N = 202` heads, lower-half
24, tail
`2387072353154775949866381288791/1606938044258990275541962092341162602522202993782792835301376`.

The original null draws from all `D-1` residues and so admits even minima,
which the parity theorem forbids; it therefore overstates the small-value supply
by roughly a factor two. Recomputed against a parity-correct null — population
`(D-1)/2` odd residues, draws the coset's exact odd-element count — the same
statistic gives lower-half 8 of 28 (tail `4791323/268435456`) and 70 of 202
(display `7.67e-06`). The deficit does not vanish, but the headline
`1.49e-30` is a null artifact by ~24 orders of magnitude. Both nulls ignore the
dilation structure of a `<2>`-coset beyond parity, and the page's own
`p = 0.324` and `p ~ 0.04, N = 170` use unrecorded, different samples. Every
number in this section is finite calibration and sign-blind.

## What failure means

The program exits nonzero, printing a reproducible witness, on: a failed mediant
identity; an asserted planted membership without an exact exponent witness; an
accidental early smooth remainder; an unplanted nonprincipal coset minimum below
`D/(8I)` in the claimed `A,K<=8` terrain; any divergence of the `A,K<=12`
terrain from its recorded obstruction (counts, conductor spread, or smallest
witness); a planted value inside the fireable band `2^t >= D, t <= A`; a
direct/congruence/offset mismatch; a finite-equivalence mismatch; or incomplete
`A,K <= 12` enumeration. The mediant identity is checked in its signed form
`e(A_p+A_s, K_p+K_s) = 2^{A_s} e(A_p,K_p) + 3^{K_p} e(A_s,K_s)`, with the
absolute-value difference form `D_c = |2^{A_s} D_p - 3^{K_p} D_s|` asserted only
under the stated straddling hypothesis (opposite conductor signs); with equal
signs it is the sum form. All eight ladder pairs straddle.

## What this cannot establish

A passing grid proves no asymptotic two-log gap principle, no windowed minimum
lower bound, no L419 upgrade, and no Collatz statement; it settles
nothing about the route's status. The failing grid is a finite fact about `1 <= A,K <= 12`:
it fires the route page's declared kill condition and the implication is written
above, but filing a route dead is not this program's act. `A,K <= 12` cannot
establish any asymptotic statement in either direction, and the heuristic that
the pattern persists beyond these caps is labeled heuristic in the output, never
a verdict.

## Invocation

From the repository root:

```sh
uv run --no-sync python wiki/research/g2_divergence/coset_minimum_reduction_l419/routes/planted_sunit_avoidance/evidence/main.py --quick   # every check, period-control cap 20,000
uv run --no-sync python wiki/research/g2_divergence/coset_minimum_reduction_l419/routes/planted_sunit_avoidance/evidence/main.py --full    # period-control cap 200,000
```

Measured runtime on the repository host is about 3 s quick and 9 s full,
single-threaded, with every loop bounded by the caps above, by `A,K <= 12`, by
`D`, by subgroup order, or by Euclid termination. Exit nonzero on any
claimed-terrain failure event or on non-reproduction of the recorded
`A,K<=12` obstruction; the expected exit is 0.
