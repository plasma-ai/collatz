---
name: theory/models_computation/L14001_small_universal_maps/derivation/reset12
title: Reaching 1 at modulus 12
desc: |
  Eleven rules increase every input outside the reset class. The
  remaining rule sends its class to 1. One map gives complete
  reachability even on powers of 2 and on powers of 3.
tags: []
sources: []
created: 2026-12-17T20:16:53Z
updated: 2026-12-17T20:16:53Z
---

# Reaching 1 at modulus 12

[[theory/models_computation/L14001_small_universal_maps/derivation/_index|..]]

[[theory/models_computation/L14001_small_universal_maps/derivation/reset12/powers|powers]]: Powers of 2 enter the first A operation. Powers of 3 enter the last
H turn. A variant for a finite list of bases places 1 on a longer
cycle.

[[theory/models_computation/L14001_small_universal_maps/derivation/reset12/word|word]]: A carry marks each request. Two low bits select a floor operation or
a passive rotation. One passive step repairs a failed B.

***

**Theorem.** There is a fixed, effectively specified map $f$ of the positive
integers, rational affine on each residue modulo 12, such that
$$
  f(n)=1\quad(n\equiv1\pmod {12}),\qquad
  f(n)>n\quad(n\not\equiv1\pmod {12}).
$$
Its set of inputs reaching 1 is computably enumerable complete under many-one
reductions. Its set of inputs tending to infinity is the complement. Only the
starting integer varies. With a choice of the translation,
[[theory/models_computation/L14001_small_universal_maps/derivation/reset12/powers|the same map works even on exact powers of 2 and on exact powers of 3]].

The
[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/_index|modulus-14 construction]]
spent six rows reading three binary digits. We arrange the program so that one
base-four digit suffices. The four tests fit into a column modulo 3. One of the
four rows there already has a job returning from a subtraction. A congruence
modulo 16 lets it perform both jobs.

## The arithmetic program

We use the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset12/word|base-four construction]]
with the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/word|virtual machine and grid]]
it specifies. These supply fixed positive integers $L=4^m-1$, $M=2L$, $\Lambda$,
$c_A$, $c_B$, and an integer $X_h$ at which to signal halt. Write
$$
 K_A=M,\qquad K_B=M(\Lambda-15).
$$
The program has the following rules.

| $X\bmod4$ | action | $X'$ |
|---|---|---|
| 0 | H with $b=0$ | $X/4$ |
| 2 | H with $b=2L$ | $(X+2L)/4$ |
| 1 | A | $X+c_A+K_A\lfloor224X/M\rfloor$ |
| 3 | B | $X+c_B+K_B\lfloor X/(15M)\rfloor$ |

Every legal A input including the signal is **1 modulo 16**. The program has a
computable set of initializations from a fixed universal counter machine, with
$X_h$ encountered exactly on halting runs. Briefly, the program is a rotating
word using passive digits 0 and 2. In low-to-high order the neutral, A and B
blocks start with $(0,0),(2,0),(2,2)$. The same mark adds 2 to the first digit.
A neutral block stays passive. A request carries into the second digit, making
it 1 or 3. A data term $2L\cdot4^u15^v$ switches those two values when $u$ runs
out. The linked proof gives the control layout, the second counter test,
correction of a failed request, and the halt signal.

Use $U=448$ and set
$$
 b_A=UM/224,\quad b_B=15UM,\qquad
 \delta_A=127 b_A-UX_h,\quad \delta_B=1.
$$
On A or B let $n$ be the number of subtractions of $b_i$ from $UX+\delta_i$
until first nonpositive, and let $d=b_i n-UX-\delta_i$. By the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset12/word|depth calculation]],
$n$ is one plus the floor in the table. In detail the fractional part at the
signal is between $.875$ and $.876$ with floor 126, compared with less than
$.095$ at every other A. The shift therefore gives equality only at the signal.
The strides are even, $\delta_A$ is even and $\delta_B$ is odd. Thus
$$
 \begin{array}{c|c}
 \text{ordinary or switched A}&0<d<b_A,\ d\text{ even}\\
 \text{B}&0<d<b_B,\ d\text{ odd}\\
 \text{halt}&d=0 .
 \end{array}
$$
On H we subtract $4U$ from $U(X+b)$ to exact exhaustion in $n=X'=(X+b)/4$ turns.

## Coordinates and all twelve rows

