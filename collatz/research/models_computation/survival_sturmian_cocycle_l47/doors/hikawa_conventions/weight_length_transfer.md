---
name: research/models_computation/survival_sturmian_cocycle_l47/doors/hikawa_conventions/weight_length_transfer
desc: |
  Self-contained rotation bounds, crossing bijection and tail transform.
  Proves equivalence of weight and length Theta ballot refinements,
  rules out a constant length prefactor, and isolates a sufficient
  uniform endpoint upper bound.
tags: []
sources: []
created: 2026-09-15T07:11:15Z
updated: 2026-09-15T07:11:15Z
---

# research/models_computation/survival_sturmian_cocycle_l47/doors/hikawa_conventions/weight_length_transfer

***

This page derives the translation in the [dictionary](./_index.md).
All arguments are author-recorded. The conditional equivalence below does not
use a sharp upper-bound theorem. The separate
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/_index|sharp-survival argument proves both upper bounds for the same explicitly defined counts]].
The finite
[evidence](evidence/_index.md) checks the combinatorial interfaces; the
unbounded conclusions rest on the arguments here.

Throughout, $\beta=\log_3 2\in(1/2,1)$, $\lambda=1/\beta$,
$t_d=\lceil\lambda d\rceil$, and $\nu(k)=\lfloor\beta k\rfloor+1$.
Use $C(k,d),N(k),B(d)$ as defined in the dictionary. Put
$h=H(\beta)$, $r=2^h$, $\gamma=\lambda h$, and
$c=\lambda-\gamma>0$.

## A good rotation exists; it need not be unique

For a binary word with total weight $d>\beta k$, set
$S_j=a_j-\beta j$ for $0\le j\le k$. Distinct indices have distinct
heights: equality would express the irrational $\beta$ as a rational.
The minimum occurs at a unique $m<k$ because $S_k>0=S_0$.
Rotate after $m$. Before wrap-around, each new height is
$S_{m+j}-S_m>0$. After wrap-around it is
$S_k-S_m+S_i>0$, since $S_i\ge S_m$ and $S_k>0$.
This proves existence of a surviving rotation.

The uniqueness of the minimizing index does not classify every successful
rotation. For 1110, the four distinct rotations are 1110, 1101, 1011, 0111;
the first two survive. At the required prefix lengths, $3>2$, $9>4$,
$9>8$, and $27>16$ certify the potentially tight comparisons. The other
rotations fail at prefix 10 or at the first bit. Thus $C(4,3)=2$, whereas
$\binom43/4=1$. Periodic words create a further distinction between marked
rotation positions and distinct words: all four marked rotations of 1111
are good, although they spell one word.

The extracted discussion preceding Hikawa's Proposition 6.2 contains the
incorrect uniqueness assertion. The proposition's proof uses only existence,
as above. Partition all weight-$d$ length-$k$ words into cyclic classes, each
of size at most $k$. Every class contributes a survivor; every survivor
starts with 1. Therefore

$$
\frac1k\binom{k}{d}\le C(k,d)\le\binom{k-1}{d-1},
\qquad d\le k<\lambda d. \tag{1}
$$

No divisibility, primitivity, or unique-rotation hypothesis is needed.

## Elementary entropy and polynomial bounds

Set $d_k=\nu(k)$. The lower bound in (1) and the binomial entropy bound give

$$
N(k)\ge\frac1k\binom{k}{d_k}
\ge\frac{2^{kH(d_k/k)}}{k(k+1)}
$$

for sufficiently large $k$. For the upper bound, $H$ decreases on
$(1/2,1)$, so

$$
N(k)\le\sum_{d=d_k}^k\binom{k}{d}
\le(k+1)2^{kH(d_k/k)}.
$$

Here $d_k/k=\beta+O(1/k)$, hence $kH(d_k/k)=kh+O(1)$.
This proves $\log_2N(k)=kh+O(\log k)$, the root limit $r$, and
$N(k)/2^k\longrightarrow0$ because $r<2$.

Stirling bounds sharpen the polynomial information. Uniformly for
$d_k=\beta k+O(1)$,
$\binom{k}{d_k}=\Theta(k^{-1/2}r^k)$. Moreover, for $d\ge d_k$,

$$
\frac{\binom{k}{d+1}}{\binom{k}{d}}
=\frac{k-d}{d+1}\le\frac{1-\beta}{\beta}<1.
$$

Consequently there are positive constants $a,A$ such that eventually

$$
a k^{-3/2}r^k\le N(k)\le A k^{-1/2}r^k. \tag{2}
$$

