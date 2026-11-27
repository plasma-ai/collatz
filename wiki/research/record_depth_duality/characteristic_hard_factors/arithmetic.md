---
name: research/record_depth_duality/characteristic_hard_factors/arithmetic
desc: "Finite counterexamples and repaired exact certificates for the still-open dyadic survivor-floor induction."
tags: []
sources: []
created: 2026-10-28T03:33:10Z
updated: 2026-10-30T08:05:35Z
---

# research/record_depth_duality/characteristic_hard_factors/arithmetic

***

Use the native maps, standard words and complete conditional consumer of the
[[research/record_depth_duality/characteristic_hard_factors/_index|main sketch]].
All proofs filed below have author standing. The open uniform floor has not
been inferred from numerical minima, lattice reduction or solver timeouts.

The [[research/record_depth_duality/characteristic_hard_factors/source_strata/_index|first/last correction strata retain the absolute source, exact terminal valuation and positive zero class]].
Their complete finite check gives $\mu(S_6^2)>2^{36}$ and the inherited
306/665 bounds, without proportional transition gain. The same page records
the periodic-density obstruction to an unrestricted sublinear count estimate
and the inconclusive two-boundary lattice boxes.

## Recurrence price through the characteristic transitions

For a cell of length $\ell$, its least start cover $N$ is characterized by
$g(N)\le\ell<g(N-1)$, where $g(N)$ is the maximum circular gap of the
first $N$ rotation points. The following entries are exact; a notation
$N:c$ means $c$ cells with cover $N$.

| Length | Start covers and cell counts | All-factor window | Characteristic cover |
|---:|---|---:|---:|
| 12 | 12:4, 17:8, 53:1 | 64 | 12 |
| 41 | 41:11, 53:30, 94:1 | 134 | 41 |
| 53 | 53:40, 94:13, 359:1 | 411 | 53 |
| 306 | 306:52, 359:254, 971:1 | 1276 | 306 |
| 359 | 359:305, 665:1, 971:54 | 1329 | 359 |
| 665 | 665:305, 971:360, 16266:1 | 16930 | 665 |
| 971 | 971:664, 1636:1, 16266:307 | 17236 | 971 |

At length 665 the longest, middle and shortest cell lengths are respectively
$-569+359L$, $485-306L$, $-1054+665L$. The characteristic cell is
$[1053-664L,484-305L)$ and its window is 1329. The one shortest cell
costs 16266 starts. The
[[theory/models_computation/L9533_characteristic_factor_recurrence/evidence/_index|pricing evidence]]
checks all 222110 cells for lengths 1 through 665, plus explicit boundary
words at the displayed scales. Integer powers of two and three certify
all comparisons. The general characteristic theorem, not extrapolation
from this table, supplies its all-length recurrence price.

## False scalar and factor-selection steps

The finite equalities $\mu(S_5)=\mu(S_6)=90842733$ refute a positive
multiplicative gain at every continued-fraction transition. Also
$\mu(S_4^3)=31866777$ and $\mu(S_4^4)=90842733$ refute the proposed
gain $\mu(S_4^{j+1})\ge2^6\mu(S_4^j)$ at $j=3$.
Both words are critical. In the anchored word $BC_\alpha$, $S_4^4$ and
$S_5^2$ begin at position one, $S_4^5$ at 42 and $S_5^3$ at 266.
The square $S_5^2$ is critical even though $a_6=1$.

Complete bounded searches give $\mu(S_4^5)>2^{32}$,
$\mu(S_5^2)>2^{32}$ and $\mu(S_6^2)>2^{32}$. The latter tests share a
long prefix, so they are not independent growth information. They do not
supply a floor exponent proportional to 306 or 665. The
[[theory/models_computation/L9536_dyadic_standard_power_floor/evidence/_index|finite floor evidence]]
reruns the complete searches without a cap and independently replays every
declared least survivor.

At length 18 the factor `ABABBABABBABABBABA` has floor 27246 and start
cover 53. Among all factors whose cover is at most $2(k+1)=38$, the largest
floor is only 16092. All 19 phase cells and both boundaries are checked.
Thus a cheaply recurring factor need not achieve the exact optimum floor.
This finite optimizer failure does not refute an eventual exponential
floor for characteristic prefixes with a smaller constant.