First work before translation in a coordinate $y$. Choose an odd
$k>\max(b_A,b_B,3)$, set $s=2k+2$, and choose $a>k$ odd and large enough that
all the following $h_i$ are at least 2. Put $w_A=0,w_B=1$ and set
$$
 \begin{aligned}
 h_H &= s(a-k+1)-2(k-1),\\
 W_i &= s(b_i+U K_i),&
 h_i &= s(a-k+U c_i-\delta_i-U K_i)+w_i\qquad(i=A,B).
 \end{aligned}
$$
Let $E=2^{2k+4}$, $V=1+2^{2k}$, $I=1+3E$, and $D=12/I$. A *padded* row applies
$D^N$ times its indicated formula for a large fixed $N$ chosen below.
Normalization divides by $D$. The cells are indexed by $y\bmod4$ down the side
and $y\bmod3$ at the top.

| | 0 | 1 | 2 |
|---|---|---|---|
| 0 | normalize | A helper | B helper |
| 1 | transfer | enter H, $b=2L$ | H loop |
| 2 | enter A | enter B | B loop |
| 3 | reset | enter H, $b=0$ | A loop |

At a center $o$ we write
$$
 y=o+3^x2^v\mu
$$
where $\mu$ is a positive rational unit at 2 and 3. The working exponent is $x$,
the scratch exponent is $v$. The two tracked units are
$$
 m_2=3^x\mu\pmod E,\qquad m_3=2^v\mu\pmod3.
$$
When we multiply the displacement by $S_0=3^u2^t P$, where $P$ is a unit at both
primes, these change by the factors
$$
 [S_0]_2=3^uP\pmod E,\qquad [S_0]_3=2^tP\pmod3.
$$
The factors are multiplicative, including for negative exponents. At fixed $u,t$
we can prescribe both independently by CRT on $P$. In particular $[D]_2=3$ and
$[D]_3=1$.

Choose a positive integer $C$ with
$$
 C/3^k\equiv-1\pmod E,\qquad C/3^k\equiv1\pmod3 .
$$
Here $C/3^k$ is integral. The invariant at the decision point is
$$
 y=C+3^{a+UX}\mu,\qquad m_2=-C V^{X+7}\pmod E,\qquad m_3=-1\pmod3. \tag{1}
$$

### Transfer, helpers, loops

The padded transfer formula is
$$
 T(y)=C+S(y-C),\qquad S=3\cdot 2^{-s}P_T,\qquad [S]_2=1,\quad [S]_3=-1 .
$$
Use unpadded multiplications by $G_A=5\cdot3^k$ and $G_B=3^k/2$ for the A and B
helpers. Their factors at 3 are both $-1$. The three loop centers are
$$
 o_H=C+(D^{1-k}-1)C/S,\qquad o_A=C/G_A,\qquad o_B=C/G_B .
$$
They have respective residues $1,3,2\bmod4$ and all are $2\bmod3$. Indeed
$C\equiv1\bmod4$ by oddness of $k$, and the correction to $C$ in $o_H$ has
2-order $s-2(k-1)=4$. At 3 the only unit term of $o_H$ is $D^{1-k}C/S$, with
residue $-1$ by the slope choice. Notice
$$
 D^{k-1}T(o_H)=C,\qquad G_A o_A=G_B o_B=C. \tag{2}
$$

Use the padded loop formulas $o_i+S_i(y-o_i)$ with the following slopes and
factors. All free multipliers are positive integer units at 2 and 3.

| loop | $S_i$ | $[S_i]_2$ | $[S_i]_3$ |
|---|---|---|---|
| H | $3^{-4U}2^{sU}P_H$ | $V^{-3}$ | 1 |
| $i=A,B$ | $3^{-b_i}2^{W_i}P_i$ | $V^{K_i}$ | 1 |

### Reading the digit and entering a loop

From (1) take $k$ normalizations. The result $y_0=y/D^k$ has
$$
 y_0\equiv1\pmod3,\qquad y_0\equiv X+7\pmod {16}.
$$
In fact the original 3-order is $k$, and modulo $E$ we have
$$
 y\equiv C(1-V^{X+7})\equiv-C\cdot 2^{2k}(X+7).
$$
Division by $D^k$ gives the claim since $I\equiv1\pmod E$. This also verifies
the available factors for all $k$ normalizations.