For weights put $K_d=t_d-1=\lambda d+O(1)$. Summing (1) and using the
hockey-stick identity gives the particularly direct bounds

$$
\frac1{K_d}\binom{K_d}{d}\le B(d)
\le\sum_{k=d}^{K_d}\binom{k-1}{d-1}=\binom{K_d}{d}. \tag{3}
$$

Since $K_dH(d/K_d)=\gamma d+O(1)$, Stirling yields

$$
a' d^{-3/2}2^{\gamma d}\le B(d)
\le A' d^{-1/2}2^{\gamma d}. \tag{4}
$$

Thus both sharp lower bounds already hold. The extra factor $1/k$, or $1/d$,
in the upper bound is not supplied by these elementary estimates. Rounding
changes the entropy exponent by $O(1)$ and cannot remove this polynomial gap.
The positive-walk estimate below supplies the additional input.

## Crossings turn a weight total into a boundary count

Let $X_d$ count nonempty words starting with 1 whose proper nonempty prefixes
survive and whose endpoint first fails, at total weight $d$. Such a word ends
in 0: appending 1 increases its height by $1-\beta>0$ and cannot cause failure.
Its length is exactly $t_d$, since its last two lengths straddle $\lambda d$.
Thus appending the final 0 is a bijection giving

$$
X_d=C(t_d-1,d). \tag{5}
$$

For every survivor $V$ of weight $d\ge1$, append 1 followed by
$t_{d+1}-|V|-1$ zeros. Appending 1 preserves survival, and at the new weight
$d+1$ the first failure occurs exactly at $t_{d+1}$. Conversely, delete the
maximal terminal zero block of a first-crossing word of weight $d+1$, then
delete its last 1. The remaining word has positive weight $d$, is nonempty,
and is a surviving prefix. These operations invert each other. Hence

$$
B(d)=X_{d+1}=C(t_{d+1}-1,d+1),\qquad d\ge1. \tag{6}
$$

This also rederives the structural identity needed from Hikawa's Theorem 3.3.
Its exception matters: $X_1=1$ from 10, while the nonempty convention gives
$B(0)=0$. Appending 1 alone injects the weight-$d$ survivor set into the
weight-$(d+1)$ set, so $B(d+1)\ge B(d)$; consequently the sequence $X_d$
is nondecreasing, including $X_1=X_2=1$.

The time $t_d-1$ has $\nu(t_d-1)=d$. Therefore (5) is L47's boundary mass
$g_{t_d-1}(0)$, not an arbitrary endpoint or an average over phases.

## Exact finite and infinite tail identities

Write $D(j)=2N(j-1)-N(j)$. For $j\ge2$, a failure is a first crossing, so

$$
D(j)=
\begin{cases}X_d,&j=t_d\text{ for some }d\ge1,\\
0,&\text{otherwise}.
\end{cases} \tag{7}
$$

At $j=1$ the lost word 0 is excluded from the source's first-bit-1 convention;
it is already accounted for by $N(1)=1$. For $K>k\ge1$, telescoping (7)
gives

$$
\frac{N(k)}{2^k}=\frac{N(K)}{2^K}
+\sum_{k<t_d\le K}\frac{X_d}{2^{t_d}}. \tag{8}
$$

The entropy estimate proves the remainder tends to zero. For $k\ge2$,
$t_d>k$ is equivalent to $d\ge\nu(k)\ge2$, so (6) gives the exact identity

$$
N(k)=2^k\sum_{d=\nu(k)}^\infty 2^{-t_d}B(d-1). \tag{9}
$$

This is the bridge between the two marginals. In particular, the weight
conjecture supplies information about future losses, not a mere reindexing
of the present length row.

## The two Theta refinements are equivalent

**Weight implies length.** Assume
$B(d)=\Theta(d^{-3/2}2^{\gamma d})$. By (6) and $t_d=\lambda d+O(1)$,

$$
2^{-t_d}X_d=\Theta(d^{-3/2}2^{-cd}).
$$

The constants are uniform in $d$. The positive tail of this sequence is
comparable to its first term: the lower bound takes that term, and the upper
bound uses $\sum_{j\ge0}2^{-cj}<\infty$. Equations (8)–(9) yield

$$
N(k)=\Theta\bigl(2^k\nu(k)^{-3/2}2^{-c\nu(k)}\bigr)
=\Theta(k^{-3/2}r^k), \tag{10}
$$

because $\nu(k)=\beta k+O(1)$ and $1-c\beta=h$.

**Length implies weight.** Assume eventually
$a k^{-3/2}r^k\le N(k)\le A k^{-3/2}r^k$, with $a,A>0$.
Equation (5) immediately gives $X_d\le N(t_d-1)$, which is the required
upper bound for $X_d$.

