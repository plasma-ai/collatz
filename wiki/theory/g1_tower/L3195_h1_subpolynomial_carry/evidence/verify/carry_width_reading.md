---
name: theory/g1_tower/L3195_h1_subpolynomial_carry/evidence/verify/carry_width_reading
desc: A focused reading supports the fixed-source uniform carry-to-width transfer and the separate H1 subpolynomial argument, with a rational-lattice convention made explicit.
tags: []
sources: []
created: 2026-10-26T21:07:35Z
updated: 2026-10-26T21:07:35Z
---

# theory/g1_tower/L3195_h1_subpolynomial_carry/evidence/verify/carry_width_reading

***

## Question and ruling

The question is whether the multiplicative carry estimate at one original
positive integer passes to the complete carry image, its full coefficient
content, and its rational quotient norm uniformly in both indices. The
deciding test is to retain the original seed in both coordinates and then
divide the evaluation and its cost by exactly the same image content.

**Ruling: the intended transfer is supported.** Put

$$
K=\frac{8}{1-2^{-1/40}},\qquad H_M=2M\exp(K/3).
$$

On one positive shortcut orbit from $M$, every distinct prefix ending at
the zero-indexed odd time $t_n$ gives, for every cutoff $N>n$,

$$
b_{M+1,n,N}\le H_M.
$$

At a rank-two image, each primitive integral direction $z$ with nonzero
evaluation has

$$
\frac{2^{v_2((M+1)z_1+z_2)}}{h_{n,N}(z)}\le H_M.
$$

The constant has no dependence on $n$ or $N$. This composition uses
L6000's author-recorded reciprocal bound. Its proof was checked here;
this focused report awards no verification tier to it or any other source.
The separate L3195 argument also survives the complete-gap, harmonic-sum,
and odd-time checks below. No lower supplier, whole-L527 conclusion, or
classification of an open gap as strictly weaker than L527 is established.

One convention needs to be explicit in abstract L3184: the full lattice
must be a lattice of rational points for the claimed clearing of rational
optimal lifts. The actual carry lattice has this property. The variant
allowing an arbitrary full real lattice has a false attainment clause;
an exact counterexample appears below. The upper transfer itself does not
need the attainment clause.

## Exact subjects and scope

This is a focused adversarial reading in a fresh context on 2026-10-26 UTC,
separate from construction of the subjects. The supplied mathematical
comparison was treated as a proposition to refute. Full cards were supplied,
including their standing prose; this was not a tier-verification extraction.
There is no grading or tier assertion.

The byte-exact subjects are retained under
`evidence/assets/carry_width_reading/subject/`, relative to the owning
L3195 directory. Each suffix below that directory is the original
repository-relative path. Thus the snapshot path, rather than a temporary
checkout or a revision identifier, identifies the examined text. The path
prefixes in the following table are under `wiki/theory/`.

| Subject folder | Material read and proof scope checked |
| --- | --- |
| `g1_tower/L3195_h1_subpolynomial_carry/` | `_index.md` and `_proof.md` read in full; all deductions of the stated upper bound checked. |
| `models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/` | `_index.md` and `_proof.md` read in full; parity census, affine compression, terminal correction, shell sum and carry bound checked. Its `evidence/main.py` was read and run with `--quick`. |
| `models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/` | Statement inspected; the opening logarithmic product identity and finite reciprocal-sum passage checked. No verdict on the whole coefficient-stopping equivalence. |
| `g1_tower/L3181_weighted_carry_ceiling/` | `_index.md` and `_proof.md` read in full; source normalization, convolution, positivity and full-content upper transfer checked. The formal-word exactness discussion is not used as a lower supplier. |
| `g1_tower/L3184_primitive_quotient_width/` | `_index.md` and `_proof.md` read in full; quotient optimization, content cancellation and dyadic approximation checked under the rational-lattice convention. |
| `g1_tower/L577_anchor_clearance_reduction/` | Statement inspected; proof portions on the run law, future maxima, pd-anchor recurrence, clearance and H1 checked. No whole-claim reassessment or Lean audit. |
| `g1_tower/L1453_pd_exit_mass_uniformity/` | Statement inspected; the opening definitions and “Exit endpoints” proof checked, including the intervening shallow runs. The S-unit and conditional whole-target portions are outside the verdict. |