For residues $0,2,3$ of $X$ modulo four the scalar now selects the required H or
B entry. For A, $X\equiv1\bmod16$ gives $y_0\equiv8\bmod16$. It takes the A
helper. The result $G_Ay_0$ has 2-order 3 and 3-order $k$, hence **one
normalization** lands in the enter-A cell $(2,0)$. The same helper will have a
different destination after an A subtraction.

At any of the four entries the scalar is $Qy$ in terms of the original
decision-point integer, with $Q=D^{-k}$ except on A where $Q=G_A D^{-k-1}$. For
row argument $z$ use the padded formula
$$
 o_i+(F/Q)z-F C. \tag{3}
$$
Thus $F$ multiplies the original displacement in (1). Choose it separately for
the four entries by this table, with a fresh unit $P$ in each row.

| destination | $F$ | $[F]_2$ | $[F]_3$ |
|---|---|---|---|
| H, $b=0,2L$ | $3^{Ub-a}2^{h_H} P$ | $3^{1-k}V^b$ | $-1$ |
| A | $3^{\delta_A-a}2^{h_A} P$ | $V^{c_A-K_A}/[G_A]_2$ | $-1$ |
| B | $3^{\delta_B-a}2^{h_B} P$ | $V^{c_B-K_B}/[G_B]_2$ | $1$ |

After $N$ normalizations, the working exponent is $U(X+b)$ or $UX+\delta_i$,
scratch is $h_i$, and the marker $m_3$ is $1,1,-1$ for H, A, B respectively.
This starts the indicated loop. Positive working exponent and scratch at least 2
mean that the center alone determines the cell.

## Returning to the decision point

Each subtraction up to the last is followed by $N$ normalizations. This
implements the indicated unpadded loop formula, keeping both exponents large
enough for the same cell until the last subtraction.

### H

At exhaustion $x=0$ and $v=h_H+sUX'$. The marker $m_3=1$ cancels the residue 2
of $o_H$, so we are in $(1,0)$. Take the transfer row followed by $N-(k-1)$
normalizations. By (2) the center is now $C$, the working exponent is $k$, and
scratch is
$$
 h_H+sUX'-s+2(k-1)=s(a+UX'-k).
