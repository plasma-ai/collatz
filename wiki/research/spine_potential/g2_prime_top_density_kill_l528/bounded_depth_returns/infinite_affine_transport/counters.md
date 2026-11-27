---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/counters
title: "Guarded zero slides and deletion counters"
desc: "Exact source guards, real budget identities, fixed-debt formal paths, and the pole-return question with ordinary completion still open."
tags: []
sources: []
created: 2026-10-28T03:30:00Z
updated: 2026-10-28T07:02:37Z
---

# Guarded zero slides and deletion counters

***

These are restricted constructions for the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/_index|one-output transport sketch]].
All formulas have author standing. None supplies a path for every
hypothetical least divergent H2 input.

## Adjacent zero slides

At a block boundary write $b=x-y>0$ and choose the initial output once,
$m=n-b_0$, with $1\le b_0<n$. The permitted blocks and exact guards are

| Source guard | Input/output | New debt |
| --- | --- | --- |
| $b$ even, $e=x\bmod2$ | $e/e$ | $3^e b/2$ |
| $b=3\pmod4$, $x=1\pmod4$ | $10/01$ | $(3b-1)/4$ |
| $b=1\pmod4$, $x=2\pmod4$ | $01/10$ | $(3b+1)/4$ |

Substitution into the literal two-step branches proves each update and
guard. At any other odd-debt state this construction fails. The
successors listed are positive integers, so the same output remains
strictly smaller at block boundaries. Every zero moves at most one place.
[[theory/g2_divergence/L9384_bounded_zero_displacement/_index|L9384 supplies the full-future consumer if this path continues forever]].

Normalize $A_0=1$. At boundaries $A=1,B=-b$; a delay passes through
$A=1/3$ and an advance through $A=3$. Thus the family lies on three
vertical lines and intermediate intercept denominators divide three.
The intercept heights are unbounded. Finite slopes are not a finite
nonvertical cover or a finite-state automaton.

A common step consumes one factor of two in $b$. A slide produces
binary credit $v_2(3b-1)-2$ or $v_2(3b+1)-2$. At boundary clocks,
division by the corresponding source multiplier gives the exact identity

$$
\frac{b_t}{P_x(t)}=b_0
-\sum_{\text{delay starts }s<t}\frac1{3P_x(s)}
+\sum_{\text{advance starts }s<t}\frac1{3P_x(s)}.   \tag{1}
$$

Any finite reciprocal-multiplier reserve bounds these sums. A proof of
the modular guards remains a separate obligation. For odd multiplier $Q$ and sign $c$, the
slide numerators are $Qb-c$ and $Qb+c$ instead. This explicitly preserves
the signed and quinary controls.

For $b_0=2$, common one sends $2$ to $3$, and delay $10/01$ sends
$3$ back to $2$. The literal positive pair

$$
n=8^N-5,\qquad m=8^N-7
$$

therefore repeats the block $110/101$ for $3N$ steps with the same
initial output. This disproves the assertion that every replenishment
needs a new intercept. But its positive source cost grows with $N$;
the infinite input word forces $n=-5,m=-7$. In the one-sided delay
grammar $b=2$ can continue forever only on that input word: choosing
a common zero instead produces the unusable debt $b=1$.

## Longer slides

Allow disjoint slides across $1\le a\le R$ ones. Direct iteration gives

| Input/output | Exact guard | New debt |
| --- | --- | --- |
| $1^a0/01^a$ | $d(x)=a$, $b=2^a+1\pmod {2^{a+1}}$ | $[3^a(b-1)+2^a]/2^{a+1}$ |
| $01^a/1^a0$ | $x=-2\pmod {2^{a+1}}$, $v_2(b+1)=a$ | $[3^a(b+1)-2^a]/2^{a+1}$ |

For example $T^a(x)=(3^a(x+1)-2^a)/2^a$ on $a$ odd steps;
following it by an even step gives the first input branch. Applying
the opposite order to $y=x-b$ gives the stated difference. The
congruences state exactly that the intervening parities have the
displayed forms, including the final zero on whichever tape reads
$1^a0$. Each successor is positive.

During a slide the normalized level is $-1$ or $1$, returning to zero
at its end. Ordered zeros move by at most $R$, so L9384 applies.
The normalized budget increment is

$$
\frac{b'}{P_x'}-\frac b{P_x}
=\mp\frac{1-(2/3)^a}{P_x},
$$

negative for the first row and positive for the second. Neither choosing
a larger bound $R$ nor retaining a positive real reserve permits a reset
of the actual source or output.

## A formal all-length fixed-debt generator

If the input is free, choose a common one whenever $b$ is even; at odd
$b$ use the appropriate slide. This defines an infinite scalar path

$$
b\mapsto
\begin{cases}
3b/2,&b\text{ even},\\
(3b-1)/4,&b=3\pmod4,\\
(3b+1)/4,&b=1\pmod4.
\end{cases}
$$

