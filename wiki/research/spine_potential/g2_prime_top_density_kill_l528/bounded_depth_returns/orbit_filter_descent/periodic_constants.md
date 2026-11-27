---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/periodic_constants
title: "Paying the original source through periodic affine constants"
desc: "A negative periodic constant yields a guarded literal source descent; complete local countertests show why its original arithmetic and future-profile hypotheses remain essential."
tags: []
sources: []
created: 2026-10-27T01:20:00Z
updated: 2026-10-27T01:20:00Z
---

# Paying the original source through periodic affine constants

***

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/source_price|inverse-price telescope]]
accounts for an actual branch, including expensive excursions, but
does not supply an affordable one. The construction below selects such
a branch on a specified original arithmetic domain. It leaves the
whole L528 source supplier open. All results here are author-recorded.

## Construction and the precise remaining implication

Fix the original parity cylinder $n\equiv15775\pmod{16384}$,
with word $11111011011011$. The local depth-two phase endpoint is

$$
y=\frac{37179n-677}{16384},\qquad a_0=\frac{37179}{16384}.
$$

[[theory/g2_divergence/L4521_periodic_constant_source_descent/_index|L4521 constructs a smaller positive source at this original seed]]
whenever $3^{38}\mid n$. It gives

$$
m=\frac{1224979098644774912}{1350851717672992089}n-5,
\qquad W=11(011)^{18}10001011110010,
$$

with $T^{70}(m)=y$ literally and coefficient below $91/100$.
The inverse word reaches peak original price $51/2$ before paying.
It is not available to a search that forbids that excursion.

If the input tail after time nine is entirely divergent with unit-gap
depths in $\{2,3\}$, L4500 supplies a divergent bounded-run output
from $y$. The smaller $m$ is therefore H2, contradicting ordinary
leastness. This consequence needs no finite-completion premise.
The output begins at depth two while the input recipe begins at depth
five, so no closure under repeating this same recipe is claimed.

The hard open link is coverage: from an arbitrary least divergent H2
input, obtain a useful endpoint and a literal paying branch with its
original guard. Neither the parity cylinder, its ternary divisibility,
nor its entire future profile follows from H2.

## Why a negative constant can construct positive sources

Suppose a literal inverse word at a proposed endpoint gives
$z=An-c$, with $c>0$ an integer. Suppose also that $-c$ is on a
negative shortcut cycle of word $v$. Write $T_v(X)=PX+Q$.
Its fixed point identity gives $Q=(P-1)c$. A negative cycle has
an odd step, so $Q>0$ and $P>1$. Repeating the inverse period
therefore acts by

$$
An-c\longmapsto AP^{-r}n-c.
$$

This contracts the coefficient, provided an original-source arithmetic
guard makes the steps integral and positivity is checked. The formal
negative cycle is not the positive input orbit.

At the displayed endpoint, the uniform entry word
$u=10001011110010$ gives $z=17n-10$. The constant $-10$
has cycle $-10,-5,-7$ and multiplier $9/8$. Choosing its $-5$
phase after repetitions yields the guarded source in L4521.

There is a short way to locate this word. Starting from the formal
constant $-677/16384$, keep exactly those inverse steps whose
constants remain dyadic. In 14 inverse steps every retained constant
is integral. The complete frontier has 97 paths. Negation turns their
negative constants into positive $3x-1$ values; exact forward traces
classify the finite list into cycles and preperiods. Nine frontier
paths are already on a cycle. A constant that becomes periodic under
further inverse steps must already lie on that cycle at the frontier,
since a deterministic forward cycle cannot leave itself.

The cheapest successful periodic continuation starts at constant
$-10$ with coefficient 17. Its first affordable phase needs exponent
38 in the original zero-ternary guard. L4521 gives the stronger
optimality statement over all single uniform inverse words at this
endpoint, not just periodic continuations.

The same test on the alternate $A$ endpoint has formal constant
$21167/8192$. Its 13-step dyadic frontier has 72 paths, all positive
integers, with minimum three. Further legal inverse steps on a
positive integer remain positive. This particular $A$ endpoint
therefore never reaches a negative periodic constant. A change of
filter alone does not guarantee availability of this mechanism.

## Other literal arithmetic payments at the same endpoint

An inverse word $110$ acts by $z'+5=(8/9)(z+5)$.
More generally, if $9^r\mid z+5$ and $z>0$, then

$$
z_r+5=(8/9)^r(z+5)
$$

is a positive integer and $T^{3r}(z_r)=z$ with word $(110)^r$.
For $r\ge1$, writing $z+5=9^ru$ gives $z_r=8^ru-5\ge3$.
Conversely that literal word forces the divisibility.

Apply this to the retained pullback of
[[theory/g2_divergence/L4511_refined_ternary_source_pullbacks/_index|L4511, which already pays the same B endpoint]].
Together with the original binary cylinder, the resulting guards are:

| Repetitions | Original ternary guard | Source |
| --- | --- | --- |
| 0 | $n\equiv32076\pmod{177147}$ | $(139264n-270459)/177147$ |
| 1 | $n\equiv209223\pmod{1594323}$ | $(1114112n-3049407)/1594323$ |
| 2 | $n\equiv4992192\pmod{14348907}$ | $(8912896n-32366871)/14348907$ |

