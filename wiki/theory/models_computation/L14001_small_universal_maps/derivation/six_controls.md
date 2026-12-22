---
name: theory/models_computation/L14001_small_universal_maps/derivation/six_controls
title: Six controls for divergence modulo 18
desc: |
  Keeping an extra factor of five lets one loop both reload and
  consume. The first visit to 131 modulo 162 recovers the output.
tags: []
sources: []
created: 2026-12-16T01:05:19Z
updated: 2026-12-16T01:05:19Z
---

# Six controls for divergence modulo 18

***

**One extra factor of five saves a control.** When a reload runs
out of fives, its last division already does the first consumption.
The same loop handles the later consumptions. This leaves enough
rows for separate exits from the division and halving loops.

## Program and constants

For a self-contained construction, use just Section 1 of the
[[theory/models_computation/L14001_small_universal_maps/derivation/six_cycle|two-action program]].
Keep its guard encoding $(\ell_1,\ell_2)=(540n+10,2)$, entry
$i_0=2S$, terminal BB, and constants $M,\delta,C_*=C$. We will use
these facts from the program.

* A request on an empty counter performs the other action.
  Actual A adds $(-1,2)$ and goes to $j$. Actual B adds $(1,-1)$
  and goes to $j+\delta$. Both counters are positive before a
  successful request. On failure the other counter is 11 modulo 30.
* At address $i$, $j=C_*\bmod(M+i)$. Only stop has $j=0$.
  Otherwise $\ell_1+j$ is even for request A and odd for B,
  and $M+i-j\ge13$. Both $i,j$ are multiples of 15 and
  $M\equiv13\bmod15$.