The lower primitive-gain supplier is an open dependency of the intended
contradiction, not a premise silently supplied by a source title or its status.

## The same source in both coordinates

Let $x_0=M\ge1$, $x_{s+1}=T(x_s)$, $Y=M+1$, and let $o_t$ count odd
inputs before time $t$. Write $A_t=3^{o_t}/2^t$. Direct multiplication
of the two branches gives

$$
\frac{x_t}{M A_t}
=R_t:=\prod_{\substack{s<t\\x_s\text{ odd}}}
\left(1+\frac1{3x_s}\right).
$$

For a distinct finite integer prefix, L6000 with lower floor $1$ gives
$\sum_{s<t}1/x_s\le K$, and hence $R_t\le\exp(K/3)$. The floor
parameter in L6000 is not the original seed: descent below $M$ is permitted.
No factor $M^{-1/40}$ has been inserted here.

The required change of coordinates is exactly

$$
\Omega_t=\frac{x_t+1}{Y A_t}
=\frac{M}{M+1}\left(1+\frac1{x_t}\right)R_t
\le\frac{2M}{M+1}\exp(K/3).
$$

The last inequality uses $x_t\ge1$. All quantities still refer to the
same original orbit. No new source at a pd anchor or at a later odd time
has replaced $M$.

The following checks of L6000 are load-bearing. The parity-word census is
a bijection on the $2^k$ integer residues. At ordinary starting values
at most $2^k$, with at most $3k/5$ odd steps, the $k$-step value is below
$2\cdot3^{3k/5}$. For an actual distinct prefix, different starting
indices inject into distinct endpoint values inside that interval; global
injectivity of $T$ is not asserted. Exceptional words have the binomial
bound in the source. The last $k$ indices contribute at most $k$; when
$k>L$, all $L+1$ indices fit inside that allowance. This accounts for the
finite terminal correction. The dyadic shell estimate then gives exactly
$8/(1-2^{-1/40})$ at lower floor $1$. The three integer certificates in
the proof pass exact arithmetic. None of these steps uses divergence
after the end of the finite prefix.

## The complete bank, with all scale factors

Let $E_j$ be the number of even steps before $t_j=j+E_j$, put
$E_{-1}=0$, $c_j=2^{E_j}-2^{E_{j-1}}$, and
$f(q)=\sum_{j\ge0}c_jq^j$. For $P(q)=\sum_{i=0}^n p_iq^i$ put
$B_P=[Pf]_{\le n}$ and

$$
D_n(P)=\sum_{i=0}^n|p_i|2^i3^{n-i},\qquad
\pi_n(P)=\left(3^nP(2/3),3^nB_P(2/3)\right).
$$

Both coordinates of $\pi_n$ are integral on integral coefficient rows.
For definiteness the complete bank is

$$
K_{n,N,\mathbb Q}
=\{P\in\mathbb Q[q]:\deg P\le n,
\ [Pf]_r=0\text{ for }n<r<N\}.
$$

Use its real extension $K_{n,N}$ and the full lattice
$K_{n,N,\mathbb Z}=K_{n,N}\cap\mathbb Z^{n+1}$, not a selected
sublattice of discovered rows. These are rational linear equations,
so the integral kernel spans the rational kernel. The image map is
$\pi_n$ restricted to this bank; $N$ changes the constraints, not its
clearing factor or the source.

In the notation $W_j=2^{E_j}y_{t_j}/2$, L3181 gives
$2W_j=3W_{j-1}+c_j$ and $2W_0=Y+c_0$. Thus
$W_{n-i}\le(2/3)^iW_n$, and direct expansion gives

$$
\ell_Y(\pi_n(P))
=3^n(YP(2/3)+B_P(2/3))
=2^{n+1}\sum_{i=0}^n p_iW_{n-i}.
$$

Since $2^{n+1}W_n=3^n(Y+f_{\le n}(2/3))$, the triangle inequality
yields, for every real coefficient row,

$$
|\ell_Y(\pi_n(P))|
\le D_n(P)(Y+f_{\le n}(2/3))
=D_n(P)Y\Omega_{t_n}
\le H_MD_n(P). \tag{1}
$$

