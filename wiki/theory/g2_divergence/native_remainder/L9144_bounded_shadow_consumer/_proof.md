---
name: theory/g2_divergence/native_remainder/L9144_bounded_shadow_consumer/_proof
title: Proof of the bounded-shadow consumer
desc: Native congruence guards, an exact close-shadow bound, rational separation at shadow changes, and two complementary bounds for every one-run.
tags: []
sources: []
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T10:30:00Z
---

# Proof of the bounded-shadow consumer

All notation is as in the claim. A native word of length $\ell$ and with
$o$ ones has affine action $(3^o z+E)/2^\ell$. For a reduced rational
with odd denominator, its prescribed word is equivalent to
$z\equiv-E/3^o\pmod{2^\ell}$. This follows by successive parity lifting;
the branch slope numerator is odd at every step. A block word has five
ones per seven letters and positive deposit.

## The one output and the parity guards

The first native block fixes $r\equiv92$ or $40\pmod{128}$. At those
least residues $R=8$ or $3$, and adding 128 to $r$ adds 13 to $R$.
Thus $3\le R<r$, and $R-1$ is one smaller positive original.

The periodic source $-C_w/(243^L-128^L)$ is in its period's parity
cylinder: reducing its denominator modulo $128^L$ gives $243^L$.
Its block map fixes it, so the same word repeats forever. Taking the
legal rational inverse branches through the preceding $j$ blocks gives
$a_N$. It agrees with $r$ modulo $128^N$. Consequently $A_N$ agrees
with $R$ modulo $128^{N-1}$ and follows precisely the actual output
word through $T_N$. All comparisons below occur within such a guaranteed
word, never beyond an assumed agreement window.

## A common interval and close shadows

Put $I=[-172/115,-136/115]$. A periodic block source is the negative
weighted average of its deposits divided by 115, hence belongs to $I$;
the same is true at every phase. Both block inverse maps
$u\mapsto(128u-c)/243$, $c\in\{136,172\}$, take $I$ into itself
and contract distances by $128/243$. Every block state of every source
shadow is therefore in $I$.

For $M>N$, both source shadows share the first $N$ blocks, giving

$$
|a_N-a_M|\le\frac{36}{115}\left(\frac{128}{243}\right)^N.
$$

Let $O_N$ count actual output ones before $T_N$, and set
$K_N=5(N-1)-O_N$ and $\mu_N=3^{O_N}/128^{N-1}$. Both remainder
shadows follow the same word through $T_N$, so

$$
\left|w_N-S^{T_N}(A_M)\right|
\le c_*3^{-K_N},\qquad c_*:=\frac{468}{115\cdot243}<1. \tag{1}
$$

This bound is independent of how the suffix periods were selected.

## Denominator arithmetic and nonzero shadows

The period denominator $243^L-128^L$ is odd and prime to three.
Prefix inversion through $j\le N-1$ blocks adds at most $5j$ factors
of three to the reduced denominator of $a_N$. The remainder operation
does not increase this exponent. Thus, writing the initial remainder
denominator as $3^{h_N}q_N$ with $3\nmid q_N$,

$$
h_N\le5(N-1).
$$

One native one removes one denominator factor of three when present;
a zero removes none. All other odd denominator factors are preserved.
At a time with $O$ ones the denominator is exactly
$q_N3^{\max(h_N-O,0)}$.

We also need the shadow numerator to be nonzero. If $q$ is the reduced
denominator of its periodic source state, then $q$ is odd and prime to
three. Prefix inversion preserves its prime-to-three denominator, and
the remainder changes it to $q/\gcd(q,13)$. This could be one only if
$q=1$ or $q=13$. There is no integer in $I$. The only reduced fractions
of denominator 13 in $I$ have numerators $-19,-18,-17,-16$; their first
seven native letters are respectively

$$
0000011,\quad1000111,\quad0100001,\quad1111010.
$$

None is an allowed binary block. The remainder therefore retains a
prime-to-three odd denominator greater than one at every time. In
particular every $w_N$ and every intermediate shadow state is nonzero.
This argument includes a specific arithmetic use of the coefficient 13.

## Bounded denominators force divergence

