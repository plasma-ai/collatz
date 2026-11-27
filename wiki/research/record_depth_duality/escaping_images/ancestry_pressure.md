---
name: research/record_depth_duality/escaping_images/ancestry_pressure
desc: "Exact failures of local ancestry pressure and the remaining source-preserving certificate for pruned sibling heights."
tags: []
sources: []
created: 2026-10-28T08:50:00Z
updated: 2026-10-28T11:27:10Z
---

# research/record_depth_duality/escaping_images/ancestry_pressure

***

Use the maximal escaping sets and heights of
[[theory/models_computation/L9548_escaping_image_depth/_index|L9548]].
The [[research/record_depth_duality/escaping_images/_index|boundedness
consumer]] needs pressure on $E_m(Y)=\{v:h_Y(v)\ge m\}$, at the
same original interval and with every native branch retained.

## Exact failures of stronger pressure hypotheses

Pressure cannot be inferred from forward closure alone. The 77 internal
states of the path from 2754 to its first exit 4616 below $Y=4096$
form a forward-closed escaping subset. It has one exit and no collision.
After 16 images it has 61 states, although $77>4\cdot12$ and
$61>3\cdot77/4$. The actual full maximal image has additional ancestors;
discarding them loses precisely the correlations a pressure proof needs.

Even applying the tested constants separately to every **whole** exit
component fails. At $Y=2^{24}$ the root 13721237 exits to 20581856.
Its complete native component has 4185 vertices, root height 152 and
first empty image at 153. Its image sizes at times 57 and 73 are 97
and 80, respectively. Thus $97>4\cdot24$ but $4\cdot80>3\cdot97$.
The full escaping image sizes at these times are 2835 and 869, which
do satisfy the pressure comparison. This is a finite counterexample to
the stated componentwise constants at every cut, not to eventual
variants with another threshold or to pressure on the full images.
The evidence reconstructs this entire component from the root using
every possible predecessor, without scanning the ambient interval.

[[theory/models_computation/L9552_unbounded_sibling_age_gap/_index|L9552]]
gives an infinite obstruction to local sibling comparison. For
$v=32\cdot3^n-1$, $u=3v+1$ and the smallest dyadic $Y>u$, the
two siblings have $h_Y(v)\ge n$, $h_Y(u)=0$, while $3<Y/v<7$.
No fixed fractional comparison with a bounded additive allowance can
pay these discarded siblings. Their source $2^{n+5}-1$ still has
logarithmic size proportional to the long branch; a source budget
is not refuted.

An exponential volume substitute also fails.
[[theory/models_computation/L9549_complete_unary_components/_index|L9549]]
constructs an entire escaping component of exactly $n+1$ vertices
and height $n$ for every $n$. For multiplier three its root is a unit
modulo three. The construction preserves every native guard and signed
correction, including for $3x-1$ and $5x+1$. Its finite certificates include:

| Prescribed height $n$ | Dyadic exponent $q$ for $3x+1$ | Component size |
|---:|---:|---:|
| 12 | 15 | 13 |
| 41 | 46 | 42 |
| 53 | 58 | 54 |
| 306 | 314 | 307 |
| 665 | 676 | 666 |

These inverse words are not characteristic hard factors. The chosen
CRT sources pay their actual large height. No superlogarithmic depth
or failure of maximal-image pressure follows.

## A geometric reserve and its limit

There is an elementary positive reserve for a unit $v\pmod3$. Put
$r=1$ when $v\equiv2\pmod3$ and $r=2$ when $v\equiv1\pmod3$.
Among $k=r,r+2$, at least one has $2^kv\not\equiv1\pmod9$:
if the first were one, the second would be four. Choose it. Then
$w=(2^kv-1)/3$ is positive, odd and a unit modulo three. The native
inverse block is $v,2v,\ldots,2^{k-1}v,w$, with $1\le k\le4$.

