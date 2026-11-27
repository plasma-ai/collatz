---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/guarded_walks
desc: "Guarded walks have join normal forms and bounded first overshoot, while their state-dependent height cap permits deep excursions."
tags: []
sources: []
created: 2026-10-27T09:30:02Z
updated: 2026-10-27T09:30:02Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/guarded_walks

***

Write $F_w(z)=(3^Pz+C_w)/2^M$. A finite legal walk of actual forward
and inverse edges always has normal form

\[
 n\xrightarrow{W}x_t\xleftarrow{V}z,\qquad\gamma=A_V/A_W.
\]

Maintain the actual incoming word $V$. An inverse edge prepends its
letter. A forward edge when $V$ is nonempty removes its first letter:
the forward map has a unique value at the current source, so this
cancels the edge by which that source was introduced. With empty $V$,
a forward edge extends $W$ and advances the original endpoint.
Induction proves the normal form with every guard and clock retained.
Arbitrary interleaving adds no new kind of arrival; following a
constructed head forward cancels it until its meeting point.

Suppose $A_t\geq1$ and an actual unit head has relative clock above
one. Reading it backward, stop at the first crossing. The last edge
must be inverse odd, so the selected source is a unit and

\[
 1<\gamma\leq3/2.
\]

Every earlier backward prefix has clock at most $A_t$. Dividing the
whole selected clock by the remaining suffix clock proves that each
nonempty forward prefix of the selected head has clock at least
$\gamma$. The whole head does too because $A_t\geq1$. When $A_t<1$
the empty head already gains. Smaller clock-one ties remain a separate
case. None of these observations supplies the first crossing.

On the 703 head into $1567$'s time-seven endpoint, the first crossing
is source 1055, length 73, count 48 and gain $3^{42}/2^{66}$; one more
inverse odd gives 703 and $3^{43}/2^{67}$. The analogous cut from
8191 gives source 6383, length 25, count 16. At original
1065252552699 and time 39, the gain-32 head starts at a nonunit, but
a direct literal check gives a unit cut from 853164306431, length 26,
count 17 and gain $8192/6561$. The unit statement is not applied to
that nonunit head without this extra check.

## Exact joint state and its limited scalar consequence

With fixed original $n$, an unreduced state can retain positive integers
$p,q$ and integer $d$ with

\[
 z=(qn+d)/p,\qquad\gamma=p/q.
\]

From $(1,1,0)$ the forward even and odd updates are $(2p,q,d)$ and
$(2p,3q,3d+p)$. The inverse even and odd updates are $(p,2q,2d)$ and
$(3p,2q,2d-p)$. Each intermediate must pass $p\mid qn+d$, positivity,
and its parity or inverse guard; inverse odd requires $z\equiv2\pmod3$.
For the unit construction each source is also prime to 3. Final affine
integrality cannot replace these checks: inverse odd from 1 gives
$1/3$, and a formal forward odd returns to 1, an integral composite
with an illegal intermediate.

The physical quantity is $B=\gamma z=n+d/q$. An inverse even leaves
it constant and an inverse odd decreases it by the previous
$\gamma/2$. This is the residual budget of L6030, not a new supplier.
The legal inverse word $01$ at 31 reaches 41 with
$(p,q,d)=(3,4,-1)$, $\gamma=3/4$ and $B=123/4<31$, while the needed
unit continuation is absent. The same scalar decrement exists for
five-map inverse odd. A decreasing $B$ alone cannot distinguish it.

If a local bridge at $F_a(y)=A_ay+B_a$ uses centers $c,d$ and local
clock $K$, then

\[
 m=d+(y-c_{\rm eff})/\gamma,
 \qquad c_{\rm eff}=(c-B_a)/A_a,\quad\gamma=K/A_a.
\]

Two successive affine bridges have output center
$c_4+(c_2-c_3)/\gamma_2$ and total clock $\gamma_1\gamma_2$.
These centers can be rational: actual inverse edges $1,0,1$ send
$29\to19\to38\to25$, with gain $9/8$ and effective output center
$-5/3$ relative to input anchor $-1$. Thus L6031's integer-center
height bound cannot simply be applied to a composition.

## A full-conductor deep calibration

The actual family

\[
 n=1567+2^7 3^{44}j,\quad x_7=8930+3^{50}j,\quad
 m=703+3\,2^{74}j,\qquad j\geq0,
\]

has original word $1111101$ and the 74-letter, 49-odd head from 703.
The binary source lifts retain both base words; their endpoint lifts
are both $3^{50}j$. Both sources retain their unit residues and
$m<n$ follows from the base case and $2^{67}<3^{43}$. Its full gain
is $3^{43}/2^{67}$ and its affine donor formula is

\[
 m=\frac{2^{67}n+3^{43}\,703-2^{67}\,1567}{3^{43}}.
\]

All 81 forward/inverse edges are replayed for $j=0,1,2,10$.
The largest base intermediate is 125252. L6033 proves that this is
also the smallest possible peak of any unit gain at the base endpoint.
The valid intermediate relation is $z\leq L_t/\gamma$, which allows
large states when $\gamma$ is small. It does not imply $z\leq L_t$.

## Exact search and the remaining stopping problem

For any cap $H$, enumerate the complete inverse graph of positive units
at most $H$, keeping exact clocks. First-hit paths suffice: any repeated
positive plus-map cycle attenuates its clock. Every missing boundary
edge is a cut, not evidence that its continuation is impossible.
Increasing $H$ is cofinal for every existing finite head; dovetailing
endpoint time and $H$ avoids waiting forever at a genuinely tight
endpoint. This is an exact semidecision procedure, not an existence
proof.

Without supplying a donor word, the search at $1567,t=7$ fails within
caps 16384,32768,65536 and finds 1055 at cap 131072. Its next unit odd
extension gives 703 and changes original source bit five. At $8191,t=0$
it finds 6383. At $31,t=55$ the tested caps through 262144 find none;
the separate complete-source certificate warrants the all-length
absence. At time 56 the empty donor is 23. On the minus-map cycle it
explicitly detects clock $9/8$ rather than applying positive-carry
attenuation. Five-map source 7 at time 12 has no gain in the tested
capped graphs; L6029 carries the separate complete finite control.

The missing implication is a three-specific lower forcing or stopping
estimate for a fixed minimum-completion source. It must retain $p/q$,
$d$, all conductors and the moving endpoint together. Neither scalar
budget decrease, normal form, bounded overshoot, finite candidate pools
nor cofinal search proves that some stage succeeds. That input remains
unknown, not refuted by the stated local obstructions.
