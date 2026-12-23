---
name: theory/models_computation/tao_power_rate/L14431_loss_on_two_block_paths
desc: |
  On shortcut words in 110 and 101 ending at an odd state,
  a loss at equal odd depth requires four consecutive 110
  blocks. Two tests distinguish loss on a suffix, loss after
  normalization and loss at the original deadline. The sharp
  odd depths are 38 for loss and 46 and 50 for the separations.
  The infinite word problem remains open.
tags: []
sources: []
id: L14431
statement: |
  On the positive shortcut T(2u)=u, T(2u+1)=3u+2 let S be
  the next odd return and H_i(u) the number of shortcuts
  from odd u to S^i u, H_0=0. Synchronization means equal
  states and equal odd departure counts at the same time.
  Suppose v reads r>=1 blocks A=110 or B=101 of input
  parities and ends odd. Write x_i=S^i v, z_j=x_(2j).
  For 1<=n<=2r let F mean that some z_j, 0<=2j<=n,
  synchronizes with a smaller positive integer by time
  H_n(v)-3j. Let O mean this with j=0. Let N mean that
  a positive odd y with S^n y=x_n has 2^(H_n(v)-H_n(y)) y<v.
  Consider all prefixes P A^4 with p blocks in P and 2p+6<n.
  Put m=2p+1, q=(3z_p-1)/16, Z=z_(p+3) and
  E_m(u)=S^m u-3^m u/2^(H_m(u)). Test 1 requires Z and
  Z+4 synchronized by H_n(v)-3(p+3). Test 2 requires
  positive odd y with S^m y=q and 8E_m(y)>E_m(v)-1.
  F holds iff some prefix passes test 1. N holds iff some
  prefix passes both tests. O holds iff some prefix passes
  both tests with H_m(y)<=3p+4 in test 2.
  Any prefix passing the synchronization test has n>=2p+38.
  Over all such paths the least n for N, for N without O
  and for F without N are respectively 38, 46 and 50.
  [map: shortcut T and odd return S]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T03:05:28Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14431_loss_on_two_block_paths

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14431_loss_on_two_block_paths/_proof|_proof]]: The last negative difference forces a prescribed sequence
of gaps ending at distance four. An inverse comparison at
the start of that sequence determines which losses extend
back to the original start. Two finite searches give the
first depths.

[[theory/models_computation/tao_power_rate/L14431_loss_on_two_block_paths/evidence/_index|evidence/]]: Enumerate the first equal-count meetings at distance four,
compare both prefix duration bounds and replay the three
examples at depths 38, 46 and 50.

***

**A smaller partner on a suffix can leave the original start
optimal. Even a loss of optimality can require an extra halving
on the original side before the starts synchronize.**

## Statement

Let $T(2u)=u$ and $T(2u+1)=3u+2$ on positive integers. Two starts
synchronize at time $t$ if they have equal states there and the
same number of odd departures in the first $t$ steps. Both equalities
persist. For odd $u$ put
$$
 g(u)=v_2(3u+1),\quad Su=(3u+1)/2^{g(u)},\quad
 H_i(u)=\sum_{a=0}^{i-1} g(S^a u),\quad
 E_i(u)=S^i u-3^i u2^{-H_i(u)}.
$$
Suppose the input parities from $v$ form $r\ge1$ consecutive
blocks $A=110$ or $B=101$, and $T^{3r}v$ is odd. Write
$x_i=S^i v$ and $z_j=x_{2j}=T^{3j}v$. The gaps in each block
are $(1,2)$ or $(2,1)$ respectively. Fix an integer $1\le n\le2r$.

* **Suffix loss $F$.** Some $z_j$, $0\le2j\le n$, synchronizes
  with a smaller positive integer by time $H_n(v)-3j$ from $z_j$.
* **Normalized loss $N$.** Some positive odd $y$ has $S^n y=x_n$
  and $2^{H_n(v)-H_n(y)}y<v$.
* **Original loss $O$.** The suffix loss holds with $j=0$.

Synchronized partners may start even. Normalized competitors may
start at a multiple of three. Their words are unrestricted.

Consider every prefix $PA^4$ with $p$ blocks in $P$ and $2p+6<n$.
For each put
$$
 m=2p+1,\qquad X=z_p,\qquad q=(3X-1)/16,\qquad Z=z_{p+3}.
$$
Apply the following tests at that prefix.

1. The pair $Z,Z+4$ synchronizes by time $H_n(v)-3(p+3)$.
2. There is a positive odd $y$ with $S^m y=q$ and
   $8E_m(y)>E_m(v)-1$.

Then $F$ holds exactly when some prefix passes test 1.
The event $N$ holds exactly when some prefix passes both tests.
The event $O$ holds exactly when some prefix passes both tests
with the additional restriction $H_m(y)\le3p+4$ in test 2. Thus
$O\Rightarrow N\Rightarrow F$. Each prefix passing test 1 has
$n\ge2p+38$. Over all starts and lengths the minima are

| Event | Least odd depth $n$ |
| --- | ---: |
| $N$ | 38 |
| $N$ without $O$ | 46 |
| $F$ without $N$ | 50 |

## What it says

The suffix test compares just two starts four apart. The prefix
test asks whether a path into $q$ saves enough to beat $v$.
Its duration decides whether that saving is available at the
original deadline. At depth 46 a witness $2v-7$ synchronizes
with $2v$ at time 70, while $v$ has no smaller synchronized
partner by time 69.

## What it does not give

An infinite positive path of these blocks avoiding $A^4$ would
never lose after normalization. The tests neither produce such
a path nor force a successful prefix on every infinite path.
The tests concern only equal odd counts.

## What was on file and what is new

The comparisons in the claim ledger for synchronized partners,
odd return minima and the two blocks concern different deadlines
or source sets.
[[theory/models_computation/tao_power_rate/L13876_uniform_odd_meetings/_index|L13876]]
gives eventual permanence of optimal incoming paths at late
sites on a fixed orbit.
[[theory/models_computation/tao_power_rate/L13888_paired_unit_criterion/_index|L13888]]
uses synchronization on prescribed classes with a partner prime
to three and no deadline.
[[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_index|L14166]]
bounds the duration of an optimal path among unit sources.
[[theory/models_computation/tao_power_rate/L14353_terminal_loss_at_different_depths/_index|L14353]]
compares different incoming depths in a projected map.
Here all three losses are tested at the same odd endpoint of
the given path, and the first possible separations are sharp.

## Standing

Proved at tier 0. The statement and argument come from working
notes on optimal odd paths and synchronized meetings. Two Astra
readers independent of the writers and the card author checked
the sign argument and the finite comparisons. The card author
derived the tests, the bounds at the last sign change and the
duration cutoff in the [proof](_proof.md), and reproduced the
finite calculations. No independent verification record is filed.

**Dependency roles.** The proof derives all bounds directly.
The other claims give context.

## How to verify

Check the two different bounds on the residual after a gap of
one or two. Trace the transition to distance four and check
which initial halvings remain available at $q$. For the finite
parts run the [evidence](evidence/_index.md) from the repository
root with

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14431_loss_on_two_block_paths/evidence/main.py
~~~

## Roadmap

The finite tests and minima are proved. To exclude an infinite
optimal path by this method one would need both tests to pass
at the same prefix of every such path.
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960]]
asks for the exclusion of all infinite positive realizations.