Let $\lambda=(16/3)^{1/4}$. Each block endpoint satisfies
$w<2^kv/3\le\lambda^kv$. At each intermediate position $j<k$,
the factor over $\lambda^j$ is $3^{j/4}<3$. Iteration therefore gives
an ancestor at each inverse time $t$ strictly below $3\lambda^tv$.
If $v\in E_0(Y)$ and $3\lambda^mv<Y$, all these ancestors through
time $m$ stay below $Y$. They are distinct because their forward paths
escape. Hence the exact sufficient condition is

$$81v^4 16^m<Y^4 3^m\quad\Longrightarrow\quad h_Y(v)\ge m.$$

This pays available geometric room, not the height of an existing deep
sibling. Beyond a constant multiple of $\log Y$ it gives no positive
eligible vertex. It cannot supply the later-image pressure by itself.
The evidence checks 177450 native inverse positions and 4938 eligible
height inequalities in complete finite forests.

## A surviving replacement: original-root interval covers

[[theory/models_computation/L9550_unary_root_interval_cover/_index|L9550]]
keeps $x=r+Mt$ for the original escaping root and $v=e+Vt$ for its
current ancestor over one bounded integer parameter interval. Native
height and congruence guards refine that same interval. Its cases cover
all roots of unary prefixes, with no new endpoint chosen at a concatenation.

| Dyadic exponent $q$ | First empty unary-prefix length | Largest number of cylinders |
|---:|---:|---:|
| 16 | 16 | 7 |
| 41 | 49 | 21 |
| 53 | 52 | 29 |
| 76 | 72 | 49 |
| 166 | 164 | 111 |
| 306 | 304 | 205 |
| 665 | 660 | 464 |

All roots at $q=4,\ldots,12$ are also checked independently by direct
native traversal. The table is a finite exclusion certificate; no
uniform cover-size or first-empty-length bound has been proved.

The remaining failure point is exact: a full branching vertex may become
unary after pruning. Below 4096, the two predecessors 911 and 2734 of
1367 have heights 73 and zero. Only 911 remains in $E_1$. The full-tree
unary guard stops at 1367 and cannot represent that surviving branch.
The infinite sibling family rules out repairing this by a fixed bounded
allowance. The next certificate must retain verified depth conditions
on both siblings at the same original source, or pay their removal
through an aggregate source budget. The complete unary certificate is
implemented; that extension and its all-depth induction remain open.

The [[research/record_depth_duality/escaping_images/dyadic_comparison|signed
dyadic comparison]] gives another tested way to retain the full forest.
It reconstructs the upper excursions and their actual lower returns.
Its local positive budgets are obstructed even with complete unary
destinations, while the signed whole-forest bound remains open. A finite
word census does not prove that every depth-conditioned representation or
uniform induction is impossible.

## Finite tests of the actual pressure

The exact image profiles pass the candidate $(16,3/4,4)$ at every $m$
for each listed cut below. A ratio is maximized only over $N_m>4q$.

| $q$ | $N_0$ | First empty image | Largest $N_{m+16}/N_m$ above $4q$ |
|---:|---:|---:|---:|
| 8 | 118 | 24 | $5/37$ |
| 10 | 584 | 52 | $20/43$ |
| 12 | 2496 | 77 | $15/26$ |
| 14 | 6582 | 45 | $9/64$ |
| 16 | 26945 | 88 | $34/65$ |
| 18 | 106059 | 81 | $72/259$ |
| 20 | 423768 | 88 | $37/147$ |
| 21 | 851210 | 99 | $177/638$ |
| 22 | 1698232 | 118 | $4/13$ |
| 23 | 3402304 | 99 | $446/1755$ |
| 24 | 6814523 | 153 | $111/275$ |

The native controls pass the same finite predicate at $q=8,12,16$.
The one-step proposal with loss at least $N_m/16$ fails at $q=12,m=15$,
where $N_m=139$ and the loss is seven. Four-step loss at least $N_m/4$
fails at $q=10,m=16$, with sizes 43 and 33. These are failures of
the unqualified finite-threshold proposals, not every eventual version.

The maximal-image pressure itself remains open. The finite success and
the replacement interval certificate justify continuing its attack, but
provide no positive improvement to the required depth or FAST coefficient.
