---
name: research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/arithmetic
desc: |
  Exact affine and residue realization of surviving words, a first-failure
  threshold for actual descent, and a quantitative stopping-time count
  using an exact extremal boundary word and L328. Positive 3n-1 cycles
  isolate the integer compatibility information lost by survival counts.
tags: []
sources: []
created: 2026-09-15T06:53:01Z
updated: 2026-09-15T06:53:01Z
---

# research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/arithmetic

Use the shortcut map $T_{3,b}(n)=n/2$ for even $n$ and
$(3n+b)/2$ for odd $n$, with $b$ any odd integer. The combinatorics use
$\beta=\log_3 2$. All new derivations here are at the author standing of
the [[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/_index|sharp-survival argument]].
An unsubscripted $\log$ denotes the natural logarithm.

## The exact affine and residue data

For $w=v_1\cdots v_k$, let $a_j=\sum_{i\le j}v_i$, $C_0=0$, and

$$
C_j=3^{v_j}C_{j-1}+v_j2^{j-1}
=\sum_{i=1}^jv_i3^{a_j-a_i}2^{i-1}.                          \tag{1}
$$

For every integer start realizing this parity prefix, induction gives

$$
T_{3,b}^j(n)=\frac{3^{a_j}n+bC_j}{2^j}.                     \tag{2}
$$

The unique residue realizing the whole word is

$$
n\equiv-bC_k3^{-a_k}\pmod{2^k}.                            \tag{3}
$$