The real extension is legitimate directly from the displayed finite sum;
it does not replace the orbit by a real trajectory. In particular (1)
holds before imposing the bank constraints, and therefore for every $N>n$.
Taking the maximum over $D_n(P)\le1$ gives the uniform width ceiling.
It survives rank loss; rank two is needed only for the full two-dimensional
quotient statement and the reverse supremum identity.

Now let an integral row have $\pi_n(P)=g z$, where $g>0$ is its full
coordinate gcd and $z$ is primitive. If $\ell_Y(z)\ne0$, then

$$
\frac{2^{v_2(\ell_Y(\pi_n(P)))}\operatorname{odd}(g)}{D_n(P)}
=\frac{2^{v_2(\ell_Y(z))}}{D_n(P)/g}
\le\frac{|\ell_Y(z)|}{D_n(P)/g}
\le H_M. \tag{2}
$$

Both the power of two and the odd part of $g$ have been retained.
Polynomial coefficient content is not a substitute for this image gcd.

At rank two define $h(z)=\min_{\pi_n(p)=z}D_n(p)$. A rational target
has a rational optimal lift because this is a rational polyhedral
optimization problem with an attained minimum. Clearing that lift in
the rational full lattice gives $P=kp$, $\pi_n(P)=kz$ and
$D_n(P)/k=h(z)$. For primitive integral $z$, the full image gcd is
exactly $k$. Equation (1), or (2) after clearing, gives the stated
primitive gain bound. It asserts no integral lift with $\pi_n(P)=z$.

For completeness, L3184's dyadic construction takes an optimal point
$z_*=(a_*,1-Ya_*)$ on $\ell_Y=1$, whose cost is $\eta=1/b_Y$.
Rounding $2^ja_*$ to $a_j\in\mathbb Z$ yields
$z_j=(a_j,2^j-Ya_j)$ and

$$
2^j\eta\le h(z_j)\le2^j\eta+\tfrac12h(1,-Y).
$$

The gcd of $z_j$ divides $2^j$. Dividing it and clearing a rational
optimal lift gives gain tending to $b_Y$. The approximation depth can
depend on the bank; no uniform bound on that depth is needed to identify
the supremum. This construction approaches the width of the given bank
and supplies no reason for those widths to grow.

## Rational-lattice convention

The sentence “a full lattice” alone does not force compatibility with a
specified rational structure if it means any full lattice in a real vector
space. For that literal broader reading, take $K=\mathbb R^3$ with
rational points $\mathbb Q^3$, $\pi(u,v,w)=(u,v)$,
$D(u,v,w)=|u|+|v|+|w|$, and lattice generated by

$$
(1,0,\sqrt2),\quad(0,1,0),\quad(0,0,1).
$$

The map is rational and integral on this full real lattice, and the norm
ball is rational. The target $(1,0)$ has the unique optimal lift
$(1,0,0)$ with cost $1$. But every lattice lift of $(k,0)$ has third
coordinate $k\sqrt2+c$, $c\in\mathbb Z$, which is nonzero for
every positive integer $k$. Therefore no cleared lattice lift attains
$D(P)/k=1$. This refutes that broadened attainment assertion.

Requiring a full lattice in $K_{\mathbb Q}$, or explicitly requiring
that rational vectors have integer multiples in the lattice, repairs the
clause. The carry lattice above already satisfies it. Neither the actual
carry conclusion nor the direct upper inequality has a gap at this point.

## L3195 checked independently

The actual integer depth bound also explains the required future maxima
without an additional source. Since $y_{t+1}\le(3/2)y_t$ and
$2^{a_t}\le y_t$, the score obeys

$$
3a_t-2t\le3\log_2Y+(3\log_2(3/2)-2)t\longrightarrow-\infty.
$$

The coefficient is negative by $27<32$. Odd runs and even runs are
finite on a positive integer orbit, so anchors recur. Maximizing the
anchor scores past any index gives a pd anchor. This confirms the
specific recurrence and attainment inputs used from L577.

