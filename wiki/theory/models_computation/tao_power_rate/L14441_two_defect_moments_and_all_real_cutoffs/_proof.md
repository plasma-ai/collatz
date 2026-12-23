---
name: theory/models_computation/tao_power_rate/L14441_two_defect_moments_and_all_real_cutoffs/_proof
desc: |
  Separate the changed doubling towers, sum the original
  defect on each row and take exact quadratic extrema between
  consecutive edits and between consecutive binary phases.
tags: []
sources: []
created: 2026-12-23T03:05:56Z
updated: 2026-12-23T03:05:56Z
---

# theory/models_computation/tao_power_rate/L14441_two_defect_moments_and_all_real_cutoffs/_proof

***

Use $T,U,P,N,C,V'$ of
[[theory/models_computation/tao_power_rate/L14441_two_defect_moments_and_all_real_cutoffs/_index|L14441]].
The arithmetic of the two rows and the extrema below is checked
in the [[theory/models_computation/tao_power_rate/L14441_two_defect_moments_and_all_real_cutoffs/evidence/_index|finite calculation]].
The density assertions use L14130 to L14132.

## 1. The two sets of visitors

The even edges stay fixed and the outputs at odd inputs are still exactly
the positive integers congruent to two modulo three, each once.
For either rule every exchanged input except $175$ is a multiple
of three and has only its doubling tower as predecessors. Write
$L(x)=\{2^j x:j\ge0\}$ and let $A(y)$ be the visitors to $y$
under $T$.

Iterate $T$ from each row to the first of $175,1$ at positive
time. Row $P$ reaches $175$, and row $N$ reaches one. The times
in the two rows are respectively
$$
\begin{aligned}
 &(16,29,21,48,32,32,65,84,40,84),\\
 &(52,48,20,41,43,51,62,87,87,93).
\end{aligned}
$$
No input in the two lists can meet a changed multiple of three
after its first step. Consequently the exchanged paths from $P$
go to one, and those from $N$ go to $175$. Starting at $175$
the new cycle reads
$$
 (175,284,142,71,107,161,242,121,182,91,137,206,103,155,233,350).
$$
Its 16 sites are distinct and ten are odd. The first start visiting
it is $27$, by iteration up to that start. Every $T$ path missing
one avoids all exchanges. Thus
$$
 C=\left(A(175)\setminus\bigcup_{p\in P} L(p)\right)
       \cup\bigcup_{n\in N\setminus\{175\}}L(n),\qquad
 V'=A(1)\setminus C.