Assume first only $\operatorname{den}(w_N)\le C$. At time $T_N$ the
$(N+1)$-shadow has denominator at most $3^7C$: its next seven steps can
remove at most seven factors of three and no other odd factors. If
$A_N\ne A_{N+1}$, the two shadows at time $T_N$ are distinct, since
they followed the same affine branch. Their difference is a nonzero
rational of denominator at most $3^7C^2$. Combining its lower bound
$1/(3^7C^2)$ with (1) gives

$$
3^{K_N}\le\frac{4212}{115}C^2. \tag{2}
$$

Such changes occur cofinally. Otherwise the selected initial shadows
$A_N$, and hence $a_N$, would be eventually constant. That fixed
negative rational would agree with the fixed positive integer $r$
modulo $128^N$ for arbitrarily large $N$. Clearing its fixed odd
denominator gives a nonzero integer divisible by arbitrarily large
powers of two, a contradiction.

At the cofinal changes, (2) bounds $K_N$ above, while

$$
\mu_N=(243/128)^{N-1}3^{-K_N}\longrightarrow\infty.
$$

All affine deposits of the ordinary output are nonnegative, so
$S^{T_N}(R)\ge\mu_NR$. Its literal orbit is unbounded. An unbounded
deterministic orbit of positive integers has no repeated state, since
one repetition would make its future periodic and bounded. It therefore
visits each finite set only finitely often and tends to infinity. This
last implication uses one fixed ordinary output, not a rational orbit
or a sequence of different finite-prefix originals.

## Joint height bounds every future one-run

Now assume $\operatorname{ht}(w_N)\le C$ and put
$J=\lceil\log_3(2C)\rceil$. Consider a literal all-one interval from
$T_N$ to $T_M$, where $M>N\ge2$, and put $\delta=M-N$.
Its length is $7\delta$.

If $K_N<J$, use the $M$-shadow. At $T_N$ its remaining denominator
exponent at three is at most
$\max(5\delta+K_N,0)$. Every later one, after this denominator is
cleared, contributes a factor of three to its numerator. Division by
two cannot cancel such a factor. Its final numerator is nonzero with
absolute value at most $C$, so

$$
7\delta\le\max(5\delta+K_N,0)+\log_3 C.
$$

If the maximum is zero, this is stronger than the following bound;
otherwise subtract $5\delta$ and use $K_N<J$. In both cases,

$$
2\delta\le J+\log_3 C. \tag{3}
$$

If $K_N\ge J$, the nonzero $N$-shadow satisfies $|w_N|\ge1/C$.
The right side of (1) is strictly less than $1/(2C)$. Rewinding the
$M$-shadow along the all-one interval gives
$S^{T_N}(A_M)=(2/3)^{7\delta}w_M$. Consequently

$$
\frac1{2C}\le\left|(2/3)^{7\delta}w_M\right|
\le C(2/3)^{7\delta},\qquad
7\delta\le\log_{3/2}(2C^2). \tag{4}
$$

Every one-run contains an interval with these aligned endpoints after
discarding fewer than fourteen boundary letters. This includes a run
beginning before $T_2=7$. If no positive aligned interval remains, the
run itself has fewer than fourteen letters. Equations (3) and (4)
therefore imply the stated uniform bound $W(C)$ on every one-run.
For an ordinary state, its depth $v_2$ is precisely the following
one-run length, so the bound holds at every future native time.

Thus $D(t)\le3W(C)$. The supremum defining $D(t)$ is finite and
attained, and

$$
D(t)=\max(3v_2(S^t(R)),D(t+1)-2).
$$

At a non-pd time it follows that $D(t+1)=D(t)+2$. A tail without pd
times would contradict the uniform upper bound on $D$, proving their
cofinality. All their depths are at most $W(C)$.

## Scope and controls

No step selects another ordinary original. The selected rational shadows
may change with $N$; that change supplies (2) rather than an orbit splice.
A fixed-original height bound is still a hypothesis, not a consequence
of having constructed the shadows.

For $3x-1$, the shifted map has negative forcing, so the inequality
$S^t(R)\ge\mu_tR$ fails; its shifted cycle $4,6,9$ has expanding
homogeneous multiplier $9/8$. For $5x+1$, the corresponding temporal
remainder coefficient is $256-5^5<0$, so this smaller positive
construction is absent. The interval, its five-per-seven denominator
bound, and the denominator-13 exception all use the specified binary
plus-three blocks. No arbitrary-H2 extraction theorem is proved here.