## Exact source-preserving repairs

For each word write $Qd_{\rm out}=Pd+E$ with the full allowed signed
corrections. Concatenation uses $E_{UV}=P_VE_U+Q_UE_V$; the interval
$[-C,C]$ alone is insufficient. The partial map is strictly increasing.
Possible positive fixed points lie below $C/|P-Q|$; complete checks find
none for standard periods 12,41,53, whose integer ceilings are 137,578,4041.
Above that ceiling the displacement sign is the sign of $P-Q$, and
$|G_w(x)-x|\le(|P-Q|x+C)/Q$. These cuts constrain iterated return maps
but have not supplied the dyadic floor.

Absence of a positive fixed point does not exclude small surviving
iterates. For $S_4$, the square has the exact transport
$45322\mapsto44712\mapsto44110$, and the fourth power has

$$90842733\mapsto89620022\mapsto88413770\mapsto87223754\mapsto86049754.$$

All native guards pass. Projecting two passes to their difference loses
the required closure $e=G_{S_n}(d)$. At $A$ a gap three maps to two;
at $B$ a gap two stays two with entering base residue two, or becomes
three with base residue zero. Every no-$AA$ driver therefore admits
such a projected path in $\{2,3\}$, switching to three just before
each $A$. This is the close-pair phenomenon of L9540, not a small
positive survivor at the original source zero. Restoring self-image
closure restores the correlated absolute source/image rows.
The [[research/record_depth_duality/escaping_images/evidence/_index|shared
native evidence]] replays these witnesses and the projected paths for
standard squares through length 1330.

The source-preserving certificate in
[[theory/models_computation/L9541_exact_guarded_composition_certificates/_index|L9541]]
has the following exact finite minima.

| Ordered concatenation | Prefix rows | Suffix rows | Minimum | Intermediate value |
|---|---:|---:|---:|---:|
| $S_3^2S_2=S_4$ | 729 | 3 | 79 | 88 |
| $S_4S_4$ | 2187 | 2187 | 45322 | 44712 |
| Separate $B$, then $S_4$ | 3 | 2187 | 59 | 79 |
| $S_5$ split after 20 letters | 531441 | 531441 | 90842733 | 111898677 |

