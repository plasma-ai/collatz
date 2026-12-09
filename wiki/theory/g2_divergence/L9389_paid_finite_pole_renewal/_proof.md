---
name: theory/g2_divergence/L9389_paid_finite_pole_renewal/_proof
title: "Paid finite pole renewal — proof"
desc: "Exact affine word formulas, binary cylinders, closed insertion runs, and a complete ordinary paid witness."
tags: []
sources: []
created: 2026-10-28T06:45:00Z
updated: 2026-12-09T08:21:53Z
---

# Paid finite pole renewal — proof

***

Use shifted values $X=x+1$, $Y=y+1$. Their individual updates are
$X'=3X/2$ on an odd branch and $X'=(X+1)/2$ on an even branch.
For a word $e_0\cdots e_{h-1}$, let $a_i$ count its first $i$ ones
and put $C_0=0$,

$$
C_{i+1}=3^{e_i}C_i+(1-e_i)2^i.
$$

Then

$$
X_h=\frac{3^{a_h}X_0+C_h}{2^h}.                         \tag{1}
$$

Every parity word of length $h$ has one residue for $x$ modulo $2^h$:
inductively, the two lifts of a length-$i$ residue differ at time $i$
by an odd integer, so precisely one has the prescribed next parity.
Equivalently its shifted residue is
$X_0=-C_h3^{-a_h}\pmod{2^h}$. At $P_3(s)$, $X_0=27s$ and
$Y_0=7s$. Both multipliers are odd units, so the input and output
word cylinders each specify a unique residue for $s$. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

## The two word identities

For the first word pair, the two residue calculations agree at
$s=883\pmod{2048}$. Applying (1) to each word gives

$$
P_3(s)\longmapsto P_3\left(\frac{243s+471}{2048}\right).
$$

The full coefficient trace, with $q=3^J$ and $E=qY-7X$, is

$$
\begin{aligned}
&(3,0),(3,10),(3,15),(2,4),(2,3),(1,-2),\\
&(1,-3),(0,-5),(1,-6),(1,-9),(2,-9),(3,0).
\end{aligned}
$$

This also displays the required level reset. At $s=883$ the values
are $(23840,6180)$, returning to $(2834,734)$ with $s'=105$.

For the second word pair, the two residues agree at
$s=2039249\pmod{2097152}$. The counts are $a_x=14$, $a_y=12$ and
the carries in (1) are

$$
C_x=125613261,\qquad C_y=3618489,\qquad 243C_y=7C_x.
$$

Thus the final values obey $243Y'=7X'$ and

$$
P_3(s)\longmapsto
P_5\left(\frac{531441s+516927}{2097152}\right).          \tag{2}
$$

The level reaches zero in the interior. Its source multiplier is
$3^{14}/2^{21}=4782969/2097152>1$.

Inspecting the two displayed output words at each insertion gives
remaining odd-run lengths at most 3 and 4 respectively. Each such run
terminates at a zero inside its word, so this is independent of the
next word. Both words start with a common zero and end with an output
zero. The exact residue argument extends these facts from one replay
to every positive integer on the stated cylinder.

## One proper original payment before descent

For any positive integer $s_0$, fix

$$
n=8s_0-1,\qquad m=7s_0-1<n.
$$

Three odd steps take $n$ to $27s_0-1$, so comparing
$x_t=T^{t+3}(n)$ and $y_t=T^t(m)$ starts at $P_3(s_0)$.
Common odd steps replace an even pole parameter $s$ by $3s/2$.
Choose $s_0=16u$, where $u=1009025$ is odd. After four common odds
the parameter is $81u=81731025$, which is in the cylinder of (2).
The initial pair is therefore exactly

$$
(n,m)=(129155199,113010799).
$$

Equation (2) gives the claimed return at comparison clock 25, source
clock 28, with parameter $20711526$.

The smallest homogeneous multiplier over all prefixes of the 21-step
input word is $9/128$. All shifted carries are nonnegative. Relative
to $n+1$, the shifted input throughout that bridge is consequently
at least

$$
\frac{27}{8}\left(\frac32\right)^4\frac9{128}(n+1)
=\frac{19683}{16384}(n+1)>n+1.
$$

The initial seven original input steps are odd and increasing. Thus
no original descent occurs through source clock 28. Exact replay gives
minimum post-shift input value $155161243$ over this prefix; the first
original descent is at clock 129.

The shared
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|finite evidence replays this same ordinary pair to a repeated joint state]].
It checks every insertion in the full preperiod and cycle. The cycle
starts at comparison clock 318 and has length two; the largest
insertion depth is four. The output's complete preperiod and cycle
never contain $n$. This proves both the all-future guard for this
particular pair and the non-ancestor assertion. Both components enter
the positive $1,2$ cycle. Replay requires only integer arithmetic,
with the exact starts and word witnesses retained in the evidence.

## Limits of the construction

The first map returns its least witness to $105$, outside its next
required residue $883\pmod{2048}$. Repeating its input word forever
would force the unique 2-adic periodic parameter
$s=471/1805$, which is not an ordinary integer.

The second word is not a return word at level five. Starting with
$q=243,E=0$, its first three branches give $E=118,177,85$; the
fourth proposed common-zero step is impossible because $E$ is odd.
These exact failures rule out naive repetition, not a new bridge
chosen from the actual current integer parameter.