$$
Each further transfer, followed by all $N$ normalizations, raises the working
exponent by 1 and decreases scratch by $s$. Until scratch is zero the cell is
$(1,0)$, since $C\equiv1\bmod4$ and the working exponent is positive. Thus
$a+UX'-k$ more turns give precisely the exponents in (1). This number is even.
The initial transfer at exhaustion had effective multiplier $D^{k-1}S$, with
factors $3^{k-1},-1$. Hence the final markers are
$$
 m_2=-C V^{X+7}3^{1-k}V^b V^{-3X'}3^{k-1}=-C V^{X'+7},\qquad
 m_3=1\cdot(-1)^{1+a+UX'-k}=-1.
$$

### A and B

Following the last subtraction take $N-d$ normalizations. The expression is
$$
 D^d o_i+2^{h_i+W_i n+2d} I^{-d}\nu
$$
for the current data unit $\nu$ before the $D^d$ factor. Its data term has
working exponent zero and residue $m_3$, unchanged by $D^d$.

If $d=0$ this is the A signal. The center $o_A$ and data put it in $(3,0)$, the
reset.

For $d>0$ it lies in $(0,1)$ on A or $(0,2)$ on B. Multiply by $G_i$ and
normalize $d$ times. By (2) this gives center $C$, working exponent $k-d>0$, and
scratch
$$
 h_i+W_i n-w_i=s(a+UX'-k+d). \tag{4}
$$
Indeed $X'=X+c_i+K_i(n-1)$ and $d=b_i n-UX-\delta_i$.

Take $a+UX'-k+d$ transfers with full normalization, as for H. Until the last
return the cell is again $(1,0)$. This gives (1) at $X'$. The extra $D^d$ and
$D^{-d}$ cancel in the factors, so
$$
 m_2=-C V^{X+7}\frac{V^{c_i-K_i}}{[G_i]_2}V^{nK_i}[G_i]_2=-C V^{X'+7}.
$$
At 3 the incoming loop marker is 1 on A, $-1$ on B. The helper multiplies it by
$-1$. The remaining transfers multiply it by $(-1)^d$, which is 1 on A and $-1$
on B. The result is $-1$ in either case.

All normalization counts used here describe actual successive rows. At the
claimed end of each string the displayed expression is integral at 2 and 3. At
any earlier point each remaining $D$ factor contributes 2 to the 2-order and 1
to the 3-order. Thus the normalization cell is forced until that end. The next
stated cell is then forced as well, including the possibility that the new
decision point itself starts with normalizations.

## Integer coefficients, positivity, and the reduction

The choices can be made in the following order. First fix all exponents, $D$ and
the two helpers. Choose $N$ larger than $k$ and both possible maximum depths,
and large enough for $12^N$ to clear the 2- and 3-parts of the denominators in
the padded slopes and intercepts. This bound can be computed before choosing the
units. In fact the centers are integral at both primes, and the only expressions
needed in addition to the prescribed slopes are $F/Q$ and $F C$ in (3), whose
orders are already known.

Take all free slope multipliers $P_T,P_i$ and the four entry multipliers
arbitrarily large in their prescribed CRT classes and divisible by
$5 I^{N+k+1}$. This is coprime to 6. It clears every remaining slope
denominator, including the factor 5 and extra powers of $I$ from $1/Q$ in the A
entry. Make every padded slope greater than 1. Now every center and padded
intercept is a fixed rational multiple of $C$. Choose $C$ in its prescribed
classes, also divisible by a sufficiently large factor coprime to 6 to clear any
remaining denominators. This gives integral centers and padded coefficients. The
unpadded normalization and helpers have slopes greater than 1 and are integral
on their assigned residues.

For the nonreset raw rows write $g(y)=u y+v$. Choose $J\equiv2\bmod12$ large
enough that every such formula has $g(y)>y$ for $y>J$, possible since $u>1$. The
reset $(3,0)$ is $y\equiv3\bmod12$. Define
$$
 f(z)=\begin{cases}
 1&z\equiv1\pmod{12},\\
 g(z+J)-J&\text{otherwise}.
 \end{cases}
$$
This is a total map of positive integers with the required strict growth on the
eleven nonreset residues.

Given an initial program integer $X$, choose a positive integer $\mu$ by CRT
satisfying (1), large enough that $C+3^{a+UX}\mu-J>1$. This is a computable
starting input for $f$. Each simulated instruction takes a finite positive
number of raw steps. The preceding induction gives a visit to the reset exactly
when the simulated program halts. All other simulated orbits strictly increase
forever. Reaching 1 is computably enumerable by iteration, and every positive
input either reaches 1 or tends to infinity. This proves the theorem.

The modulus of this particular function is minimal. Its constant branch occurs
on exactly one class modulo 12. A class containing infinitely many of those
inputs must itself have constant formula 1, so any residue-affine presentation
of the same function has modulus divisible by 12. Replacing that constant by the
identity preserves the divergence set and leaves exactly one class of slope one.
The same argument gives least modulus 12 for that variant.

## Output before the reset

The
[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/_index|extra prime used at 14]]
works here too. For the universal source with paired input $i$, start at an
ordinary decision point. In addition to (1), choose $\mu\equiv p^i\bmod p^{i+1}$
for a fixed prime $p>3$ dividing no numerator or denominator of a nonreset
slope. This fits the two marker conditions by CRT. This encoding is separate
from the exact-power inputs.

Follow the affine rules along the orbit, starting a second coordinate at the
decision center $C$ and applying the same rows as the actual orbit. Its
displacement from the actual value is multiplied by a $p$-unit at every step.
The projection takes $C$ to $QC$, then (3) and normalization give $o_i$.
Equations (2) give the return to $C$ on each ordinary path, including
cancellation of the depth padding in the helper step. At the terminal A
subtraction the depth is zero, so the second coordinate is $o_A$. If $z$ is the
positive stopped state, then $v_p(z+J-o_A)=i$.

As at 14, restore $z$ by adding one to the nonnegative output and run the
interpreter on $i$ for at most $z$ counter instructions. Strict growth until
stopping bounds the required time, since each instruction takes at least one
scalar step. Return zero on timeout or a nonpositive valuation argument. This
decoder is total. Undefined instances run forever.

The
[[theory/models_computation/L14001_small_universal_maps/evidence/_index|short examples]]
check the rotation and the scalar rows separately.

## A fixed translate of powers of 3 suffices

For any prescribed computably enumerable set $S_0$ one can choose a map
and fixed integers $A_0,B_0,D_0,E_0$, the last three positive, with
$$
 z_j=A_0+3^{B_0+D_0 4^{E_0j}}>1,\qquad
 z_j\text{ reaches }1\quad\Longleftrightarrow\quad v_7(j)\in S_0\qquad(j\ge1). \tag{5}
$$
In particular take $S_0$ computably enumerable complete and $j=7^i$. For this
one map even the restriction of the decision problem to a fixed translate of
powers of 3 is undecidable.

This section changes some constants of the main table. Use register prime 7 for
the unary input counter of the virtual program. Prepend instructions clearing
the other work counters and run a machine for $S_0$. The initial test pass
starts with a positive first counter and requests A. Its initial word $q$ at
slot 1 is fixed independently of that counter. The grid padding $10G$ is coprime
to every register prime, including 7. Start the virtual register with
$10G\,2^r j$. The extraneous factors at other work primes are erased by the
initial instructions. Then the initial budget $100GTK$ times twice the register
is $E_0j$ for a fixed $E_0$, so that
$$
 X_j=q+M4^{E_0j}.
$$
The padding exponent $r$ can be made arbitrarily large after choosing the map.
It changes no instruction or grid constant.

For this variant **exchange columns 1 and 2** in the row table. Choose
$$
 C/3^k\equiv-1\pmod3,\qquad
 C/3^k\equiv-3^{a-k+Uq}V^{-q-7}\pmod E.
$$
All slopes and their factor specifications stay the same. The first change
negates every center residue modulo 3. Take $m_3=1$ instead of $-1$ in (1).
Every subsequent marker at 3 is likewise negated, giving exactly the indicated
exchange of columns, including on the return to (1). Column zero and the reset
are unchanged.

Since $a-k$ and $U$ are even, the new $C/3^k$ is still $-1\bmod4$, so the
centers modulo 4 are unchanged. Now $y_0\equiv -(C/3^k)(X+7)\bmod16$. The
multiplier is 1 modulo 4, and any odd multiplier preserves 8 modulo 16. This
gives the identical routing.

Choose $r$ large enough that $X_j\equiv q\bmod E$ for every $j\ge1$. Then
$3^{a+UX_j}\equiv3^{a+Uq}\bmod E$, since the order of a unit divides
$\varphi(E)$. By the new choice of $C$ **the integer $\mu=1$ satisfies both
conditions** of (1) on every such start. Enlarge $r$ once more if needed to put
the smallest input above 1 after translation. This proves (5) with
$$
 A_0=C-J,\qquad B_0=a+Uq,\qquad D_0=UM .
$$

### Why dropping either prime cannot preserve the full decision set

For $S_0$ complete, both answers occur for arbitrarily large $j$. Apply the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/separation|separation theorem at an absent prime]].