At a pd anchor $c$ of depth $d$, the run ends at $e=c+d$. For positive
clearance $Q$, its smallest pd depth is $\lceil Q/5\rceil$, since
a run point of depth $a$ is pd exactly when $5a\ge Q$. Thus H1 forces
both pd-anchor depths and their clearances to tend to infinity; merely
unbounded depths would not suffice. For a sufficiently late exit, choose
the first later anchor attaining the future maximum. It is the next pd
anchor: any earlier later anchor with a smaller score is beaten by it,
and a tied earlier maximizer contradicts the choice of first. Hence

$$
Q_i=3d_{i+1}-2G_i>0,\qquad
G_i=c_{i+1}-(c_i+d_i)<\tfrac32d_{i+1}.
$$

Here $G_i$ includes all intervening shallow runs, exactly as required by
the relevant part of L1453. It is not the number of consecutive even
steps after the first exit.

The complete gap has $y_{c_{i+1}}=A_i y_{e_i}+B_i$. Its first step
is even, so its offset starts at $1/2$. For $B\ge1/2$, the odd update
$3B/2$ dominates the even update $(B+1)/2$ and this lower bound on $B$
persists. Thus, for every possible intervening word,

$$
0<B_i\le\tfrac13(3/2)^{G_i}.
$$

Put $d=d_{i+1}$, $h=\lfloor d/10\rfloor$, and write the actual
integer endpoint as $y_{c_{i+1}}=2^dm$. The integer certificate
$3^{15}<2^{24}$ gives

$$
\delta:=\frac{B_i}{y_{c_{i+1}}}
<\frac{2^{-h}}{3m}\le\tfrac13.
$$

The preceding odd run leaves $\Omega$ unchanged. Therefore
$\Omega_{c_{i+1}}/\Omega_{c_i}=(1-\delta)^{-1}$ and

$$
\log\frac{\Omega_{c_{i+1}}}{\Omega_{c_i}}
\le\frac{\delta}{1-\delta}
\le\frac{2^{-\lfloor d/10\rfloor}}{2m}. \tag{3}
$$

For a fixed depth, distinct endpoint states force distinct positive odd
parts $m$. Their reciprocal sum over at most $R$ transitions is at most
$H_R\le1+\log R$. H1 supplies an anchor past which every selected
endpoint depth is at least $10h_0$. Grouping (3) by depth, using

$$
\frac12\sum_{d\ge10h_0}2^{-\lfloor d/10\rfloor}
=10\,2^{-h_0},
$$

gives exactly the exponent in L3195. No assertion that all odd parts,
across different depths, are distinct is needed. No rate for H1 or
restriction on shallow intervening runs is used.

Finally $\Omega$ is nondecreasing: it is unchanged at odd steps and
multiplied by $1+1/y_t$ at even steps. The first pd anchor at or after
$t_n$ has ordinal at most $n+2$ when anchors are numbered starting at
one: earlier anchors are distinct odd times among the first $n+1$ odd
times. Comparing forward to that anchor is therefore an upper bound,
and its transition count is at most $n+2$. Choosing
$10\,2^{-h_0}<\epsilon$ and absorbing the finite initial segment proves
the claimed subpolynomial estimate. The width and gain consequences then
follow from (1) and (2) with $Y\Omega_{t_n}$ in place of $H_M$.

## Exact finite tests and the actual root

The retained `carry_width_checks.py` derives the bank from the actual
shortcut orbit of seven. It obtains
$c_0,\ldots,c_7=(0,0,0,1,6,56,64,128)$. At $(n,N)=(3,5)$,
the complete constraint is $p_1=-6p_0$, and

$$
\pi(P)=(-81p_0+12p_2+8p_3,8p_0),\qquad
D(P)=135|p_0|+12|p_2|+8|p_3|.
$$

Consequently

$$
h(a,b)=\frac{135}{8}|b|+\left|a+\frac{81}{8}b\right|,
\qquad b_{8,3,5}=8.
$$

The primitive target $(1,0)$ has the rational optimal lift $q^2/12$.
It has no integral lift, because $b=0$ forces $p_0=0$ and
$12p_2+8p_3$ is divisible by four. Clearing by $12$ gives the row
$q^2$ with image $(12,0)$, full gcd $12$, and cost $12$. Its gain is
$2^5\cdot3/12=8$, exactly the primitive quotient gain. Omitting the
odd content would instead give $8/3$.