$$
In particular $C\subset A(1)$. The old path from $85$ goes
through $128$ to one and misses $175$. The old path from $175$
misses $85$, so $A(85)$ and $A(175)$ are disjoint. L14132 gives
the existence of all three visitor densities, positive since
the targets are prime to three. The towers have density zero.
Hence $d(C)=d(A(175))>0$ and $d(V')\ge d(A(85))>0$.

## 2. Two reciprocal powers and the mean

For a bounded $U$-invariant $f$ put $a=f(175)-f(1)$ and
$s_x=[x\in P]-[x\in N]$. By the exchanged paths,
$$
 e(x)=f(Tx)-f(x)=a s_x.
$$
With $D=1091475$, the lists of $D/x$ are
$$
\begin{aligned}
 &(5775,4725,1617,539,189,63,27,9,7,3),\\
 &(6237,3675,2475,231,175,55,49,25,21,11).
\end{aligned}
$$
For each list the sums of powers zero through two are
$10,12954,58622018$. This proves both cancellations.
The sums of cubes are $302480002530$ and $307432443810$,
so the same cancellation fails at power three when $a\ne0$.
For $f=1_C$, even the masked sum
$\sum_x f(x)e(x)/x^2$ equals $-58622018/D^2$.

The function $f-a1_C$ is $T$-invariant by the same defect
formula for $1_C$. Approximate it uniformly by finite linear
combinations of indicators of its level intervals. L14130 gives
their natural means, and $C$ has a density by Section 1. Thus
$f$ has a mean. Since $f(2x)=f(x)$, each parity contributes
$d(f)/2$ per integer.

The incoming weight from the even parent of $v$ is $1/(2v)$
and that from an odd parent is $3[v\equiv2\bmod3]/(2v-1)$.
Subtracting $1/v$ gives the coefficient in (1). Sum through $X$
by output. The resulting sum is
$$
 \sum_{x\le X}\frac{e(x)}x+
 \sum_{\substack{X<x\le2X\\x\ {\rm even}}}\frac{f(Tx)}x-
 \sum_{\substack{(2X-1)/3<x\le X\\x\ {\rm odd}}}\frac{f(Tx)}x .
$$
For large $X$ the first sum is zero and the other sums have
$f(Tx)=f(x)$. Partial summation gives
$d(f)(\ln2-\ln(3/2))/2$ in the limit, as required.

## 3. The kernel and the correction

For any mark constant on doubling towers use the odd part in
the first sum defining $D_f$, and $n=(3x+1)/2$ for odd $x$
in the second. Writing $t=2R/3$, this gives
$$
 R D_f(R)=\sum_{x\ {\rm odd}}g(R/x)f(x)
     -3t\sum_{\substack{x<t\\x\ {\rm odd}}}\frac{(t-x)e(x)}{x^2},
 \qquad
 g(u)=u\left(\sum_{j\ge0}4^{-j}(u-2^j)_+
                         -\tfrac43(u-3/2)_+\right).             \tag{5}
$$
For $u\le3/2$ this is $u(u-1)_+$. For $u\ge3/2$ put
$l=\lfloor\log_2 u\rfloor$. The sums of $4^{-j}$ and $2^{-j}$
through $l$ give $g(u)=u2^{-l}-u^2 4^{-l}/3$. Hence
$0\le g\le3/4$ and $g\ge2/3$ on $[3/2,\infty)$.

For a $U$-invariant mark the correction in (5) is $aK(t)$,
where the two reciprocal sums give
$$
 K(t)=-3t\sum_{x\le t}\frac{s_x(t-x)}{x^2}
      =3t\sum_{x>t}\frac{s_x(t-x)}{x^2}.
$$
This vanishes for $t\le175$ and $t\ge363825$, proving (2).
Without the correction the bounds on $g$ give (3) term by term.

Here are the extrema of $K$ needed between the two endpoints.

| Interval of $t$ | Minimum | Maximum |
| --- | ---: | ---: |
| $[175,675]$ | $-67228/75625$ | $7634/16875$ |
| $[675,363825]$ | $-210/121$ | $169/148$ |

On an interval between consecutive exchanged inputs with left
endpoint $l$, the first expression for $K$ uses only $x\le l$.
Evaluate this quadratic at both ends and at its stationary point
if interior. The table gives the extrema over the pieces.

For the interval beginning at $m$, keep just the odd $x\le m$
in each of $C,V'$. All these $x$ are at most $t$. The two slack
columns give strict lower bounds on
$100\sum_x(g(R/x)-2/3)$ and $100\sum_x(3/4-g(R/x))$ respectively,
uniformly in the phase of $R$.

| $m$ | Set | Count | Lower slack times 100 | Upper slack times 100 |
| ---: | --- | ---: | ---: | ---: |
| 175 | $C$ | 27 | 136 | 66 |
| 175 | $V'$ | 61 | 305 | 148 |
| 675 | $C$ | 103 | 517 | 260 |
| 675 | $V'$ | 235 | 1190 | 588 |

To verify the table iterate $U$ to the first of $1,175$.
Put $z=R2^{-\lfloor\log_2 R\rfloor}$ and
$h_x=x2^{-\lfloor\log_2 x\rfloor}$. In $g(R/x)$ use
$r=z/h_x$ for $z\ge h_x$ and $r=2z/h_x$ otherwise.
On $[1,2]$ split at every $h_x$. Both formulas give the
same value at the wrap. Take the extrema of the **sum** of
the quadratics on each piece as for $K$. This treats the
whole real range of radii.

For Boolean $f$ with $a=1$, all the terms from $C$ occur.
Their lower and upper slacks exceed $-\min K$ and $\max K$
on each respective interval. For $a=-1$ the terms from $V'$
occur, with slacks exceeding $\max K$ and $-\min K$. The other
terms have nonnegative slack in both inequalities, and $a=0$
needs no correction. This proves (3). For example, take $f=1_C$
and $175<t<189$. In this range only $175$ contributes to the
prefix defining $K$, so (2) would fail there without its cutoff.

## 4. Restriction on the edges

Keep $B\ge545738$ and $R\le B$. All paths certifying the two
rows and the labels through $675$ lie within the cut. The tower
identities in (5) need only edges from even inputs through $R$,
and the defects need only inputs below $t$. Therefore the same
proof works on each union of components of the cut graph. It gives
(2) also for bounded marks constant on the components, since the
defect formula is needed only below $t$.

Let $R=B^{1/10}$. Among $x\le R$ the mark $f_B$ differs from
$1-1_{V'}$ on $o(R)$ inputs. Indeed it can differ only on visitors
to one. Excluding the finitely many doubling towers costs
$O(\log R)$ inputs. Off the towers of the changed
multiples of three, a $U$ visitor to one never visits $175$
and hence follows its $T$ path through arrival.
By L14131 all but $o(R)$ of the $T$ visitors arrive within
$5\log_2 R$ steps, hence stay at or below $R^6$ since $Tx\le2x$.
These edges are retained.

By (2) and boundedness of $g$, replacing the mark by
$1-1_{V'}$ changes $D_{f_B}(R)$ by $o(1)$. The odd inputs
selected by this fixed mark have density $(1-d(V'))/2$ among
all inputs. The Riemann sum with weight $g(R/x)$ therefore
gives a limit of
$$
 \frac{1-d(V')}{2}\int_1^\infty\frac{g(u)}{u^2}\,du .
$$
One can first omit $x\le\epsilon R$ at cost $O(\epsilon)$.
For the integral use (5) through a common endpoint $A$.
Each hinge $(u-b)_+/u$ with $b\le A$ contributes
$A-b-b\ln(A/b)$. Extending the resulting sum over $b=2^j$
to all $j\ge0$ costs $O(1/A)$ by the geometric weights.
The terms in $A$, constants from $-b$ and terms in $\ln A$
cancel against the hinge at $3/2$. The remaining sum equals
$2\ln2-2\ln(3/2)$, which proves (4).

On the graph retaining $\{x,Tx\}$ through $B$, the correction
in (5) vanishes term by term at $R\le B$. In particular both
cutoff inequalities hold for each Boolean mark constant on
the retained components. A start connected to one must visit
one since the full visitor set $V$ is constant along every
edge. Conversely all but $o(R)$ of the visitors through
$R=B^{1/10}$ have their paths to one retained, by the same
$R^6$ bound. The integral calculation therefore gives the
limit $\ln(4/3)(1-d(V))$. If any start misses, its odd part
$m$ misses too. Then $Tm$ is prime to three and all visitors
to $Tm$ miss one. By L14132 they have positive density. Thus
the limit is positive in this case, and zero under convergence.

## 5. One original return

For $f=1_C$ set $F(n)=f(S(o(n)))$. This still respects doubling.
For odd $x$ its defect is $e(Sx)$, since $o(Tx)=Sx$ and $f$
respects doubling. The odd value $Sx$ is prime to three, so the
defect equals $-[Sx=175]$. Every correction term in (5) is
nonnegative. The two original steps $233,350,175$ give at
$R=16384$
$$
 R D_F(R)\ge\frac{4R(R-3\cdot233/2)}{3\cdot233^2}
      =\frac{1050836992}{162867}>6144\ge\tfrac34 N_o(F,R).
$$
With $1_{V'}$ in place of $1_C$ the sign reverses. The kernel sum
is at most $6144$, so the result is negative and fails the lower
bound. A $T$-invariant mark would be unchanged by this composition.