Here the inverse exists because 3 is odd. To check sufficiency rather than
only necessity, reduce the terminal numerator modulo $2^j$. In (1), terms
after $j$ are multiples of $2^j$, so
$C_k\equiv3^{a_k-a_j}C_j\pmod{2^j}$. Hence every prefix numerator in
(2) is divisible by $2^j$. The prescribed even branch can be integral
only at an even input, and the prescribed odd branch can be integral only
at an odd input, since $b$ is odd. Induction therefore gives the actual
parities as well as all intermediate integers. This reconstructs
[[theory/models_computation/L47_survival_sturmian_cocycle/_index|L47's residue-word bijection]]
while retaining its affine constant.

For every finite word there are positive representatives of its residue;
choosing a sufficiently large representative also makes all finitely many
intermediate values positive when $b$ is arbitrary. For $b=\pm1$ the map
already preserves the positive integers. Multiplication by odd $b$ permutes
the residues in (3), so the count is independent of $b$, although the
positions of the positive representatives change.

## What a first coefficient failure means

Now take $b=+1$ and a positive integer start. A surviving coefficient
prefix has $3^{a_j}>2^j$ at every time and therefore gives
$T_{3,1}^j(n)>n$. The converse for a fixed small start need not hold:
the additive term can postpone actual descent after coefficient failure.

Suppose $j$ is the first time $3^{a_j}<2^j$. If $j\ge2$, its last bit
must be zero, because appending one increases $a_i-\beta i$ by
$1-\beta>0$. Thus $a_j=a_{j-1}>\beta(j-1)>\beta j-1$, while
$a_j<\beta j$, so $a_j=\lfloor\beta j\rfloor$. At $j=1$, the failed
word is 0 and the same formula gives $a_1=0$.

Every nonzero summand of $C_j/3^{a_j}$ comes from a strictly surviving
earlier prefix. Consequently

$$
\frac{C_j}{3^{a_j}}
=\sum_{i=1}^j\frac{v_i2^{i-1}}{3^{a_i}}<\frac j2.
$$

At that first failure the exact condition for strict descent is

$$
T_{3,1}^j(n)<n
\quad\Longleftrightarrow\quad
n>\Theta(w):=\frac{C_j}{2^j-3^{a_j}}.                       \tag{4}
$$

Let $D_k$ be any upper bound on these thresholds for all first failures
of lengths $j\le k$. The bound need not be inferred from the count.
For integers $X,k\ge1$, define

$$
E_k(X)=\#\{1\le n\le X:T_{3,1}^j(n)\ge n\text{ for }1\le j\le k\}.
$$

Every such $n>D_k$ must realize a surviving word of length $k$. Each
residue class modulo $2^k$ contains at most $\lceil X/2^k\rceil$ integers
in $[1,X]$. Therefore

$$
E_k(X)\le\lfloor D_k\rfloor+
\left\lceil\frac X{2^k}\right\rceil N_3(k).                \tag{5}
$$

One may clip the first term at $X$. This inequality exposes the extra
uniformity required for a useful quantitative arithmetic conclusion.

## The exact extremal threshold

The worst threshold does not require enumeration of every surviving word.
Put $\nu_0=0$, $\nu_i=\lceil\beta i\rceil$ for $i\ge1$, and let
$v_i^*=\nu_i-\nu_{i-1}$ be the minimal positive word. Denote its
affine carry through time $i$ by $C_i^*$, with $C_0^*=0$.

A first failure can occur at $j$ exactly when
$\nu_j=\nu_{j-1}+1$. At each such $j$, its largest possible threshold
is attained uniquely by $v_1^*\cdots v_{j-1}^*0$. Consequently the
exact maximum over all first-failure words of length at most $k$ is

$$
D_k^*=\max_{\substack{1\le j\le k\\\nu_j=\nu_{j-1}+1}}
\frac{C_{j-1}^*}{2^j-3^{\nu_{j-1}}}.                       \tag{5a}
$$

This supplies a valid choice of $D_k$ in (5). It is not asserted to be
the smallest cutoff after restricting to realized positive integers.
The $j=1$ term is zero. The earlier first-failure argument gives the
necessary jump condition; the displayed word proves its sufficiency.
To prove extremality, write $p_t$ for the position of the $t$th one
in an arbitrary first-failure word, whose weight is $a=\nu_{j-1}$.
Survival just before that one forces

$$
p_t\le\ell_t:=\left\lfloor\frac{t-1}{\beta}\right\rfloor+1.
$$

For $t=1$, this says that the first bit must be one. For $t\ge2$,
it follows from $t-1>\beta(p_t-1)$. The minimal positive word has
its $t$th one exactly at $\ell_t$, and attains all these upper bounds
simultaneously. Since

$$
\frac{C_j}{3^a}=\sum_{t=1}^a\frac{2^{p_t-1}}{3^t},
$$

each summand increases strictly with $p_t$. This proves the maximum
and its uniqueness. It maximizes the real affine threshold before any
restriction on where the associated integer residue lies.

The two boundary powers and the carry update compute (5a) in $k$
arithmetic steps. The evidence rebuilds, in exact fractions, the table

| Horizon $k$ | Earliest maximizing $j$ | $\lfloor D_k^*\rfloor$ |
| --- | --- | --- |
| 64 | 46 | 281 |
| 128 | 65 | 867 |
| 256 | 233 | 4862 |
| 512 | 485 | 72058 |

For example, its exact count $N_3(64)=27542195013871668$ and (5) give

$$
E_{64}(2^{64})\le27542195013871949.                         \tag{5b}
$$

This is a count bound for starts without a strict descent by time 64,
obtained from exact finite-prefix data and the extremal theorem. It is
not a claim that each start below $2^{64}$ descends or converges. Neither
this finite example nor the general exact formula uses L328; that input
supplies the simpler all-horizon polynomial bound below.

## A uniform threshold cannot be bounded independently of length

This is an obstruction for the affine threshold over all words, before
using where their residues lie. Put $\nu_i=\lceil\beta i\rceil$ and
$\nu_0=0$. At every jump index $j\ge2$ with
$\nu_j=\nu_{j-1}+1$, take the first $j-1$ bits to be
$v_i=\nu_i-\nu_{i-1}$ and append $v_j=0$. All earlier prefixes survive
strictly, while the last has weight
$a=\nu_{j-1}=\lfloor\beta j\rfloor$ and fails.

For each of the $a$ one bits, $a_i=\lceil\beta i\rceil<\beta i+1$,
so $2^{i-1}/3^{a_i}>1/6$. Also $1<2^j/3^a<3$. Hence

$$
\Theta(w)=\frac{C_j/3^a}{2^j/3^a-1}>\frac a{12}.
$$

There are arbitrarily large jump indices and $a\to\infty$ along them.
Thus the maximum first-failure threshold cannot have a constant bound
valid at every length. This does not produce a positive integer realizing
the word below its threshold: that is exactly the residue-position
information absent from the estimate.

## A polynomial threshold from L328

The needed input is the effective irrationality measure in
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328, whose all-denominator bound separates the first-failure powers]].
It states at inherited tier 1 that, for every integer $p$ and $q\ge1$,

$$
\left|\log_2 3-\frac pq\right|>
\frac1{360q^{143/10}}.
$$

Its source theorem is consumed at L328's recorded published-source
standing; no new proof of that theorem is claimed here.

