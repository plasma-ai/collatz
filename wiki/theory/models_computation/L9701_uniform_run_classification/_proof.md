---
name: theory/models_computation/L9701_uniform_run_classification/_proof
title: "Proof of L9701"
desc: "Minimum bounds classify the recurring A and rational B states, and explicit peak productions exclude a uniform descent."
tags: []
sources: []
created: 2026-10-28T15:47:34Z
updated: 2026-10-28T15:47:34Z
---

# Proof of L9701

Let $F_t$ denote the positive exponent-word map for $3x+1$, read in
application order. Its slope is $3^{|t|}/2^{E(t)}$. Write
$A=(1,2)$, $B=(1,2,4)$ and $H(x)=a(x+5)/48+b$.

## A recurrence for arbitrary period

Since $F_A(x)=(9x+5)/8$ fixes $-5$, the conjugate of $A^p$ fixes b
and has type $(2p,3p)$. Its fixed-point denominator divides $9^p-8^p$,
which is coprime to six. The hypothesis $b\in\mathbb Z[1/6]$ therefore
makes b an integer. The slope exceeds one and the word constant is
positive, so $b<0$.

All intermediate labels are negative: once a forward label became
nonnegative it could never return to b. Forward and backward denominator
arguments make all labels integers, and the branch equations force
oddness and exact valuations. Negation gives a positive ordinary native
$3x-1$ cycle with exponent ratio $3/2$.

If its least label m were at least seven, multiplication of the edge
equations would imply $2^{3/2}\geq20/7$, contradicting
$(20/7)^2>8$. Thus $m\leq5$. No cycle label is divisible by three,
so the possible minima are one and five. The first is the fixed point
of ratio one. The other is $5\to7\to5$, of ratio $3/2$.
It follows that $b=-5$ or $-7$, and the target word is respectively
a repetition of 12 or 21. This argument also applies to each closed
all-A path in a finite state machine with such coefficient denominators.
It does not constrain a transient state on an A path.

## B recurrence and its complete minimum bound

The fixed point of $F_B(x)=(27x+23)/128$ is $23/101$, so its
image is

$$
H(23/101)=\frac{11a+101b}{101}.
$$

A B-conjugate word has type $(3q,7q)$ and a positive fixed point.
Closure removes the factors two and three from the displayed denominator,
leaving a divisor of 101. The fixed point cannot be an integer: at a
positive ordinary $3x+1$ cycle the product of $3+1/x_i\leq4$ gives
$E/n\leq2$, whereas this word has ratio $7/3$.

Its reduced denominator is therefore 101. Scaling all labels gives a
positive odd native cycle for $u\mapsto(3u+101)/2^{v_2(3u+101)}$,
with ratio $7/3$. No numerator is divisible by three. If its minimum
were at least 51, the product equations would imply
$2^{7/3}\leq254/51$, contradicting $(254/51)^3<128$.
The minimum is one of the seventeen positive odd numbers at most 49
not divisible by three.

The exact native paths from every candidate either drop below that
candidate, enter a cycle without returning to it, or close at it.
The resulting cycles are precisely:

| Numerators, starting at the minimum | Exponents |
|---|---|
| 7, 61, 71, 157, 143, 265 | 1, 2, 1, 2, 1, 7 |
| 11, 67, 151, 277, 233, 25 | 1, 1, 1, 2, 5, 4 |
| 19, 79, 169 | 1, 1, 5 |
| 23, 85, 89 | 1, 2, 4 |
| 29, 47, 121 | 2, 1, 4 |
| 31, 97, 49 | 1, 3, 3 |
| 37, 53, 65 | 2, 2, 3 |

For completeness the other candidates are settled as follows. The step
counts include the edge reaching a smaller label, or all edges before
the first repeated label.

| Candidate | Decision | Steps |
|---|---|---|
| 1 | Enters the cycle of minimum 11 | 35 |
| 5 | Enters the cycle of minimum 29 | 4 |
| 13 | Reaches 11 | 29 |
| 17 | Enters the cycle of minimum 19 | 4 |
| 25 | Reaches 11 | 1 |
| 35 | Reaches 25 | 27 |
| 41 | Reaches 7 | 1 |
| 43 | Reaches 7 | 7 |
| 47 | Reaches 29 | 2 |
| 49 | Reaches 31 | 1 |

These finite paths, their valuations and every edge of the seven cycles
are reconstructed by the local evidence. The bound on possible minima
is what makes the table complete; no search cutoff is used as a theorem.

## The seven maps and the height obstruction

For one of the 27 cycle numerators u we must have
$a=(u-101b)/11$. Membership in $\mathbb Z[1/6]$ makes a an integer.
Checking the two possible b and all 27 u gives exactly

$$
(48,-5),(52,-5),(54,-5),(70,-5),
(66,-7),(72,-7),(78,-7).
$$

Each has an A word and a B or BB word: the fixed point and slope
determine the affine map, and the table supplies the corresponding
cycle phase. Longer positive words with the same affine map are not
alternative choices: slope fixes their type, and the numerator
recursively determines each exponent by its forced two-adic valuation.

Let W be the largest source macro cut in the w coordinate. The ordinary
cut lattice from
[[theory/models_computation/L9697_neighbor_predecessor_obstruction/_index|L9697]]
gives source maximum $M=216W-20$. A increases positive w and B
decreases every ordinary w. Thus W follows A and is an input to B;
it is a boundary of every applicable constant-run partition.

For $b=-5,a\geq54$, the final target A production before W is
$4(aW-5)\geq M$. For $a=48,b=-5$ the map is identity.
For $a=52,b=-5$ the B target requires an even number of B blocks
and begins with 112, whose third production is $351W-29>M$.
For $b=-7,a\geq72$, the first production at the largest cut is
$3aW-20\geq M$. The remaining map $a=66,b=-7$ sends B to 115,
whose third production is $(891W-85)/2>M$.
Every case therefore fails strict whole-height descent.

If only a is allowed in $(1/11)\mathbb Z[1/6]$, b is still forced
to $-5$ or $-7$. The B argument still reduces its fixed-point
denominator to 101, so each of the two b and 27 u gives a map:
54 in all. Every additional a has reduced denominator eleven.
At an ordinary cut $H(x)=aw+b$ is then integral exactly when
$11\mid w$. No further odd denominators are covered by this argument.

## The correct fixed-point condition and the transient escape

Requiring the source run's fixed point to be an integer would be false.
For $H_{70}(x)=70(x+5)/48-5$ the identity

$$
H_{70}F_{BB}H_{70}^{-1}=F_{(7,1,2,1,2,1)}
$$

holds although the source fixed point is $23/101$ and its image is
$265/101$. The correct condition is that H sends the source fixed
point to the target fixed point; neither is necessarily integral.

The useful delayed maps $46w-5$ and $68w-7$ do not satisfy the
uniform B hypothesis. Their B-fixed-point images are $1/101$ and
$41/101$. The former is preperiodic to the cycle of minimum 11;
the latter goes directly to $7/101$ without being periodic itself.
Neither can carry a pure $B^q$ run. Delayed exits, such as those in
[[theory/models_computation/L9700_transient_state_descent/_index|L9700's compatible transient construction]],
fall outside the classified repair class.