It queries cyclic successors while retaining each original residue and
actual image. Full rows still cost $3^{\#B}$: the whole standard words
at lengths 41,53,306,665 require respectively $3^{24},3^{31},3^{179},3^{389}$
rows. The affordable split test is not a uniform construction.

Exact middle cuts also refute a coefficient-one density-product upper bound.
For $S_4^3$ split after 18 letters, the middle bound $2^{24}$ admits 5528
prefix-image candidates and no full survivor (the product heuristic is
$27/32$). At middle bound $2^{30}$ there are 60 survivors, exceeding the
heuristic 54. For $S_5$ split after 21 letters the corresponding count is
12, exceeding $81/8$. These are bounds on the intermediate value, with each
matching original source replayed. Additional cuts remain correlated through
their intervening native map; their codimensions cannot simply be added.

Two other shortcuts around this cost fail exactly. First, surviving $S_4^4$ at
$90842733$ does not permit commuting $S_4S_3$ to $S_3S_4$ at that source;
the reordered word fails its final guard. Second,
[[theory/models_computation/L9540_close_pairs_in_gap_domains/_index|L9540]]
constructs arbitrarily long critical domains with two points only two or
three apart. Global separation cannot be bootstrapped from the first
positive source floor. The valid repair keeps absolute location and the
full source/image relation.

The total rounding certificate $R_w$ is exact, but
$0\le R_w(x)-x\le25|w|/3$ on critical words. Reaching an exponential
source bound by literal iteration therefore takes exponential work.
An accelerated symbolic certificate needs additional information.

## Signed lattice and the remaining induction

For $Q=3^k$ and the one-based $B$ positions, put
$a_i=3^{i-1}2^{-s_i}\pmod Q$. The exact survivor condition is
$d+\sum a_i\delta_i\equiv0\pmod Q$, with $\delta_i\in\{-1,0,1\}$.
Use lattice rows $(Q,0,\ldots,0)$ and $(-a_i,e_i)$. For a bound $X$, scale
the digit coordinates by $X$, reduce the basis, verify its integer
unimodular change of basis, and unscale. Multiplication by the exact rational
inverse bounds every integer combination coefficient in the original box.
Only exclusion of that entire box proves a floor; a short reduced basis
does not.

The exact signed formulation is checked exhaustively for small words.
Bounded solver probes at the larger standard powers were inconclusive;
none provides a 306/665 floor. The equivalent inverse formulation uses
$A$: even output with source $3d'/2$; and $B$: output not congruent to two
modulo four, with source $\lfloor(3d'+2)/4\rfloor$. Its larger exclusion
queries were likewise inconclusive.

The next required theorem is uniform exclusion, at
$X=\lceil2^{\eta(j-1)q_n}\rceil-1$, of the specific cyclic intervals of
L9541 from the recursively represented target residue set for $S_n^j$.
Equivalently it may exclude the exact signed lattice box. The first tests
validate both interfaces and refute neither uniform theorem. They do not
prove either one. A further minimum census leaves this missing implication
unchanged.

## Bounded ordered queries and the missing scale gain

[[theory/models_computation/L9545_bounded_guarded_queries/_index|L9545]]
replaces pointwise rounding by bounded monotone source/image queries on an
ordered concatenation tree. Each call returns a least paired source/image,
an empty interval, or an explicitly inconclusive execution limit. Source
intervals remain attached to the original zero. Exact total forward and
reverse bounds make every intermediate intersection finite. Empty intervals
can be cached without expanding every residue of the composite word.

A paired periodic index for $S_4S_4$ uses 2187 rows per child instead of
4782969 composite rows. Its phase universes still have sizes 531441 and
524288, so enlarging the base indefinitely is not a complexity theorem.
The complete checks cover 447888 bounded queries on every word through
length six and 170 independent periodic successor queries. They reproduce
$\mu(S_5)=\mu(S_6)=90842733$ and certify empty source intervals
$[1,2^{30}]$ for $S_5^2,S_6^2,S_7,S_8,BS_8$.

These are certificate-representation tests, not stronger numerical floors:
the $2^{32}$ square exclusions above already imply more. The 306/665 tests
inherit a common $S_6^2$ prefix and do not prove growth across the transition.
At $2^{40}$, 100000-call bounded-query probes for $S_5^2$ and $S_8$ remain
inconclusive. Their limits assert no floor. The next question is whether
whole excluded source intervals admit an inductive cover with enough new
scale gain to prove the dyadic condition. Exact image states alone do not
coalesce: if $Q_V>P_U$, distinct prefix images in $[0,P_U)$ stay distinct
modulo $Q_V$. Coalescing intervals rather than single states is not ruled out.

## Signed spectrum and the phase that cannot be discarded

[[theory/models_computation/L9546_injective_signed_gap_spectrum/_index|L9546]]
proves that the signed digits in the congruence above are injective. The
survivor indicator, with no multiplicity factor, has unnormalized transform

$$\widehat{1_{S_w}}(t)=
\prod_{i:w_i=B}(1+2\cos(2\pi ta_i/Q)).$$

The $B$ density is $\alpha$, and the one-factor absolute mean is
$1/3+2\sqrt3/\pi$; its logarithmic mean is zero. These identities do not
make the actual frequencies independent. Numerical spectral norms are not
an exclusion certificate.

For $S_4S_4$ at original source bound 45321, the normalized prefix-image set
has 176 eligible phases and no suffix hit. Translating the normalized suffix
set by 420514 modulo 531441 creates a hit at original source 19683 while
preserving all Fourier magnitudes and cyclic spacings. That source does not
survive the actual native word. This is an information obstruction to a
phase-blind estimate, not permission to translate the prescribed endpoint.
A phase-sensitive estimate that preserves the actual two sets is still open.

## Implication audit

[[theory/models_computation/L9534_mechanical_gap_floor_inheritance/_index|L9534]]
gives a signed inheritance bound, not equality of gap and native-input
floors. Linear-priced exponential hard factors imply an exponential
all-factor floor and conversely; polynomial pricing yields only a one-way
stretched-exponential conclusion. In particular no reverse implication
at exponent $133/10$, and no gap/native-floor equivalence, is available
from a varying CRT lift. These missing inputs are unproved here, not
asserted false for the actual native maps.
