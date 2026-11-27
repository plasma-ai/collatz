---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/alternative_tests
desc: Exact finite domains for the preserved Hankel, periodic, many-run and finite-realizer experiments, with their limited mathematical conclusions.
tags: []
sources: []
created: 2026-10-27T09:48:00Z
updated: 2026-10-27T09:48:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/alternative_tests

***

The optional exploration entry point, run from the repository root, is:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/evidence/produce.py --mode all
```

It reconstructs all inputs deterministically and writes only ignored output.
The checks use exact integers, rational numbers and python-flint; floating
logarithms are diagnostic displays. The full mode can take several minutes.
Each narrower mode below explicitly names the domain it inspects. This is
author evidence, not independent review, a census of all seeds below a bound,
or an asymptotic supplier.

## Finite realizers and root guards

The `prefix` mode constructs one positive integer from the first 1,200 parity
bits of the Thue–Morse depth word. Its actual coefficients agree with that
formal word at cuts $N=100,200,400$. The same integer is used at all three
cuts. The construction is still a finite realizer, with no infinite H1
claim. It also reconstructs the changed-root example at $M=63728127$,
$N=152$, $H=232$: adding $2^{232}$ preserves the prefix but changes the
root-excluded minimum.

The mode also tests complete trajectories for 12,306 specified seeds:
positive odd seeds below 16,384, specified long-orbit and Mersenne seeds, and
4,096 deterministic draws below $2^{32}$, with duplicates removed. All these
particular trajectories reach the $1,2$ cycle; their pd decisions use the
entire future. The longest inspected contiguous anchor stretches with all
intervening pd depths at least $D$ have lengths $7,5,3,2,1$ for
$D=2,3,4,6,8$. These finite observations are not a uniform depth bound.
The quadratic shell model in the failure analysis is checked at
$k=0,4,12$ and $K=4,8,12,16$, without asserting an affine bank recursion.

## Full-image Hankel nullspaces

The `hankel` mode uses anchors $4,8,12,20,40$, window widths
$\lfloor d/2\rfloor,d,2d$, and the two specified centers on both the
Thue–Morse ramp and the shallow-burst word. It also checks 60 deterministic
random comparison windows. Of the 30 windows on each structured word,
21 and 20 determinants are nonzero respectively. In each word ten triangular
identities are checked directly. Among zero determinants, a support matching
and an explicit replacement of the nonzero entries distinguish forced
support deficiency from coefficient-dependent cancellation.

For every retained coefficient-dependent nullspace, its entire basis is
pulled back to the original integer image with full numeric gcd and exact
valuation. When the image has rank one, the full affine fibre cost is
certified by a common-sign dual functional or, in dimension two, an exact
weighted median. These are optima on the stated local subspaces, not on
the complete growing kernel. The late Thue–Morse and burst instances have
negative gain even after this optimization; earlier burst instances have
positive gain. Neither observation is a universal upper or lower bound.

## Nonstationary periods

The `periods` mode tests 24 products of stationary period factors at plateau
indices $k=3,4,5,6,7$, with $r=1,2,4,8,16$ actual future gaps where
$r\le2^k$. It retains the complete original image, polynomial cost, full
gcd and exact valuation. The direct coefficient $-4$ proves that a product
of the two stationary factors does not annihilate the varying-gap sequence.

The automatic repair uses the exact binary generating identity in the
failure analysis and cancels the complete polynomial gcd before numeric
primitive reduction. The retained exact sizes are:

| $k$ | Cancelled degree | Remaining denominator degree | Full degree cap | Exact valuation |
|---:|---:|---:|---:|---:|
| 3 | 14 | 42 | 87 | 124 |
| 4 | 48 | 80 | 182 | 276 |
| 5 | 126 | 162 | 393 | 614 |
| 6 | 300 | 340 | 860 | 1350 |
| 7 | 682 | 726 | 1887 | 2952 |

All five numeric image gcds are one, their roots are negative, and their
fully paid gains are below one. The automatic identity repairs the false
stationary identity, but these particular continuations still fail by height.
The mode also checks the modular exponent witnesses for the unpenalized
many-run counterfamily without following their enormous integer trajectories.

## Height-penalized many-run loss

The `loss` mode inspects all consecutive subchains of pd anchors in the
specified 12,306 convergent trajectories: 3,493,895 chains, with lengths from
one to 123. The raw diagnostic $E$ is ranked by exact rational comparison;
the inspected chains satisfy $E\le6k$. The actual unbounded counterfamily
in the failure analysis shows why this finite fit cannot be universal.

For the full eliminated-bank quantity at $\varepsilon=1/100$, retain
every complete-gap toll $C_i$ and put $P=m_0\prod C_i$. Then

$$100\Sigma_{1/100}=99N-100\log_2P-\log_2m_k
\le99N-100\lfloor\log_2P\rfloor-\lfloor\log_2m_k\rfloor.$$

The exact integer upper bound certifies $\Sigma_{1/100}\le9k$ on this
finite domain. Displayed floating maximizers are not claimed to be exact
maximizers. Overlapping subchains and merged trajectories are not independent
samples. This supplies no uniform bound over arbitrary actual H1 chains.

## Longer blocks

The `blocks` mode constructs the full normal-cut schedule through order 800
for the Thue–Morse ramp and both logarithmic-depth words. It reconstructs
the selected source matrices, exact polygon costs, full primitive lifts and
Gram certificates. The logarithmic words have an independent whole-word
exclusion in L3205. These finite norm comparisons do not supply a cofinal
block theorem for the automatic ramp or for arbitrary H1.
