---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/prefix_tests
desc: "Complete-prefix expansion witnesses, paid regrouping and one composable finite chain, with no cofinal inference."
tags: []
sources: []
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T09:30:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/prefix_tests

***

Let $W_L$ start with the first $L$ shortcut parity bits of $63728127$,
then one zero, then the infinite ramp
$1^{16}0\,1^{17}0\,1^{18}0\cdots$. This is a specified formal H1 word;
no infinite positive integer realization is asserted. In particular the seed
used to define its finite prefix is not claimed to realize the spliced tail.

The full source-normalized operator at the second deep gap satisfies

| Word | Normal cuts $N$ | Exact cost interval |
|---|---|---|
| $W_{128}$ | $100\to122$ | $2^{38}<C<2^{39}$ |
| $W_{256}$ | $180\to202$ | $2^{162}<C<2^{163}$ |

The paired gain nevertheless increases by more than $2^{19}$ on each
of these two gaps. Thus the exact slack
$\kappa=C G_{\rm pair}(m)/G_{\rm pair}(n)$ exceeds $2^{57}$ and
$2^{181}$, respectively. This refutes an unqualified every-gap contraction
rule on formal H1 words. It says nothing against eventual contraction
with prefix-dependent selection or an estimate using actual integer H1.

The full 24-case test also includes a long zero prefix, an alternating
prefix, the seed prefix of length 64, and seven deterministic binary prefixes.
Each is followed by the ramp or by the ramp with shallow bursts
$0(10)^{b_i}$, where
$b_i=\lfloor(3(d_i+1)-\lceil\sqrt{d_i}\rceil-2)/4\rfloor$.
All 24 tested paired gains increase. Four exact costs exceed one; eight
coupled upper bounds exceed one. These are finite observations, not
uniform bounds. The driver defines every binary prefix exactly.

## Paid repair

L3206 gives $C\le8/(\eta_n G_{\rm pair}(m))$, retaining the old
norm factor. For $W_{128}$, the block $100\to270$ satisfies this
paid bound with value below $2^{-9}$. For $W_{256}$, the endpoints
$350,428,546$ do not yet make that bound less than one; endpoint $680$
does, with value below $2^{-26}$. No monotonicity in the endpoint is used.
Indeed on $W_{256}$ the exact cost from $180$ to $220$ is less than
one, while the costs to $260$ and $302$ exceed one.

There is a composable finite chain on the same $W_{256}$, with the same
guarded chart at the shared endpoint:

$$180\longrightarrow680\longrightarrow996.$$

Its two exact costs are below $2^{-32},2^{-72}$, and its two paid bounds
are below $2^{-26},2^{-68}$. Multiplying the exact rational paid bounds,
rather than these coarse powers separately, gives a product below $2^{-95}$.
The full least lifts for fixed chart coordinate $(3,1)$ have

| $N$ | Horizon $H$ | Exact valuation $\nu$ | Clearing $\delta$ | $\log_2(G_H/G_0)$ |
|---:|---:|---:|---:|---:|
| 180 | 271 | 272 | 0 | 91 |
| 680 | 791 | 795 | 0 | 111 |
| 996 | 1115 | 1115 | 0 | 119 |

Every image is primitive, odd-slope, on the certified frontier and satisfies
the primitive-three nonzero guard. The program reconstructs its rational
preimage, least integral denominator and full image gcd. The finite product
does not supply a cofinal sequence or an integer realization of $W_{256}$.

## Coupling matters

Whole-gap examples enclose complete deep-anchor gaps, including all intervening
letters. Bounds below are integer exponents enclosing the exact rational
costs; they are not fitted asymptotics.

| Source and cuts $N$ | Exact $C$ below | Coupled $A+B$ below | Separated $(1+E)A$ |
|---|---:|---:|---|
| Thue–Morse $144\to172$ | $2^{-6}$ | $2^{-4}$ | exceeds $2^9$ |
| Thue–Morse $362\to402$ | $2^{-7}$ | $2^{-5}$ | exceeds $2^{15}$ |
| Burst $114\to154$ | $2^{-19}$ | $2^{-18}$ | below $2^{-6}$ |
| Burst $184\to226$ | $2^{-25}$ | $2^{-23}$ | below $2^{-15}$ |
| Logarithmic burst $56\to144$ | $2^{-25}$ | $2^{-25}$ | exceeds $2^2$ |

These isolated blocks have missing edges between them; multiplying them
would be invalid. On the actual seed $63728127$, the tested blocks
$80\to160$ and $160\to320$ also retain the actual source root and
the exact transport slack. Both slacks exceed one, even where a floating
logarithm displays zero. The root is never removed by a chart change.

The finite evidence moves the selection interface and rules out simple
gap-by-gap or telescoping substitutions. The remaining arithmetic problem
is unbounded cofinal paired gain, or a proved decay rate for selected
complete-block costs, on arbitrary actual H1.
