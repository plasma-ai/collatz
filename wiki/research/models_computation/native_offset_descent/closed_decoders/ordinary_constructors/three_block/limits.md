---
name: research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/three_block/limits
title: "Exact limitations of the source selector"
desc: "Class-transfer arithmetic, interrupted-state anchors and ordinary-path countermodels distinguish scoped failures from the open global source selector."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:21:20Z
---

# Exact limitations of the source selector

***

## Same-type class transfer uses the divisor itself

For a fixed type $(n,E)$ put $D=2^E-3^n>0$ and
$\mathcal C_g=\{w:g\mid N_w\}$ for $g\mid D$, where
$N_w$ is the closed-word numerator. A certificate

$$
\gamma N_t=\alpha N_s+\beta D
$$

transfers membership of $\mathcal C_g$ when $\gcd(\gamma,g)=1$.
Thus a strict descent of a height minimizer of this class, with target
in the same comparison domain, must have $\gcd(\gamma,g)>1$.
The common prime is in $g$, not necessarily in $D/g$.

For an explicit counterexample to the complementary-factor assertion,
take $s=11231124$, $t=22222221$, and

$$
D=26207=73\cdot359,\quad N_s=15257=73\cdot209,
\quad N_t=58975,\quad H(x)=\frac{58975}{15257}x.
$$

Direct composition gives $F_tH=HF_s$, while the complete rational
maxima are $3980/359$ and $203132/26207$, with the latter smaller.
The coefficient denominator has gcd 73 with D and is not divisible by
359. Moreover, s is the unique height-minimizing necklace in
$\mathcal C_{73}$ for this type. The evidence checks all 429 necklaces
of positive compositions of 15 into eight parts; membership and complete
height are rotation invariant. For membership, this follows from
$2^{a_1}N_{\rm rot}=3N_s+D$ and $\gcd(73,6)=1$.
Thus the minimizer premise also holds. This is a whole-word rule on
repetitions of s, not a universal local constructor and not an ordinary
source cycle.

More exactly, a same-type certificate with $\gcd(\gamma,D)=1$
exists for specified s,t if and only if $\gcd(N_s,D)\mid N_t$.
Necessity follows by reducing modulo $\gcd(N_s,D)$. For sufficiency,
solve $\alpha N_s\equiv N_t\pmod D$, set $\gamma=1$, and use
$\beta=(N_t-\alpha N_s)/D$. A positive $\alpha$ can be selected
in its congruence class. This yields the whole-word affine identity,
not a bounded local grammar or a uniform height inequality.
If D is prime and $N_t$ is a unit modulo D, the unit-denominator
condition is exactly $D\nmid N_s$. Calling that supplier purely
rational does not remove the ordinary-source exclusion it requires.

Class transfer alone gives neither a lower bound of p different rules
at a resonant prime p nor a prohibition on every finite constructor
family. Such conclusions need each rule's residue set, applicability
domain and the independence of other primes. An affine gate is
$\gamma\mid\alpha x+\beta$ after normalization; when $\alpha$
is not a unit it need not be one residue class modulo the original
denominator. A rational class minimizer obstructs a height theorem only
if it belongs to that theorem's language and height domain. Also a
changed-type target is outside fixed-type minimality. In particular
these observations do not refute an exceptional decoder changing E.

## Grouping repairs and interrupted B recurrence

For the $h=3,i=2$ map of L9707, the three intermediate A states are

$$
H_j(x)=\frac{2035}{1736}(x+5)-5-\frac{v_j}{217},
\qquad(v_0,v_1,v_2)=(128,144,162).
$$

Their A outputs are $12,12,21$. At the B fixed point $23/37$
their images are $1,201/217,183/217$. The last two native rational
trajectories have preperiods 29 and 7 and eventually enter a cycle
of type $(24,51)$. A closed finite B-state extension would require
type $(3k,6k)$ and hence exponent average two. The anchor ratio
$51/24$ forbids that particular recurring extension at every k.
It does not forbid a mixed-source return or exclude ordinary sources.

For the paired $r=3$ map the six intermediate A phases have B anchors:

| Phase | Anchor | Preperiod | Eventual type |
|---|---|---|---|
| 0 | $1$ | 0 | $(1,2)$ |
| 1 | $2725/1241$ | 17 | $(40,84)$ |
| 2 | $149/73$ | 1 | $(32,60)$ |
| 3 | $2317/1241$ | 11 | $(40,84)$ |
| 4 | $61/73$ | 2 | $(32,60)$ |
| 5 | $1133/1241$ | 13 | $(40,84)$ |

The nonzero phases again have the wrong B-recurrence ratio. Three
turns of $(40,84)$ against $B^{40}$ change the slope by $2^{-12}$;
three turns of $(32,60)$ against $B^{32}$ change it by $2^{12}$.
Their combined counts balance those of $B^{72}$, but their affine
states do not thereby recur. The mixed-word identities in
[[theory/models_computation/L9708_compatible_transient_descent/_index|L9708 supply actual returns at specified states]],
with height and ordinary closure checked separately. Exits from every
scale of the pure-B ladders remain open.