For a first failure with $j\ge2$, $a=\lfloor\beta j\rfloor\ge1$ and
$j/a>\log_2 3$. Apply L328 with $(p,q)=(j,a)$:

$$
\eta:=j\log2-a\log3
>\frac{\log2}{360a^{133/10}}
\ge\frac{\log2}{360j^{133/10}}.
$$

Since $e^\eta-1>\eta$ and $\log2>1/2$, (4) gives

$$
\Theta(w)<\frac{j}{2(e^\eta-1)}
<\frac{180}{\log2}j^{143/10}<360j^{143/10}.
$$

The $j=1$ threshold is zero. We may therefore use
$D_k=360k^{143/10}$ in (5) for every $k\ge1$.

**Quantitative consequence.** Let $h=H(\log_3 2)<1$ and
$k=\lceil\log_2 X\rceil$ for integers $X\ge2$. The sharp survival theorem
and (5), with the [effective upper constant](effective_bounds.md), give

$$
E_k(X)\le 360k^{143/10}+64\frac{X^h}{k^{3/2}}.              \tag{6}
$$

Indeed $X\le2^k<2X$ implies at most one representative per class and
$r^k\le rX^h<2X^h$. In particular, the number of starts at most $X$ which
never descend below their own starting value is

$$
O\!\left(\frac{X^h}{(\log X)^{3/2}}\right)\qquad(X\to\infty).
                                                                    \tag{7}
$$

The polynomial logarithmic term in (6) is absorbed asymptotically.
The finite bound can be weak at accessible $X$; the theorem is the exact
inequality and its stated asymptotic consequence. This gives a concrete
use for the new survival correction while keeping the additional
Diophantine premise visible. It is not an all-orbits descent theorem.
The set in (7) concerns starts that are minima of their entire forward
orbits; it does not count every start on a hypothetical divergent orbit.
Taking $k\to\infty$ at a fixed start does not preserve the premise
$n>D_k$. The preceding construction shows why replacing $D_k$ by a
length-independent affine threshold cannot repair this step.

## The positive-integer compatibility obstruction

For the all-ones word, (1) simplifies to $C_k=3^k-2^k$. Equation (3)
therefore gives the compatible residues $n\equiv-b\pmod{2^k}$ at every
level. At $b=-1$ these are realized by the positive fixed point 1. At
$b=+1$ their common 2-adic value is $-1$, and their least positive
representatives are $2^k-1$. Both signs have exactly the same surviving
word and the same coefficient products.

A nontrivial positive control is $5\to7\to10\to5$ for $T_{3,-1}$.
Its word is 110, with $C_3=5$ and
$T_{3,b}^3(n)=(9n+5b)/8$. Every prefix of the infinite periodic word
110110... survives: each complete block multiplies the coefficient
ratio by $9/8>1$, and its two internal ratios are $3/2$ and $9/4$.
Its compatible integer is 5 for $b=-1$ and $-5$ for $b=+1$.

Thus exponential thinning, the sharp polynomial correction, and existence
of a compatible 2-adic word all coexist with positive integer exceptional
behavior in the minus map. For the plus map, (5)-(7) control the number of
never-descending starts but do not exclude any individual candidate.
A stronger conclusion must control actual residue positions or
exclude the relevant compatible integer by additional arithmetic. It
cannot follow from these cardinalities alone.

## Conditional residue extensions

The [conditional first-failure law](residual_life.md) makes a further
arithmetic consequence precise. Among residue classes modulo $2^{k+\ell}$
whose first $k$ letters survive, the exact fraction surviving the next
$\ell$ letters is $N_3(k+\ell)/(2^\ell N_3(k))$. The sharp theorem
gives its order, its phase-dependent limiting distribution of remaining
time, and the critical exponential moment at $2/r$.

That fraction averages over all surviving prefixes. An all-ones prefix
with $(1-\beta)k>\beta\ell$ has every one of its $2^\ell$ lifts
survive the next $\ell$ letters. This is a concrete obstruction to a
decaying continuation bound uniform over individual residue cylinders.
It preserves the distinction between sampled extensions, one fixed
integer's compatible extensions, and actual descent after coefficient
failure. The sign controls above apply unchanged.
The local toolkit also proves a continuation bound within each cylinder
with specified height $y$, proportional to
$(1+y)e^{y\log(\beta/(1-\beta))}\ell^{-3/2}(r/2)^\ell$.
It is uniform on bounded height ranges and leaves the fixed integer's
choice of compatible lift unresolved.