* Vary $\mu$ in (1) over large positive integers congruent to 1 modulo $3E$. For
  each $j$ this gives an interchangeable tail of step $E\cdot3^{a+UX_j+1}$. All
  these tails have the same residue modulo $E$ and approach $C-J$ at 3. This
  forces 3 in the modulus.
* The first A is ordinary and its output is even, so it is followed by H. At H
  exhaustion the translated scalar is $o_H-J+2^{v_j}\nu_j$ with $v_j\to\infty$.
  The rational unit $\nu_j$ can be changed to any sufficiently large positive
  integer with the same residues modulo $E$ and 3 while preserving both markers.
  The resulting tails have step $3E\cdot2^{v_j}$, have common residue $-J\bmod3$
  by the H exit, and approach $o_H-J$ at 2. This forces 2.

Thus any residue-affine map realizing the same full set or its complement on the
same inputs by either question needs modulus divisible by 6. In particular a
prime power cannot suffice for these specific sets. This argument does not rule
out modulus 6 for the sets, or a different input encoding for other maps.

The same divisibility conclusion applies to the main table with the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset12/powers|exact-power translation]].
Use the same $X_j$ with large $r$ but keep the original columns. The marker
conditions then specify a single unit class modulo $3E$ for all $j$, since $X_j$
is constant modulo $E$ and the powers of 3 modulo $E$ have period dividing $E$.
Vary the marker within this class in the first family. The common residue modulo
$E$ persists. The second family uses the same H exit in column zero. This
argument concerns the full sets even though the exact powers themselves are
sparse.