At the one fixed source $n=1339440543$, these are respectively
$1053000319$, $936000283$ and $832000251$, all joining
$y=3039493405$. Their words prepend zero, one or two copies of
$110$ to $111111101101110001011110010$. The last value is
divisible by three, so no odd inverse predecessor is available even
after further doublings. The repeated word exhausts this source's
divisibility allowance.

Complete inverse banks with at most 20, 26 or 32 odd steps and
final price at most $9/10$ visit 527, 1859 and 9584 states.
The corresponding necessary even-step bounds are 10, 13 and 17.
They find two, three and three paid sources, exactly the listed
ones. Intermediate prices are unrestricted. These finite odd budgets
do not classify all inverse branches.

A distinct nonzero guard is

$$
n\equiv1541\pmod{2187},\qquad
m=\frac{2176n-4919}{2187},\qquad
w=110110111101011110010.
$$

It gives a literal source coefficient $2176/2187<1$ on the whole
joint cylinder. The first positive CRT witness is
$(n,m,y)=(32159,31995,72976)$. Symbolic word composition proves
the identity and integrality; four ordinary sources are replayed.
As with every join to this $B$ endpoint, the entire restricted future
is needed for the divergence and H2 conclusion.

## Two failed local acceptance rules

After $e$ inverse even steps and $d$ inverse odd steps, the exact
positive-integer operation is

$$
R_{e,d}(z)=(2/3)^d(2^ez+1)-1,\qquad
3^d\mid2^ez+1,
$$

with price multiplier $2^{e+d}/3^d$. Maximal available valuation
does not ensure eventual payment. At the current cylinder a greedy
short-block path with forward word $1110110$ ends at

$$
z_{\rm terminal}=\frac{153n-135}{128},\qquad
C_{\rm terminal}=\frac{153}{128}>1.
$$

This integer is a multiple of nine for every source in the cylinder.
Only doubling ancestors remain on this branch, so extending it cannot
pay. A different branch before the trap is required; the negative
periodic constant provides one under its explicit guard.

More strongly, the local $B$ prefix and a small full future depth
envelope do not always supply any paying branch. Take $n=15775$,
$y=35797$. Its actual future reaches the one-two cycle and its
full envelope
$D(y)=\sup_{h\ge0}(3v_2(T^h(y)+1)-2h)$ equals three.
If $T^r(m)=y$ and $C=a_0/P_m(r)<1$, monotonic shifted height gives

$$
m+1\le\frac{y+1}{P_m(r)}
      <\frac{y+1}{a_0}
      =n+\frac{15707}{37179}<n+1.
$$

Hence $m\le15774$. The exact forward closure of every such positive
integer avoids $y$. It closes 24995 new states at a previously
classified state or an actual cycle, with no orbit-length cutoff.
This excludes every paying inverse word, whatever its length or peak
price. The full depth envelope is certified on the first finite
trajectory and cycle traversal, since later repeats subtract a further
twice the cycle length.

This convergent input refutes the local-prefix-plus-depth supplier.
It does not refute the counterexample-conditioned supplier. Any
repair must use additional information, change its endpoint or give
an operation outside this join construction.

## Cofinal endpoints require increasingly complex inverse words

Let $\eta=\log2/\log3$. One literal inverse run of $\ell$ odd
steps has
$z_{\rm old}+1=3^\ell u$ and $z_{\rm new}+1=2^\ell u$ with
ordinary integer $u\ge1$. Consequently
$z_{\rm new}+1\ge(z_{\rm old}+1)^\eta$. Inverse even steps only
increase the shifted value. After $R$ odd runs,

$$
m+1\ge(y+1)^{\eta^R}.
$$

A fixed source cap $m+1\le B$, $B>1$, and growing $y$ therefore
require

$$
R\ge
\frac{\log(\log(y+1)/\log B)}{\log(1/\eta)}
\longrightarrow\infty.
$$

The integer lower bound $u\ge1$ is essential. One increasingly long
odd run, or any fixed number of runs, cannot supply cofinal growing
endpoints under a fixed source cap.

## Controls and next construction

For $3x-1$, the repeated $110$ inverse is $(8z+5)/9$ and fixes
the positive cycle point five. For $5x+1$ it is $(8z-7)/25$,
a prefix operation without a new-orbit assertion; the supplying
$B$ phase has negative leading coefficient. The other displayed
source formulas also fail the signed and quinary word identities.
All positive witnesses are replayed on their single original integers.

The next construction must select a useful phase endpoint and an
affordable inverse word from the hypothetical input's information.
Selection by a periodic affine constant is a concrete candidate:
the successful $B$ constant, failed $A$ constant and complete unpaid
finite $B$ endpoint are its first tests. A constant must be reached
with a guard holding at the original seed, and its output must have
the full controlled future. No theorem supplying those facts for
arbitrary H2 input is established.

All required computations are recomputed by the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/_index|shared exact evidence entry point]].
It preserves neither heuristic success banners nor finite fixtures
as substitutes for an infinite supplier.
