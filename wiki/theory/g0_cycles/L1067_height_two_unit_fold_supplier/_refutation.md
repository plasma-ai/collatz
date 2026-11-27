---
name: theory/g0_cycles/L1067_height_two_unit_fold_supplier/_refutation
desc: "Exact unit crossings, their cyclotomic-factor meaning, and a complete counterexample to bounded signed dyadic folding."
tags: []
sources: []
created: 2026-10-24T20:23:41Z
updated: 2026-10-24T20:23:41Z
---

# theory/g0_cycles/L1067_height_two_unit_fold_supplier/_refutation

***

## The crossing identity and its exact exceptional branch

Write $X=2^a$, $Y=3^t$, $D=X-Y$, $M=X+Y$, so the full
conductor is $\Delta=DM$. Put $V_i=\sum_{j<i}v_j$ and

$$
r_b=\sum_{i<t}3^{t-1-i}2^{V_i+d_b(i)}.
$$

The two literal halves have exponent totals $a+1$ and $a-1$.
Their closure equations give

$$
2Xx_t=Yx_0+r_0,\qquad
Xx_0=2Yx_t+2r_1,\qquad
z_0:=x_0-2x_t=\frac{2r_1-r_0}{M}.
$$

For $0\le i<t$ define
$z_i=2^{d_0(i)}x_i-2^{1+d_1(i)}x_{t+i}$, and define
$z_t=-z_0$. Direct substitution, including the two final-letter
corrections, gives

$$
2^{v_i}z_{i+1}=3z_i+2^{d_0(i)}-2^{1+d_1(i)}. \tag{1}
$$

Every cycle value is an odd rational with odd denominator. No $z_i$
vanishes: equal powers of two multiplying two such values must have
equal exponents. Equality of the values would then force period $t$
under the deterministic odd-step map, contrary to the unequal half
totals. Consequently there is a strict sign crossing.

At a positive-to-negative crossing put
$h=1+d_1(i)-d_0(i)$ and $R=x_i-2^h x_{t+i}$. Equation (1)
forces $h\in\{1,2,3\}$ and

$$
0<3R<2^h-1. \tag{2}
$$

For $h\le2$ this is already a nonzero full-conductor certificate
below one. For $h=3$, the candidate

$$
C=(R-1)/2
$$

satisfies $-1/2<C<2/3$. If $R\ne1$, then $C\ne0$ and $C$
would be an integer on an integer orbit, since $R$ would be odd.
Its numerator is integral over the original $\Delta$: both the
numerator of $R$ and $\Delta$ are odd. Thus this alternative also
consumes full divisibility. At a negative-to-positive crossing the
only possible relative exponent is $h=-1$; the reversed residual
$R=x_{t+i}-2x_i$ satisfies $0<3R<1$.

The remaining exception is exact, not a missing estimate:

$$
R=1\text{ at one crossing}
\quad\Longleftrightarrow\quad
M\mid\rho(w). \tag{3}
$$

To prove the forward implication, the unit crossing makes $z_i=1$.
Propagation by (1) makes each subsequent $z_j$ dyadic. Every $z_j$
also has odd denominator, so each is integral; the antiperiodic
endpoint extends this to all indices. Conversely,

$$
\rho(w)=Yr_0+2Xr_1,
\qquad
\rho(w)\equiv Y(r_0-2r_1)\pmod M.
$$

Since $\gcd(Y,M)=1$, $M\mid\rho(w)$ is equivalent to
$z_0\in\mathbb Z$. Propagation again makes all $z_i$ integral.
At a crossing the normalized residual is then an integer: it is both
dyadic and of odd denominator. A negative-to-positive crossing, or a
positive-to-negative crossing with $h\le2$, is impossible by (2).
Thus $z_0>0$, exactly one positive-to-negative crossing occurs, and
there $h=3$ and $R$ is an odd integer in $(0,7/3)$, hence $R=1$.
This proves (3). In particular the reduced denominator then divides
$D$. The argument gives no nondivisibility statement for $D$.

The forced local continuation does not remove this exception. For odd
integer inputs, $x_i=8x_{t+i}+1$ forces $e_i=2$, then

$$
x_{i+1}-2^{e_{t+i}+1}x_{t+i+1}=-1.
$$

For the two arcs $U,V$ of length $t$ starting at these phases, their
totals are $a+3,a-3$, and the same unit equation is equivalent to
$8\rho(V)-\rho(U)=X+Y$. These identities hold on the rational
counterexamples as well; they do not reconstruct a shorter word.

## A unit witness with an actual local repair

For the mechanical base $(1,2,2,1,2,2,1,2,2)$ take

