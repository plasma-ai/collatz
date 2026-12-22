---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/nested
title: "Ten nested sets at 600 trits"
desc: |
  The conditional probability of success on 1800 additional trits
  supplies 13218 bounds on fine residues.
tags: []
sources: []
created: 2026-12-20T04:37:24Z
updated: 2026-12-20T04:37:24Z
---

# Ten nested sets at 600 trits

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

The [integer replay](evidence/util/nested.py) gives 13,218 bounds for the fine group.
For example, at 3,138 trits and 34,539 shortcuts the fraction of failures
on each unit digit is at most $2^{-524639/65536}$. The calculation uses
the forecast, header and expansion laws in the
[pinned development](https://github.com/anotb/collatz-density-local/tree/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count) as mathematical inputs. The new argument
and arithmetic have not been verified in Lean.

All logarithms are binary. A successful inverse path of duration $C$
at precision $q+R$ uses exactly $R$ odd inversions and ends in the
specified set modulo $3^q$. We measure a failure deficit in units of
$1/U$ bit for $U=65536$, so an entry $x$ bounds the failure fraction
on each unit digit by $2^{-x/U}$.

## Keeping the conditional probabilities

Use the fixed preparation and weights of
[select600_family](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/SelectApply.lean) with the
[selection hypotheses](inputs.md). Keep every residue in the native 41-trit
cylinder with score $S\ge s=5.765$ as the fine set $F$ modulo $3^{2400}$.
The native residue is $23967703934892055739$ modulo $3^{41}$.
[Offers](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/Offers.lean) and the late forecast are assumed on this whole set. The
preparation and weights are the same at every threshold below.

Write a uniform point in this cylinder as $y+3^{600}v$ with $y$
uniform on its $3^{559}$ coarse classes and $v$ uniform on $[3^{1800}]$,
where $[m]=\{0,\ldots,m-1\}$. Put $M(y)=\mathbb E[S\mid y]$.
Using the projection onto 559 free trits for $M$, the five fields
of the assumed [NativeScore](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/SelectNative.lean) give
$$
 \begin{split}
 \mathbb E M &\ge m=.885(8.2-10^{-9}),\qquad
 M \le A=.886\cdot .376\cdot136,\\
 S-M &= X+R_0,\qquad
 \mathbb E X^2\le \sigma^2=.041750169^2,\qquad
 \mathbb E|R_0|\le\epsilon=10^{-9}.
 \end{split}
$$
In detail, take the same $P$ and the cap proved with
`Active.native_cap` in [select600_family](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/SelectApply.lean). In
[SelectFinish](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/SelectFinish.lean) use `fitsBands_of_prices` with
`prices600_of_rates` as in `select600_of_rates`, then apply
`frame_bounds` and [NativeBandBounds.score](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Selection/SelectJoin.lean). This stops
at the score bounds before the single-threshold selection.

For $1\le b\le10$ set $t_b=2^{-b}$ and
$$
       G_b=\{y:\Pr_v(S<s\mid y)\le t_b\}.
$$
Let $p_b$ be its relative size in the native cylinder. Then
$$
 p_b\ge\frac{m-s-\sigma/\sqrt{t_b}-\epsilon/t_b}{A-s}.       \tag{1}
$$
Indeed, for $y\notin G_b$, write $f(y)=\Pr_v(S<s\mid y)>t_b$.
Averaging $M-s\le |X|+|R_0|$ over the failing extensions gives
$$
 M(y)-s \le
 \sqrt{\mathbb E[X^2\mid y]/t_b}+\mathbb E[|R_0|\mid y]/t_b.
$$
Use Cauchy–Schwarz over these $y$ and the cap $M\le A$ on $G_b$.
This proves (1). No independence of the score and its projection is
needed.

## The initial deficit

Assume [Support114](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Header/HeaderBandSeed.lean) supplies $B$ distinct numerator classes modulo
$3^{155}$ on each unit digit, with 114 marks and 846 shortcuts, where
$$
 B=2086940214426410879076929400667441140213802487494862683991484086987190612.
$$
Assume the counting argument [native_count](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Header/HeaderCount.lean) applies to every $G_b$
because it uses only their common 41-trit address. Its lower bound on
the number of successes at 714 trits is $B|G_b|$ per unit digit, or
a fraction at least $B p_b/3^{154}$. From (1) the resulting deficit
entries for $b=1,\ldots,10$ are
$$
              238,234,229,220,209,193,169,137,91,25.
$$

## Replaying the local laws on each set

For row $k$ and position $a$ use
$$
 q=600,\quad R_k=36+13k,\quad C_{k,a}=187k-276+107a,
 \qquad 6\le k\le65,\quad 0\le a\le300.
$$
Initialize each row with the corresponding entry above. Padding one
odd inversion costs six shortcuts and every step in $k$ provides
$187\ge6\cdot13$. Pure doublings also preserve a bound holding for
both digits. Thus the entry to the left or above may always be copied.

Assume [law398](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Lift/LiftOptimizedSolved.lean) accepts **every** finite set $G$ and
every $q\ge600$ and returns both [local laws](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Lift/LiftReplay.lean). Neither the old
seed nor a bound on transfer to 2,400 trits is a hypothesis. We apply
the theorem separately to each $G_b$. Here are the exact updates in
[nested.py](evidence/util/nested.py), using [the profiles](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Lift/LiftOptimized.lean) and
[the mesh](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Lift/LiftRecords.lean) of [chart398](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Lift/LiftOptimizedLedger.lean).

For a profile let $w$ be its wide flag, $d$ its width, $s_0$ its short
multiplicity, and $s_1,\ldots,s_4$ its other multiplicities. Let
$\lambda_i$ be its lags with $\lambda_0=0$, $r$ its shift,
and $m'=\sum_{i=0}^4s_i$. The script uses $j=k-1-w\ge6$ with
$317(600+R_j)+6000\le200d$. It may omit eligible profiles.
At $a\ge\max_i\lambda_i$ let $v_i$ be the entry at $(j,a-\lambda_i)$
and $S_0=\sum_i s_i v_i$. The result is at $(k,a+w)$ since
$$
  C_{j,0}+107a+187+294w=C_{k,a+w},
  \qquad R_j+13(1+w)=R_k.
$$
Let $L_i,H_i$ be the lower and upper mesh integers and put
$g_i=\max(0,L_i-H_{\max(0,i-r)}-2)$.

* By `failure_step`, any $x$ satisfying $L_i\le x$ and
  $m'x\le S_0+g_i$ is valid. Use $i=0$ with $L_0=0$ to justify
  $x=\lfloor S_0/m'\rfloor$. Up to three times choose the last
  index with $L_i\le x$ and replace $x$ if the new quotient gives
  a larger bound.
* When $s_2+s_3+s_4=0$, choose $V\le20U$ with
  $2^{-V/U}\le1-2^{-v_1/U}$. This gives the required lower bound
  on the preceding success fraction. For an index $i$ with $H_i+1<V$,
  `SuccessLaw` and [Boost.apply](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Lift/LiftMirror.lean) give a new success fraction
  at least $2^{-V'/U}$ where $V'=V-\lfloor g_i/m'\rfloor$.
  Any $x$ with $2^{-x/U}\ge1-2^{-V'/U}$ works. This comparison is
  made with outward rounding directly, without using the ledger's
  saved reflection choices.

## Transfer to the fine group

At a common coarse input precision $n$ and clock $C$, let $u_b$ be
the fraction on one unit digit with no route to $G_b$. Use any upper
bounds $u_b\le2^{-x_b/U}$ just obtained. The fine failure fraction
at $(n+1800,C)$ on the same digit is at most
$$
                2^{-10}+\sum_{b=1}^{10}2^{-b}2^{-x_b/U}.      \tag{2}
$$
To see this, for each coarse input choose a witness to the largest
$b$ it can reach, or take $b=0$ if there is none. Make this choice
before adjoining the 1,800 trits. With a fixed successful word of
numerator $N$, the identity $3^{n-600}y'=2^C z-N$ shows that
increasing $z$ by $3^n v$ increases $y'$ by $3^{600}2^C v$.
The new 1,800 output trits are therefore uniformly distributed, since
$2^C$ acts by a permutation. Conditional failure is at most $2^{-b}$,
including the trivial case $b=0$. The identity
$$
          2^{-b}=2^{-10}+\sum_{i=b+1}^{10}2^{-i}
$$
and the nesting of the $G_i$ give (2) by averaging. This use of uniform
extensions concerns the count of all residue classes. It requires no
uniformity among the later crossings in the tree from five.

## Integer checks

Set $D=2^{52}$ and $a=4503551994910841$. The replay checks
$a^U<2^{52U-1}<(a+1)^U$, then successively multiplies by $a/D$
rounding down or $(a+1)/D$ rounding up. After adjusting by whole
powers of two this encloses $D2^{-x/U}$ between `lo(x)` and
`up(x)`. Every call of `at_least` uses the lower estimate for the
tested power. The upper estimate is used for `at_most`. Equation (2)
is rounded upward before the last conversion.

### Table format

Read `packedLower` and `packedUpper` from the mesh as 15325
least-significant-first fields of 28 bits each. Pair the two
entries at each index to obtain [the mesh rows](evidence/assets/mesh.txt).
Read `packedProfiles` as 1160 fields of 72 bits, in the same order.
Within a field the flag is bit 0, the width is bits 1 through 13,
the short multiplicity is three plus bit 14 and the shift occupies
bits 15 through 27. For $j=1,\ldots,4$ take seven bits at offsets
$14+14j$ and $21+14j$ for $s_j$ and $\lambda_j$ respectively,
extending an individual field by zeros. The [profile rows](evidence/assets/profiles.txt)
list the four initial values followed by all four multiplicities
and then all four lags.