* At stop $M+i\equiv13\bmod18$ and the counters are
  $(540n'+12,0)$ for the final register $n'$.

The [[research/models_computation/compact_guard_program|3,722-instruction example]]
uses different pass words and constants. It satisfies the same tests
with a different terminal pair. The following arithmetic covers both.

Set $p=11,q=31$ and define
$$
\begin{aligned}
 R&=81^{C_*}5^M, & N&=p5^\delta R,\\
 \eta&=(3N-109)/(8q^3), & \Delta&=(3N-16)/q,\\
 \alpha&=p^2 5^\delta\eta, & \beta&=q^3\eta, & W&=q^2N\eta,\\
 I&=20736\alpha, & g&=5\Delta, & k&=g+1092,\\
 a&=k+899, & b&=k-1084+35N,\\
 B&=8(18^g-18^{15}), & e&=-(40\cdot2^{899}+61)/9.
\end{aligned}
$$
Here $N$ is fixed and $n$ varies. The program congruence gives
$N\equiv19897\bmod31^3$, so $3N\equiv109\bmod31^3$.
Also $N\equiv7\bmod16$ since $M+\delta\equiv1\bmod4$.
Hence $\eta,\Delta$ are positive integers. As $N$ is odd and
divisible by 3, modulo six we have $N\equiv3$, $\Delta\equiv5$,
$k\equiv1$ and $a\equiv b\equiv0$. The transfer identities are
$$
 W/\alpha=Rq^2/p,\qquad W/\beta=N/q,\qquad
 (\beta+2)g=15(W+2).
$$
The last follows by inserting $\beta=(3N-109)/8$ and $W=N\beta/q$.

## The map

At control $s$ encode two counters and a marker exponent by
$S_s(X,Y,t)=o_s+K_s2^X3^Y161^t$. The last two columns below give the
loop residue and the change in $(X,Y)$ at that row.

| $s$ | $o_s$ | $K_s$ | $o_s\bmod18$ | Loop change |
|---|---|---|---|---|
| H | $e-18^{680}B$ | $3^{8\alpha}$ | 15 | $(-2025,6480\alpha)$ |
| J | $8(1-18^g)$ | $3^{\beta+1}$ | 8 | $(-1705,1705W)$ |
| D | $-40$ | $9$ | 14 | $(-2,\alpha)$ |
| C | $-15$ | $64$ | 3 | $(25,-I)$ |
| E | $2^k e$ | $2^a$ | 12 | $(1,-\alpha)$ |
| U | $8\cdot2^k(1-18^{15})$ | $3\cdot2^b$ | 16 | $(1,-\beta)$ |

For a positive integer $z$ take $r=z\bmod18$. Four rows are
$$
\begin{aligned}
 f_0(z)&=z/18, & f_4(z)&=9^a(9z+61\cdot2^k),\\
 f_5(z)&=2^{k+1}(2^{899}z-61), &
 f_9(z)&=2^k(z+18^{1085}B).
\end{aligned}
$$
For the other fourteen rows take $s,d,u,v$ from the
[coefficient table](../evidence/assets/six_controls.csv) and set
$$
 f_r(z)=2^{I+u}3^{2I+v}161^{I+[r=15]}(z-o_s)+18^I o_d.
$$
The table writes row 9 with offsets $o_{\rm 0}=0$ and
$o_{\rm B}=2^k B$. The residue alone selects the rule.

**Whole classes.** Direct reduction gives $e\equiv15\bmod18$
and the listed offsets. We have $N>10^6$, $\beta<N<\alpha$
since $\delta\ge60$, $g<N/2$, $a<N$ and $b<36N$. All six offsets
are negative and smaller than $18^{2N}$ in magnitude. In each of
the fourteen rows $u>-I$ and $v\ge-I$. The slope is therefore an
integer multiple of 18. Even after division by $18^I$ the slope is
at least $(161/6)^I>18^I>1+|o_d|$. Since $z-o_s\ge z+1$, the image
strictly exceeds $z$. On row 4 the input is even, on row 5
$2^{899}z\equiv61\bmod9$, and on row 9 the input is divisible by 9.
Thus these rows also give multiples of 18. Their slopes exceed one
and they increase their least positive inputs. As the only division
row has slope $1/18$, any affine modulus must be divisible by 18
by considering its multiples.

## Reading a request

At address $i$ put $Z=p^{\ell_1}q^{\ell_2}$ and start with
$V=5RZ5^i$. Enter H in reload mode. Thus the seed is
$$
 z_0(n)=S_H(5R\,11^{540n+10}31^2 5^{i_0}-405,\ 1296\alpha,\ I).
$$
It is positive by the offset bound. During lookup write
$V=Z16^u5^{v+1}81^w$ with $u+v=M+i$. A reload exchanges the $v$
available fives for sixteens. A consumption sends $V$ to $5V/1296$,
using one 16 and one 81. If an 81 remains, reload first when the
result is odd, otherwise consume directly.

**One subtraction loop.** H starts at $(V-405,1296\alpha)$ for
reload or $(V,0)$ for direct consumption. Subtracting 2025 preserves
$Y=16\alpha(V-X)/5$. While reloading, $w>0$. If $v>0$ then
$2025=25\cdot81$ divides $V$, so the shifted loop ends formally at
$X=-405$. The return via row 9 below gives $16V/5$ and reloads.
If $v=0$ then $V\equiv405\bmod2025$ since $p,q,16,81$ are 1 modulo
5. The loop reaches zero exactly. Direct consumption also reaches
zero because it follows a consumption and so has $v>0$ and $w>0$.
In either exact case $5\cdot1296\mid V$. Row 6 sends $(0,Y)$ to C,
which adds 25 per $I$ removed and returns
$$
 25Y/I=5V/1296.
$$

One full supply of sixteens lasts $M+i$ consumptions. There are
$C_*$ consumptions, so for $j>0$ the last result is
$V=Z16^{M+i-j}5^{j+1}$. This is even and equals
$(-1)^{\ell_1+j+1}$ modulo 3. With an 81 left the result is instead
divisible by 3. At $Y=0$ the even marker in C gives residue
$-15+64\cdot2^X\bmod18$. Substitution gives the following exits.

| $X\bmod6$ | Row | Destination and starting counters |
|---|---|---|
| 0 | 13 | H at $(X,0)$ |
| 3 | 11 | H at $(X-405,1296\alpha)$ |
| 2 | 7 | J for A at $(X,0)$ |
| 4 | 1 | J for B at $(X-1100,1100W)$ |

When $j=0$ the last result is odd with no further reload. We treat
this separately below.

## Executing a request

The lower bound on $M+i-j$ makes the initial shift safe. A success
gives $1705=5pq\mid V$. On a failed A or B the remainders are 620
or 1100 respectively. Indeed $16^{15}\equiv5^{15}\equiv1\bmod341$
and the nonzero counter is 11 modulo 30. Thus $V/5$ reduces to
$16^{13}31^{11}\equiv124$ or $16^{13}11^{11}\equiv220\bmod341$.

J preserves $Y=W(V-X)$. Subtract 1705 until $X$ reaches or passes zero.

| Request | Outcome | Final $X$ | Actual action |
|---|---|---|---|
| A | succeeds | 0 | A |
| B | fails | 0 | A |
| A | fails | $-1085$ | B |
| B | succeeds | $-1100$ | B |

An exact exit takes row 17 to E and gives $WV/\alpha=Rq^2V/p$.
A negative exit takes row 9 to U and gives $WV/\beta=NV/q$.
The appropriate divisor is present in either case. After removing
all twos by halving, the results are
$$
 5R p^{\ell_1-1}q^{\ell_2+2}5^j,\qquad
 5R p^{\ell_1+1}q^{\ell_2-1}5^{j+\delta}.
$$
These are precisely the next instruction values.

## Checking the scalar transitions

For a table row other than 0 or 9, its last two columns satisfy
$2^u3^v=(K_d/K_s)2^{dx}3^{dy}$. Hence
$$
 f_r(S_s(X,Y,t))=18^m S_d(X+dx,Y+dy,t+c).
$$
Here $m=c=I$ except that row 15 adds one more to $t$, and rows
4 and 5 have $(m,c)=(a,0),(1,0)$ respectively. A nonzero destination
residue entails exactly $m$ divisions by 18. For H, J and D the
scale is an odd multiple of 9. Positive $X$ selects the loop and
zero adds 9 to the residue, giving exits 6, 17 and 5 respectively.

**The three exceptional returns.** For formal $X=-d<0$ after a
subtraction the image still contains its padding factor. After
$I-d$ divisions the integer is
$$
 z=3^{h_s+Y+2d}161^t+18^d o_s,\qquad h_H=8\alpha,\quad h_J=1+\beta.
$$
The first term is an odd multiple of 9, so this is the first visit
to a nonzero row. In H, $d=405$ and $Y=16\alpha V/5+1296\alpha$.
Using $o_H+18^{680}B=e$ and $a-1304=k-405$ gives
$$
 f_9(z)=18^{405}S_E(-1304,\ 16\alpha V/5+1304\alpha,\ t).
$$
The E transfer therefore finishes at $16V/5$.

In J take $m=1085$ for $d=1085$ and $m=1085+g$ for $d=1100$.
Then $Y=W(V+d)$ and
$$
 f_9(z)=18^m S_U(k-b-m,\ WV+\beta(b-k+m),\ t).
$$
For the offsets use $o_J+B=8(1-18^{15})$ and
$18^{15}o_J+B=18^g\,8(1-18^{15})$. Both net powers of two are $k$.
Equality of the powers of three reduces to
$\beta+Wd+2(d-m)=\beta(b-k+m)$. The first case uses
$1085W=35N\beta$. The difference between cases is
$15(W+2)=g(\beta+2)$. This gives the claimed U return.

**Transfers.** On the exceptional entries the net powers of two are
$k-405>0$ in E and $k-m\ge7$ in U. They only increase. In C, E and U,
positive $Y$ is an exact multiple of the corresponding decrement,
which exceeds one. Thus the loop residue persists to $Y=0$.
Since $161\equiv-1\bmod9$, final residues use just the marker parity.

* U has even marker and returns an even multiple of $R$, divisible
  by six. Since $6\mid b$, it takes row 10 to D.
* D halves an even value by accumulating $\alpha$ per two removed.
  Row 5 sends the result to E, which returns one unit per $\alpha$.
  All E outputs are divisible by three. Action results retain $R$
  during halving and a reload retains an 81. Since $6\mid a$, E
  takes row 4 to D if $X+t$ is even and row 2 to H if odd. The
  latter includes the reload shift.

Only the H subtraction flips marker parity. At H entry $t$ has the
parity of $X$. Initially the dividend is odd and we subtract 405.
C enters H with even marker and either an even dividend or an odd
dividend reduced by 405. From E the sum $X+t$ is odd before that
shift. H subtracts an odd number each time, so exact exit gives
even marker and the exceptional exit gives odd marker. The latter
returns an even value through E to H. All other E transfers have
even marker, so halving continues precisely until the first odd value.

Each transfer decreases one counter to zero. Exchanges use up fives,
consumptions use up factors of 81, and halving removes powers of two.
Thus every simulated step finishes.

## The halt progression

At stop $X=Z5^{M+i+1}\equiv11^{12}5^{14}\equiv25\bmod54$ since
the unit orders divide 18. With even $t$ we get
$$
 z=-15+64\cdot2^X161^t\equiv131\pmod{162}
$$
using $2^{54}\equiv1\bmod81$ and $161\equiv-1\bmod162$.
Every positive $z$ on this progression takes row 5. One division
later $w=2^a(z+40)/9+o_E$. Since $(z+40)/9\equiv1\bmod18$
and $6\mid a$, $w\equiv4\bmod18$. Substitution gives
$f_4(w)=18^a z$. After $a$ divisions the orbit returns to $z$.
Its least period is $a+3$ because only the start has residue 5.

Earlier visits to row 5 are exits from D with $Y>0$. After one
division they see row 12, so none can lie on the halt progression.
At the first visit recover
$$
 X=v_2(z+15)-6,\qquad n'=(v_{11}(X)-12)/540.
$$
Return $v_2(n')$, using zero on malformed inputs with a nonpositive
valuation argument or inexact division. Infinite runs have unbounded
H entries by the clock in the guarded program. The
[[theory/models_computation/L14001_small_universal_maps/_proof|general reductions]] now apply.