$$
d_0=(0,2,1,0,1,0,0,0,1,0),\qquad
d_1=(0,2,1,2,2,1,0,0,0,0).
$$

The literal word is

$$
w=(3,1,1,2,1,2,1,3,2,3,1,3,1,1,1,1,2,1).
$$

Here $D=13085$, $M=52451$, $\Delta=686321335$, and every
rotation exceeds one. The comparison sequence is
$(3,4,2,1,-2,-3,-3,-5,-4,-3)$, so $x_3-8x_{12}=1$.
The proposed universal nonvanishing of $(R-1)/2$ is false.

This particular unit exception does fold. The word

$$
u=(1,2,1,1,3,2,1,1,3)
$$

has length 9 and total 15, with cycle start
$9923/2617=x_9-2$. The repeated word $u^2$ has exactly the
original full conductor and that same start. An integral input would
therefore give an integral target; the target's exact numerator rotation
identities then give positive odd integer states and the stated
valuations. Removing its literal repetition decreases the period.
This is a valid fixed-word correction, not a uniform fold theorem.

## Counterexample to the stated fold

The following length-23 base and two endpoint-zero height-two patterns
define the counterexample without a search input:

$$
\begin{aligned}
v={}&(1,2,1,2,2,1,1,1,2,1,2,2,2,2,2,1,2,1,2,2,1,2,2),\\
d_0={}&(0,1,0,0,0,1,1,1,1,0,1,0,0,0,0,0,1,0,0,1,1,1,0,0),\\
d_1={}&(0,1,1,2,2,1,1,1,1,2,2,1,1,1,1,1,1,2,2,1,0,0,0,0).
\end{aligned}
$$

Its parameters and minimum are

$$
\begin{aligned}
(t,a)&=(23,37),\\
D&=43295774645,\qquad M=231582132299,\\
\Delta&=10026527811826079758855,\\
\min_jx_j&=255759507371/43295774645>5.
\end{aligned}
$$

Its sole crossing is at $i=9$, with $h=3$ and $R=1$. All
$z_i$ are integers, all reduced cycle denominators equal $D$, and
all letters are positive. The word is primitive: $\gcd(t,a)=1$
forces any proper period of a word with totals $(2t,2a)$ to be
$t$, but its two half totals differ. The evidence entry point
reconstructs these facts directly from the displayed arrays.

To exclude every proposed target, write $x_j=p_j/D$, where
$p_j=\rho_j/M$ is an odd integer. Any positive word $u$ of
length $t$ and total $a$ has odd numerator $N=\rho(u)$ with

$$
3^t-2^t\ \le N\ \le
3^{t-1}+2^{a-t+1}(3^{t-1}-2^{t-1}). \tag{4}
$$

Indeed its prefix sum $E_i$ satisfies
$i\le E_i\le a-t+i$ for $i\ge1$. Substitution in the
numerator sum proves (4), with equality at the two words putting all
extra exponent in the last or first letter, respectively.

If the proposed affine equality holds, then

$$
N\equiv \sigma2^kp_j\pmod D.
$$

For this witness the distinct residues from all $j$, both signs and
$0\le k\le3$ number 260. The exact interval in (4) is

$$
94134790219\ \le N\ \le1028188503373849.
$$

There are exactly 3,086,958 odd integers in these residue classes and
this interval. For each, apply the integer recurrence

$$
n_{r+1}=(3n_r+D)/2^{\nu_2(3n_r+D)},\qquad n_0=N,
$$

for exactly 23 steps, recording the valuation sum. None returns to $N$
with sum 37. This checks every possible target in the statement: any
literal positive target has deterministic valuations and must appear in
this list. The finite check is supplied as re-runnable evidence; there
is no bound imposed on $b$ beyond the necessary numerator interval.

## Scope and controls

The counterexample refutes a rational-word supplier intended to justify
an integer-preserving fold. It is not an integer counterexample to L526.
It does not rule out conditional integer-only divisions, different
coefficients or totals, or non-affine word reconstruction. Even within
this family, a successful affine map must be shown to realize a literal
word; an integral comparison sequence alone does not do so.

The $3x-1$ cycles through 5 and 17 and the negative $3x+1$ cycles
through $-1,-5,-17$ have negative conductor and fail $X>Y$.
The $5x+1$ cycles through 13 and 17 use a different multiplier;
equations (1) and (2) use 3. Repeating those controls twice gives equal
half totals, contrary to the literal $a+1,a-1$ construction. The
evidence checks their actual integral cycles, without excluding them.

The precise remaining link is a uniform, literal reconstruction after
the plus factor cancels, or a separate nonzero certificate using the
remaining minus factor. The fixed bound on dyadic scale is insufficient.
No unrestricted height estimate or well-founded integer-only operation
is supplied here.