For the lower bound choose one fixed positive integer $\ell$ with
$a(2/r)^\ell>A$. Put $t=t_d$ and telescope the unnormalized losses over
the last $\ell$ steps:

$$
2^\ell N(t-\ell)-N(t)
=\sum_{t-\ell<t_e\le t}2^{t-t_e}X_e
\le(2^\ell-1)X_d. \tag{11}
$$

The inequality uses monotonicity $X_e\le X_d$ and the fact that crossing
times are distinct integers. For sufficiently large $d$, the assumed lower
and upper estimates bound its left side below by

$$
\bigl[a(2/r)^\ell-A\bigr]t^{-3/2}r^t>0.
$$

Therefore $X_d\gg t_d^{-3/2}r^{t_d}
=\Theta(d^{-3/2}2^{\gamma d})$. Equation (6), including its fixed index
shift, proves the weight conjecture. This establishes both implications;
neither antecedent has been proved here.

## Information beyond the Theta equivalence

The equivalence preserves the two-sided order, including the power $-3/2$.
It supplies no common limiting constant or identical phase modulation.
In (9), many weights and their rounded crossing times contribute. Even a
pointwise asymptotic for one marginal would have to be passed through that
sum with a justified uniform bound.

A single positive constant prefactor for length is actually impossible.
There are infinitely many $j$ with $\nu(j+1)=\nu(j)$, since
$\nu(j)/j\longrightarrow\beta<1$. L47 gives $N(j+1)=2N(j)$ there. But
$N(k)\sim A k^{-3/2}r^k$ would force every adjacent ratio to tend to $r<2$.
Thus a finer asymptotic needs a nonconstant modulation or a different
averaging statement; a single amplitude cannot strengthen the Theta bounds.

More explicitly, define the normalized weight values
$b_d=d^{3/2}2^{-\gamma d}B(d)$ and write
$\delta_k=\nu(k)-\beta k\in(0,1)$. Equation (9) gives the exact normalized
transform, for $k\ge2$,

$$
k^{3/2}r^{-k}N(k)=2^{-\gamma}
\sum_{j\ge0}
\left(\frac{k}{\nu(k)+j-1}\right)^{3/2}
b_{\nu(k)+j-1}\,
2^{-c(\delta_k+j)}\,
2^{\{\lambda(\delta_k+j)\}-1}. \tag{12}
$$

This follows by substituting $d=\nu(k)+j$ and
$t_d=\lambda d+1-\{\lambda d\}$, using
$\{\lambda d\}=\{\lambda(\delta_k+j)\}$. Once a Theta bound is held,
the $b_d$ are bounded above and below. A finer phase-profile description requires
uniform tail control to pass normalized asymptotics through (12). That
additional information is supplied at author standing by the
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/phase_transfer|direct phase transform, including its one-sided limits and empty half-mass]].
It does not follow from Conjecture 7.1 alone.

The sufficient endpoint estimate can be stated with no source conventions left
implicit. Let $V_i$ be independent Bernoulli variables of parameter $\beta$,
and $S_j=\sum_{i=1}^j(V_i-\beta)$ with $S_0=0$. Set
$\tau=\beta/(1-\beta)>1$. For $y=d-\beta k>0$, the exact change of measure is

$$
C(k,d)=r^k\tau^{-y}
\mathbb P_\beta(S_1>0,\ldots,S_k>0,\ S_k=y). \tag{13}
$$

The sufficient upper bound is one constant $M$ such that

$$
\mathbb P_\beta(S_1>0,\ldots,S_k>0,\ S_k=y)
\le M(1+y)k^{-3/2} \tag{14}
$$

for all $k\ge1$ and all accessible $y>0$. These endpoints lie in
$\mathbb Z-\beta k$; the estimate must be uniform in that phase and must
start from $S_0=0$. Summing (13) over $y=\nu(k)-\beta k+e$, $e\ge0$,
then uses a uniformly bounded geometric sum
$\sum_e(1+y)\tau^{-y}$ to prove the sharp upper bound for $N(k)$.
Together with (2) and the equivalence, this establishes both refinements
conditional on (14).

Equation (14) is proved at author standing in the
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/positive_walk_toolkit|positive-walk toolkit with this strict starting event and uniform endpoint range]].
This page isolates its sufficient role; it does not claim necessity or
independent verification. A proof only for a terminal bridge
at height zero would not apply: zero is never an accessible positive-length
endpoint. Nor would a statement averaged over starting height establish the
required boundary seed.
