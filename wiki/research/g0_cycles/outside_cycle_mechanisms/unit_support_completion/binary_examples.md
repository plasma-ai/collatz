---
name: research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/binary_examples
desc: |
  Exact binary closures, ordinary equations, sign and multiplier controls, and the limits of their local growth criteria.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/binary_examples

***

## An ordinary source with new literal equations

The actual path $7\to11\to17\to13\to5\to1\to1$ has exponents
$1,1,2,3,4,2$. Fix $S=\{2,3,5,7,11,13,17\}$ before generation.
Starting from its six literal parameters and the universal seed, completion
has an exact fixed point of **108 pairs**. The evidence checks all possible
next completions and every derivation parent, with no rejected height or count
candidates. The complete Pell enumeration in [[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index|L7856]] proves that it is the full set of integer neighbors on this support. This conclusion does not follow merely from being a fixed point.

Eleven parameters are odd multiples of $3$ whose quotients are prime to $3$.
Six reproduce the source equations; the five new equations are

\[
\begin{aligned}
3\cdot65+1&=2^2\cdot49,&3\cdot85+1&=2^8\cdot1,\\
3\cdot121+1&=2^2\cdot91,&3\cdot385+1&=2^2\cdot289,\\
3\cdot833+1&=2^2\cdot625.&&
\end{aligned}
\]

These are literal ordinary equations from an operation on one actual ordinary
integer source. They are not claimed to belong to its original orbit.
The next steps from $49,91,289,625$ reach $37,137,217,469$, introducing
respectively primes $37,137,31,67$ outside $S$; the remaining output reaches
$1$. Thus equation generation does not imply forward-orbit support closure.

For example, parameter $195$, giving $65\to49$, has the following derivation:
$\Phi(15,39)=25$, $\Phi(25,51)=50$, $\Phi(33,39)=220$,
$\Phi(50,220)=65$; $\Phi(3,15)=4$, $\Phi(2,4)=5$,
$\Phi(4,5)=24$, $\Phi(21,24)=175$, $\Phi(65,175)=104$;
$\Phi(4,8)=9$, $\Phi(8,9)=80$, $\Phi(15,21)=55$,
$\Phi(33,55)=84$, $\Phi(50,84)=125$, $\Phi(80,125)=224$,
$\Phi(104,224)=195$. Every number here is a pair parameter.

The exact coordinate rank is seven, the pair rank fourteen, and the symmetric
solution count $645$. The conditional general S-unit comparison has threshold $2^{120}$. The self-contained integer bound is $1394$, and the eligible-row bound is $486$. The count of
ordinary equations is eleven, not $645$.

## Source conditions that are too weak

[[theory/g0_cycles/unit_support/L7854_balanced_source_finite_completion/_index|L7854 gives eight product-balanced ordinary edges]]
all drawn from the single orbit of $65$. They have $k=8,E=13$ and equal
input and output products, but different multisets. Their exact completion
closure has only thirteen pairs, seventy-five symmetric solutions and pair
rank fourteen. Positivity, integer unit offset, multiplier $3$, one ordinary
origin and the closed-product identity therefore do not force enough growth.
The example is not a periodic orbit.

[[theory/g0_cycles/unit_support/L7851_adjacent_completion_classification/_index|L7851 classifies adjacent source completions]]:
the only eligible ordinary edges are $17\to13$, $13\to5$ and $5\to1$.
All reach one. Moreover a single completion of any two source parameters
$3x,3y$ with $3\nmid xy$ is $1$ modulo $3$, so is not itself a literal
multiplier-$3$ pair. The iterated ordinary-path construction shows why this
local barrier does not settle the generation question.

## Exact binary control tests

The following thresholds belong to the conditional general S-unit comparison, whose external inputs remain unproved here. The integer controls use their original literal equations. An edge parameter
is the smaller of $\mu n$ and $2^a y$; extracting ordinary output rows keeps
the source's sign and multiplier. All cycles remain present in the data.

| Source | Parameters at fixed point | Literal equations | Coordinate rank | Symmetric solutions | Proposed threshold |
| --- | ---: | ---: | ---: | ---: | --- |
| $3x+1$ through $1$ | 4 | 1 | 2 | 21 | $2^{40}$ |
| $3x-1$ through $5$ | 7 | 3 | 4 | 39 | $2^{72}$ |
| $3x-1$ through $17$ | 11 | 8 | 9 | 63 | $2^{152}$ |
| $5x+1$ through $13$ | 7 | 3 | 6 | 39 | $2^{104}$ |
| $5x+1$ through $17$ | 7 | 3 | 5 | 39 | $2^{88}$ |
| $5x+1$ through $1$ | 10 | 2 | 3 | 57 | $2^{56}$ |

