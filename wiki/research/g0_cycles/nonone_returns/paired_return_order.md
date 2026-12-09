---
name: research/g0_cycles/nonone_returns/paired_return_order
desc: "Balanced antipodes turn the paired-source problem into an open native order question; full conductor factors, exact cylinders and failed relaxations remain explicit."
tags: []
sources: []
created: 2026-10-28T07:00:00Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/nonone_returns/paired_return_order

***

The target is to exclude a globally least nontrivial positive ordinary
$3x+1$ cycle, ranked by its primitive $(A-K,b)$, whose exponent word is
cyclically built from $R_s=(1^s,2,2)$, $s=0,1,2$. Here $b$ counts
exponents above one. The
[[research/g0_cycles/nonone_returns/_index|source-conditioned return sketch]]
has an alternative to constructing a second orbit: compare the two actual
halves of the original source. The resulting
[[theory/g0_cycles/L8622_paired_fragment_return_order/_index|paired return-order statement]]
is open. Its conditional consumer and finite arithmetic reductions below
are author arguments, without independent verification.

## Complete-source consumer

Assume a primitive ordinary paired source exists at globally least rank.
For $n$ blocks and $S=\sum s$, its counts are
$K=S+2n$, $A=S+4n$ and $b=A-K=2n$. A nontrivial source has $S>0$,
so $A<2K$; positive unit forcing gives $2^A>3^K$.
The [[theory/g0_cycles/L2927_paired_exponent_normalizer/_index|paired normalizer]]
produces an ordinary strict target unless its conductor shares seven.
The target has the same presented counts and fewer blocks: if its period
reduces, its primitive excess drops; otherwise its block count drops.
Thus the lexicographic minimality used here suffices for that consumer.
The remaining source satisfies $7\mid 2^A-3^K$. Since $2$ has order
three and $3$ order six modulo seven, $K$ is even and
$A\equiv K/2\pmod3$. In these paired counts this means $S\equiv0\pmod6$,
so $A$ is even too.

Write $K=2k,A=2a$. For the cyclic binary word $e$ define

$$f(i)=\sum_{j=0}^{k-1}e_{i+j}-a.$$

Consecutive values differ by $-1,0,1$ and $f(i+k)=-f(i)$. An integer
unit-step path from a value to its negative meets zero. Hence some cut
splits the actual source into two words $\alpha,\beta$ of counts $(k,a)$.
Their starting points $x_0,x_1$ are distinct, since otherwise the source
would not have primitive odd period $2k$. Both are ordinary positive odd
integers, and their native half-paths exchange them.

Every cut, including one inside a block, is accepted by the grammar

```text
B --1--> O1 --1--> O2
B --2--> T, O1 --2--> T, O2 --2--> T, T --2--> B
```

All four states are allowed initially and finally. The two half-paths
have $k<a<2k$ and $2^a>3^k$. Paired return order would preserve the
order of the two ordinary starting points, contrary to their exchange.
This proves the implication from that open statement to the target.
It uses one complete ordinary source, not independent choices for its
prime factors. No auxiliary target period or repeated-rank comparison
is hidden in this final step.

Paired return order concerns all ordinary open pairs and is a stronger
sufficient assertion than this source consumer requires. Strict logical
separation from the target has not been established or independently confirmed.

## What the balanced conductor says

For a word $e$, put
$\rho(e)=\sum_{j=1}^k3^{k-j}2^{e_1+\cdots+e_{j-1}}$. Set
$u=2^a,v=3^k$, $\delta=u-v$, $\sigma=u+v$, and
$r_1=\rho(\alpha),r_2=\rho(\beta)$. The two actual affine equations give

$$P=x_0+x_1=\frac{r_1+r_2}{\delta},\qquad
M=x_1-x_0=\frac{r_1-r_2}{\sigma}.$$

The odd factors $\delta,\sigma$ are coprime and their product is the
full conductor. Ordinary admission is equivalent to $P,M$ both being
integers. When integral they are even, and the full odd numerator makes
$(P-M)/2,(P+M)/2$ odd integers. The positive full word then supplies all
other native states. This is a simultaneous condition on the same word.

The midpoint $P/2$ removes $\sigma$, but need not have half-count
dynamics. On the rational paired source `011211`, one balanced cut has

$$\delta=13085,\quad\sigma=52451,\quad
r_1=96829,\quad r_2=60191,\quad P=12,\quad M=5234/7493.$$