The gate residues of $G_+,G_-,H$ modulo 1241 are $213,189,1141$.
Source A and B have affine permutation orders 6 and 48 on this ring.
Checking all $6\cdot48$ pairs proves that no $B^qA^r$ takes the
first gate to the second or the second to the first, for any $q,r$.
The successful mixed bridges contain more than one B-run. Residue
reachability remains only necessary: the positive-word decoder must
also succeed with its exact prescribed type.

Pure-A exits from $G_+$ to the paired H phases fail because
$G_+(-5)=-424/1241$ is even two-adically, whereas those phases are
odd two-adically. After the first positive exponent, its valuation
becomes negative and then strictly decreases. For $G_-$ the anchor
at $-5$ reaches a positive cycle of type $(28,66)$ after 13 steps,
never the negative H cycle. At the relative scales $2^{-12},2^{-24}$
both anchors are positive and cannot map to that negative cycle.
These facts classify these functional exits; they do not exclude an
ordinary positive source using a negative fixed-point argument.

## Bounded rounding and fixed polynomial states

For $H_0(x)=(37/39)(x+5)-5$, take the finite errors $-2j/13$,
$0\leq j\leq13$, and allow neutral A outputs 12 or 21.
The exact update is $j'=(9j-13d)/8$ for $d=0,1$. Its only edges
inside this interval are $0\to0$, $5\to4$, $8\to9$, $13\to13$.
Only 0 and 13 survive two consecutive A blocks; both represent the
same gate-zero residue. This disproves this bounded rounding repair,
not every pointwise or source-dependent map.

If degree-d polynomials $P_s$, $d\geq2$, satisfy
$gP_s=P_tf$ for source and target affine maps, define

$$
c_s=-\frac{[x^{d-1}]P_s}{d[x^d]P_s}.
$$

Comparison of the highest two coefficients gives $c_t=f(c_s)$.
On a closed source path its center is therefore the actual rational
fixed point of that path. At a fixed state there is at most one
primitive native source itinerary, so a finite graph of such states
can carry only finitely many primitive native source cycles. The
qualifier native matters: admissibility of arbitrary positive words
cannot be inferred from the polynomial identity alone. One quadratic
state for source letters 1 and 2 would require both centers $-1$ and
$1$, which is impossible. Coefficients depending on the entire unknown
source fall outside this finite fixed-state obstruction.

## Nine denominator-class tests without a period cap

Take the positive rational source words

```text
121213, 1113213, 1221223, 11231124, 11312133,
112132142, 112212134, 1112233113, 12222221223.
```

For each let $\delta$ be its reduced denominator and scale its
labels to positive odd integers $z=\delta x$. Any target with
denominator dividing $\delta$ follows the deterministic map
$z\mapsto(3z+\delta)/2^{v_2(3z+\delta)}$.
Strict whole-height decrease confines every target label below the
source's greatest scaled odd label. The complete finite functional
graph below that bound therefore tests every possible target period.
For each listed source the evidence finds no smaller cycle of the
same E/n ratio. The largest graph has 415712 odd vertices.
This is an all-period conclusion for nine bounded graphs, not an
all-type obstruction to changed-type ordinary constructions.

Counting rational target cycles cannot by itself make one ordinary.
The L9705 split family is not uniformly bounded in size: a source
$Q^hP^k$ has $h-1$ distinct split coefficients and complete maxima.
For a fixed source with Q-run gcd g, its displayed choices are bounded
by $\sum_{h\mid g,h\geq2}(h-1)$, while local parser choices
with the same cut map may duplicate a single native target.
A counting repair needs a theorem connecting target residues to
actual ordinary membership, beyond a period bound or more outputs.

## Ordinary controls and the exact remaining failure point

The [[theory/models_computation/L9708_compatible_transient_descent/_proof|unbuffered finite ordinary path witness]]
has a smaller target anchor but larger complete maximum. The buffered
construction charges every production instead. The rational fixtures
$W_4,W_0$ in that proof distinguish a successful denominator change
from the still-open fully resonant case. Neither fixture is an integer
cycle. The rational height-increase control $1469/1319\to697/1319$,
the decreasing denominator-6005 control, signed cycles, coefficient-five
native $33\to17$, and terminal repetitions retain their existing
scopes in the parent evidence. The new identities fail for coefficient
five; negative anchors are never ordinary exclusion premises.

The unresolved input is global: an actual least-height positive integer
cycle must admit one compatible closed target with an open gate and
strictly smaller full maximum. The conditional constructions prove
this only on their stated languages and residue domains. Fully resonant
ordinary quotient recovery, arbitrary parsing, and the complement of
the macro alphabets remain unknown. None is refuted by the rational
countermodels, and none is supplied by the finite searches.