The row $P=1-6q+6q^2+q^3$ is in the same complete bank. Its image
is $(-1,8)$ and its cost is $215$, so its affine evaluation is
$8-Y=7-M$. Multiplying by $-9/4096$ gives the recorded affine form
$9(M-7)/4096$. It is still an actual zero at $M=7$. Dividing by
content never changes a zero into a nonzero value; a finite valuation
and the gain in (2) are not defined for that evaluation.

Increasing the cutoff at fixed $n=3$ gives the following exact fixtures.
They test the normalization and rank qualifications, not H1.

| Cutoff $N$ | Image rank | Width at $Y=8$ | Supremum of full-content binary gain |
| --- | --- | --- | --- |
| $4$ | $2$ | $224/27$ | $224/27$ |
| $5$ | $2$ | $8$ | $8$ |
| $6$ | $2$ | $8$ | $8$ |
| $7$ | $1$ | $22528/3511$ | $2048/3511$ |
| $8$ | $0$ | $0$ | No nonzero row. |

For $N=7$ the kernel is generated by $(1,-6,-20,392)$, with image
$(2815,8)$ and cost $3511$; the evaluation is $22528=11\cdot2^{11}$.
The next constraint kills that generator. This exhibits the necessity
of the rank-two restriction on the equality of width and binary gain.
The source value at $t_3=4$ is $Y\Omega_{t_3}=224/27$, so the upper
bound holds for all these cutoffs, including rank loss.

The checker also verifies both exact coordinate products on the stated
six integer starts, content scaling by even and odd factors, and every
formal gap word beginning with an even step through length ten. The gap
words test the affine envelope only, not integer realizability or H1.
The source L6000 check was run in quick mode: compression through $k=10$
and finite distinct segments from 110 selected starts. These finite
checks passed under `python -O`; the written arguments, not those samples,
carry the universal conclusions.

From the repository root, run the focused fixtures with:

```sh
uv run --no-sync python -O wiki/theory/g1_tower/L3195_h1_subpolynomial_carry/evidence/verify/carry_width_checks.py
```

The copied L6000 ingredient check is at
`evidence/assets/carry_width_reading/subject/wiki/theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/evidence/main.py`
relative to the owning L3195 directory; its recorded invocation adds
`--quick`. Both checks take seconds or less in ordinary use. Neither is
a check of an infinite H1 orbit.

## Controls and remaining dependency

Repeated traversal of $1,2$ has $\Omega_{2r}=(4/3)^r$, so the
uniform carry ceiling would be false without distinctness. Distinctness
also supplies the separate fixed-depth harmonic bound. A formal word,
a two-adic source, or a different integer realizer at each length does
not supply those hypotheses for one fixed positive integer.

For $3x-1$, the corresponding coordinate is $y=x-1$ and an even step
has negative offset: $y\mapsto(y-1)/2$. The positive-offset domination
and monotone $\Omega$ used here must not be transported with that sign
erased. For $5x+1$, the coordinate is $y=3x+1$; the odd multiplier is
$5/2$. Even the sharper gap envelope $(1/5)(5/2)^G$ gives no decay from
$G<3d/2$, because $(5/2)^{3/2}>2$. The looser envelope printed in
L3195 is also valid and has the same failure. In L6000 the binomial
threshold must be greater than $1/2$ while the ordinary compression
needs a threshold below $\log_5 2<1/2$, so that argument also does
not transfer to multiplier five.

The supported consequence is precise: for one hypothetical divergent
integer H1 orbit, any cofinal family of rank-two complete banks with
unbounded nonzero primitive gain would contradict the constant $H_M$.
L3195 alone asks for a stronger growth comparison against its
subpolynomial ceiling. The uniform ceiling removes that rate requirement,
conditional on the author-recorded L6000 input. It does not provide the
unbounded family. The deciding remaining test is an orbit-specific lower
supplier for these same full-content quotient norms and nonzero
evaluations; rank, large lifts, zero evaluations, or a changing source
do not meet it. No second research attack on that supplier is included.