Its compatible 2-adic input $z$ has output $z-b_0$, so the initial
affine coefficients really are rational and fixed. The periodic tests
are exact:

| $b_0$ | Repeated input word | Input/output sources |
| ---: | --- | --- |
| 1 | $01$ | $2,1$ |
| 2 | $110$ | $-5,-7$ |
| 4 | $11011001$ | $383/13,331/13$ |

The last input branch is $(243z+383)/256$, whose fixed point is
$383/13$. These examples separate ordinary positivity, negativity and
nonintegrality. The generator proves an infinite coefficient path, not
ordinary completion for an assigned input.

## Sparse deletion and return poles

[[theory/g2_divergence/L9385_sparse_odd_deletion/_index|L9385 gives the integer counter and full consumer]]
for $\delta\le e$. With $j=q_x-q_y$ and $C=3^j y-x$, a common-zero
block spends $v_2(C)$ binary digits, and a common-one block spends
$v_2(C+3^j-1)$. At odd $C$ only a source-odd deletion is allowed.
Starting from one $m<n$, $j$ must tend to infinity in a nonmerging
successful dominated path. The question is whether it can do so with
$\liminf j(t)/t=0$.

The expanding bounded-depth wait at $(j,C)=(1,-14)$ is concrete:
the common word $101$ returns $C=-14$ and has multiplier $9/8$.
Its common-value pole is $C/(3^j-1)=-7$, reached from initial debt
$b_0=9$ by a deletion. Waiting forever instead gives the negative
ordinary pair $(-5,-14)$, which merges at $-7$. Positive finite lifts
are not an infinite paid positive path.

The tested return question asks for a later state
$C=(3^j-1)r$ with larger $j$, first for $r\in\{-5,-7,-10\}$.
The finite search in [the evidence](evidence/_index.md) has no such return
within its explicit bounds. It does find $r=-1$, but L9385's invariant
$E=C+3^j-1$ proves that any departure from this pole cannot return to
it or to a pole below $-1$. Other expanding bounded-depth return blocks
remain open, as does their compatibility with the given ordinary input.

## Limits of formal control and pole classification

At $j\ne0$ define the virtual common-branch value
$w=C/(3^j-1)$. Then $E=C+3^j-1=(3^j-1)(w+1)$.
The signs of $E$ and $w+1$ agree only when $j>0$. The literal
paid pair $(n,m)=(2,1)$ at clock one has
$(x,y,j)=(1,2,-1)$, $w=1/2$, and $E=-1$.

Local mod-four freedom at some even-counter states does not imply an
arbitrary deletion schedule. From $(j,C)=(1,0)$, common zeros leave
$C=0$; the first common one gives $C=1$. Every subsequent mandatory
deletion sends $C$ back to one, so no later wait is available. More
generally, starting at $C=1-2^L$ forces $L$ deletions, with
$C_r-1=-3^r2^{L-r}$ for $0\le r\le L$. This is a formal counter
family, not a claim that a sign condition on $E$ survives it.

Classifying periodic common-branch waits also does not classify every
expanding bounded-depth continuation from a rational virtual state.
At $(j,C)=(1,-18)$, $w=-9$ follows
$11100(101)^\infty$: its values first are
$-9,-13,-19,-28,-14$, then the cycle $-7,-10,-5$.
The wait does not start at a periodic pole. Non-eventually-periodic
rational virtual orbits require a separate dynamical argument; they
are not excluded by a bounded pole census.

These failures leave the original source guards unpaid. Counting
available binary digits gives no fair-coin forcing theorem, and
from-clock-zero bank failures do not exclude an arbitrary finite
transient. Even inputs already have the proper output $n/2$ with
a shifted identical future, so a blanket exclusion of all
prefix-checkable forcing properties would prove too much.

The [fixed-gauge return mechanism](gauge_returns.md) permits insertions
and changes the budget lattice while preserving the same paid pair.
Its finite pole bridges do not assert that these formal freedoms solve
the ordinary source-selection problem.

## A coefficient correction at mergers

Value merger need not make a normalized affine state the identity.
For $n=4,m=1,A_0=1$, put $X=x+1$ and
$\beta=B+1-A$. Initially $(A,\beta)=(1,-3)$; after one step both
values are 2 but $(A,\beta)=(3,-6)$. The same value orbit continues
with $\beta=-2X$.

The correct pre-merger value equations for mismatching bits are
$y=(x-1)/3$ for $(e,\delta)=(0,1)$ and $y=3x+1$ for $(1,0)$.
In a general gauge these are
$\beta=(1/3-A)X+1/3$ and $\beta=(3-A)X-1$.
Only at the corresponding special slopes are they constant coefficient
states. Minimality excludes a paid value merger, not merely two points
in every possible coefficient chart.