Its antipodes are $42341/7493,47575/7493$. All six balanced cuts
have midpoint $6$, which reaches the trivial ordinary cycle. Delta
admission alone supplies neither bounded clock nor a half-count word.
The missing sigma condition is explicit. Interpreting the algebraic
antisymmetric component as a literal $3x-1$ orbit has no proof here.

Conversely, sigma admission alone is inadequate even with binary words
and the seven residual:
[[theory/g0_cycles/L8621_binary_sigma_exclusion/_index|explicit primitive rational cycles cancel sigma while leaving delta unpaid]].
Their words violate the paired grammar.

## Exact cylinders and a sufficient spacing inequality

For a fixed positive exponent word $e$ with counts $(k,a)$, its native
odd input cylinder is

$$r_e=(2^a-\rho(e))3^{-k}\pmod {2^{a+1}}.$$

The residue is odd. The full affine congruence forces every prescribed
division exactly: reduce first modulo $2^{e_1+1}$, then divide the first
step and repeat. This also shows that two distinct words cannot have
the same cylinder. Set $u=2^a,v=3^k$ and
$z_e=(vr_e+\rho(e))/u$. For every integer $t$,

$$F_e(r_e+2ut)=z_e+2vt.$$

Consequently order at these counts, for all positive input heights, is
equivalent to increasing $z_e$ in the sorted residue list, including
the wrap inequality $z_{\rm last}<z_{\rm first}+2v$. It is a finite
exact test at specified counts, with no bound on input size.

Let $E_{k,a}$ be all accepted grammar fragments at those counts, and let

$$W=\max_{e\in E_{k,a}}\rho(e)-\min_{e\in E_{k,a}}\rho(e).$$

Let $g$ be the minimum positive cyclic gap in the distinct canonical
residue list modulo $2u$, including the wrap; a singleton has $g=2u$.
The proposed uniform bound

$$vg>W$$

is sufficient for paired order: each adjacent endpoint difference is
at least $(vg-W)/u>0$, also at the wrap. This implication is proved;
the bound for every contracting cell is open. It is stronger than the
word-correlated exact order test, so failure of the bound alone would
not refute paired order.

The complete finite census covers all $258$ cells with
$2\le k\le36$, $k<a<2k$, $2^a>3^k$, comprising $6517183$ distinct
words. All exact order tests and all sufficient spacing inequalities
pass. Among nonsingleton cells the least tested ratio $vg/W$ is
$405/37$ at $(k,a)=(4,7)$. This supplies no bound on the needed length.
The checker generates each word once using a subset of grammar states,
sorts the exact integer cylinders, and recomputes the whole domain.

## Failed relaxations and controls

The [[theory/g0_cycles/L8620_binary_equal_count_return_order/_index|ordinary binary reversal]]
has counts $(27,43)$, input gap $26$ and reversed output gap $22$.
Equal gaps also fail: the sigma families have gap $22$ or $70$, the
latter meeting the seven residual. Their exact repeatable carry loops
show why neither contraction nor count congruences alone force order.
The paired grammar is the surviving restriction.

Removing the binary hypothesis admits the ordinary reversal
$3061<3063$ to $1093>1091$, with words `511112` and `113213`.
Changing unit forcing to $13$ admits the binary reversal $45<47$ to
$53>49$ under words `221` and `122`. These checks distinguish the
ordinary unit lattice from rational scaling and arbitrary positive
forcing.

The positive $3x-1$ cycles through $5,17$ and negative $3x+1$ cycles
through $-1,-5,-17$ have the wrong sign or fail contraction. The
positive $5x+1$ cycles through $13,17$ use a different multiplier and
exponents above two. Their native cycles are replayed unchanged. No
sign-blind or multiplier-independent strict step is asserted.

S2 and V7 remain rational calibrations. Their counts are $(58,92)$;
all six balanced S2 cuts and all 26 balanced V7 cuts pass the fragment
parser, but their actual antipodal differences fail sigma admission
at every such cut. The
[[theory/g0_cycles/L2934_paired_count_transfer_component/_index|S2 success and V7 finite-language failure]]
retain their original scope. Neither becomes an ordinary counterexample
to the proposed order statement.

The next proof attempt uses the
[[research/g0_cycles/nonone_returns/inverse_excursions|exact inverse parameter refinement]]
to exclude positive-debt reversals. A parallel sufficient approach is a
uniform nearest-cylinder spacing estimate. Both have completed finite
first tests; neither has an all-length proof.