The additional literal row on the two negative-offset sources is the fixed
point $1\to1$. On the $5x+1$ source through $13$, the seed increases the
coordinate rank from five to six without a new prime; the table uses the final
exact rank. Each displayed set is closed under every integral completion,
with no height or count rejection.

For the rational unit word $(1,1,1,4)$, the states are
$65,121,205,331$ divided by $47$. Its offset-$47$ integer clearing retains
the same normalized pairs. The six direct completions, ordered by increasing
input parameters, are

\[
 \frac{13325}{1316},\quad\frac{4303}{658},\quad
 \frac{33800}{6251},\quad\frac{40051}{1974},\quad
 \frac{12584}{987},\quad\frac{106600}{2961}.
\]

They are nonintegral and introduce prime $7$; the third also introduces $19$.
Multiplying by $47$ leaves denominators $28,14,133,42,21,63$.
The successful operation consumes integer divisibility, which rational
normalization or denominator clearing does not restore.



## Local identities and the limits of binary growth

The increasing operation $\Phi(a,b)=a(b+1)/(b-a)$ is the algorithm of section 2 of Conrey, Holmstrom and McLaughlin, [*Smooth Neighbors*](https://arxiv.org/abs/1212.5161). Its elementary identity and divisibility criterion are derived in [[theory/g0_cycles/unit_support/L7850_integral_completion/_index|L7850]]; no external completeness theorem is assumed.

An integral output need not enlarge a set: $\{81,82,6723\}$ is already closed although $\Phi(81,82)=6723$. For $a<b$, the identity $\Phi(a,b)=a+a(a+1)/(b-a)$ proves $\Phi>a$. A seed $s\in\{1,2,3,8\}$ can interact with a larger $b$ only if $b\le s+s(s+1)\le80$. Those facts describe this operation, not all support-preserving operations.

For original parameters $3n,3m$ prime to $9$, any integral direct completion is $1$ modulo $3$ and therefore outside the original parameter set. Thus the original-source first-growth criterion is valid: some $(m-n)\mid n(3n+1)$ is necessary and sufficient for a first direct output. It does not force that divisibility.

For a full ordinary cycle the source-ratio product is $2^A/3^k$. Its integer-neighbor parameter would be $3^k/(2^A-3^k)$. The denominator is prime to $3$, so integrality forces $2^A-3^k=1$. Modulo eight excludes $A\ge3$; positivity leaves only $A=2,k=1$. Full multiplication is therefore not a nontrivial-cycle supplier.

For a finite arc with $2^A n_l=3^l n_0+C$, its ratio product is $1+C/(3^l n_0)$. The carry $C$ is odd and prime to $3$, as follows from the affine recursion. Its completion is integral exactly when $C\mid n_0$, equivalently when $C$ divides both endpoints. This condition is different from the periodic-source divisibility condition.

The decreasing product $\Psi(a,b)=ab/(a+b+1)$ escapes increasing-only inertness. Its exact support and valuation properties are [[theory/g0_cycles/unit_support/L7857_signed_ratio_completion/_index|L7857]]. The consecutive source $35\to53\to5$ gives $\Psi(105,159)=63$ and $3\cdot21+1=2^6$. Its joint binary closure with seeds has eleven parameters:

\[
 \{1,2,3,6,7,8,27,48,63,105,159\}.
\]

The new ordinary inputs $9$ and $21$ are divisible by $3$, hence not possible periodic states. In general a consecutive source $n\to y\to z$ with exponents $e,f$ gives

\[
 \Psi(3n,3y)=\frac{9n}{2^e+3},\qquad
 3\frac{3n}{2^e+3}+1=2^{e+f}\frac{z}{2^e+3},
\]

when $2^e+3\mid n$. This divisibility is equivalent to divisibility of $z$. The exact scan on odd $n<20000$ prime to $3$ finds $1010$ such outputs, all with input divisible by $3$. The dyadic exponent is $e+f$.

On the rational unit control, direct products include $117/47$ and $369/47$. Clearing gives $(117,164)$ and $(369,416)$, with difference $47$. The all-arity source-only obstruction is [[theory/g0_cycles/unit_support/L7859_ratio_congruence_obstruction/_index|L7859]].

Joint binary closure sizes for T1,M5,M17,F13,F17,F1 are $4,7,15,7,7,10$. The negative-offset M17 source gains $10,44,374,1000$. Its cycle remains present. These comparisons prevent interpreting decreasing growth as a sign separator.

All displayed calculations are recomputed by the two evidence entry points owned by L7850 and L7856. The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/_index|active sketch]] separates their generation properties from the missing quantitative supplier.
