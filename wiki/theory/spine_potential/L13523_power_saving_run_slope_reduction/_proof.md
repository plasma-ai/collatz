---
name: theory/spine_potential/L13523_power_saving_run_slope_reduction/_proof
desc: |
  Proof of the reduction: the setting and the count, the clock and the
  gap count down to a small odd value, the counted incoming paths from
  L13522, the record and its true predecessors, the opposite
  inequality, the passage from a slope at most 7/3 to L527, the numbers
  at A = 9/4 and L = 32, what was checked by program, and what the
  argument uses.
tags: []
sources: []
created: 2026-12-01T07:27:01Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/L13523_power_saving_run_slope_reduction/_proof

[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|..]]

This page holds the argument for
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523]].
It is author-recorded. The Setting fixes the objects and states the
theorem. Sections 1 to 4 prove clauses (b), (c) and (e); section 2 rests
on
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522]].
Section 5 proves clause (a). Section 6 gives the numbers of clause (d),
section 7 what was checked by program, and section 8 what the argument
uses and what it does not give.

## Setting

**Orbits, runs and repeats.** $T(x)=x/2$ for even $x$ and
$T(x)=(3x+1)/2$ for odd $x$, on the positive integers. For $n\ge1$ write
$x_s=T^s(n)$. $O_t(n)$ is the number of odd $x_s$ with $s<t$. A maximal
odd run is a maximal block of consecutive odd terms, and $N_t(n)$ is the
number of maximal odd runs that start before time $t$. $\rho(n)$ is the
least $t\ge1$ with $x_t\in\{x_0,\ldots,x_{t-1}\}$, and $\infty$ if
there is none; so $x_0,\ldots,x_{t-1}$ are distinct for $t\le\rho(n)$.

**Admissible slopes.** A real $a\ge0$ is admissible if there are real
constants $\Lambda,B_0$ such that

$$
O_t(n)\le a N_t(n)+\Lambda\log_2(n+1)+B_0
\qquad(n\ge1,\quad 0\le t\le\rho(n),\ t\text{ finite}). \tag{1}
$$

If $a$ is admissible, so is every larger slope.

**The count.** $S(y)=(3y+1)/2^{v_2(3y+1)}$ on odd $y$, and
$b(y)=\lfloor\log_2 y\rfloor+1$. For odd $y\ge1$ write $y_i=S^i(y)$,
$e_i=v_2(3y_i+1)$ and $G_i=\#\{k<i:e_k>1\}$. The odd terms of the
$T$-orbit of $y$ are $y_0,y_1,\ldots$, in order; $y_k$ and $y_{k+1}$ lie
in one run when $e_k=1$, and are separated by a gap of $e_k-1$ even terms
when $e_k>1$. Let $\tau_q=1+\sum_{k<q-1}e_k$ be the time just after the
$q$-th odd term $y_{q-1}$ is consumed. For an integer $H\ge1$ and real
$A$, integer $L\ge1$, $E_{A,L}(H)$ is the number of odd $y$ with
$1\le y<2^H$ for which there is an integer $q$ with

$$
L\,b(y)\le q\le L\,(b(y)+1),\qquad \tau_q\le\rho(y),\qquad
q-i>A\,(G_{q-1}-G_i)\quad\text{for every }0\le i<q .
$$

In words: the first $q$ odd terms of the orbit of $y$ are consumed
before any repeat, and every suffix of them, from the $i$-th to the
last, has more odd terms than $A$ times its number of gaps. Each $y$ is
counted once.

**The theorem.** Write $\kappa=1/(2-\log_2 3)=2.40942\ldots$ and
$x_+=\max(x,0)$. For real $1<A<7/3$ and an integer $L\ge3$ put

$$
a_c(A,L)=\frac{A(L-\kappa)}{L-\kappa-\kappa(A/2-1)_+} .
$$

The denominator is positive since $(7/6)\kappa<3$.

- **(a)** If some $a\le7/3$ is admissible, then
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] holds.
- **(b)** If $E_{A,L}(H)=O(2^{(1-\delta)H})$ for some $\delta>0$, then
  every $a>a_c(A,L)$ is admissible.
- **(c)** If some $a<a_c(A,L)$ is admissible, then
  $E_{A,L}(H)=O(2^{(1-\delta)H})$ for some $\delta>0$.
- **(d)** $a_c(9/4,32)=2.27313634\ldots<23/10<7/3$. So a power saving
  for $E_{9/4,32}$ makes $23/10$ admissible and gives L527.
- **(e)** For $2<A<7/3$, $E_{A,2}(H)=O(2^{(1-\delta)H})$ for some
  $\delta>0$, with no hypothesis.

By (b) and (c), if (1) fails at one $a>a_c(A,L)$ then
$\limsup H^{-1}\log_2(1+E_{A,L}(H))=1$. Nothing is asserted at the
slope $a_c$ itself.

## 1. The clock and the gap count down to a small odd value

On positive odds set $S(x)=(3x+1)/2^{v_2(3x+1)}$, $\nu=2-\log_2 3$, $b(x)=\lfloor\log_2 x\rfloor+1$. For any sufficiently small fixed $\varepsilon>0$, outside $O_\varepsilon(2^{(1-\delta_\varepsilon)B})$ odd $B$-bit starts, $\delta_\varepsilon>0$, there is an odd time $p_0$ with

$$
 \begin{split}
 b(y_{p_0})&\le 2\varepsilon B,\qquad p_0=\kappa B+O(\varepsilon B),\\
 \max_{l\le p_0}\left|\sum_{i<l}{\bf1}_{e_i>1}-l/2\right|&=O(\varepsilon B).
 \end{split}                                                          \tag{2}
$$

Here $y_i=S^i(n)$, $e_i=v_2(3y_i+1)$; every $y_i$ through $p_0$ is at least $2^{\varepsilon B/2}$ for large $B$. The implicit constants in these error terms are absolute for $B\ge B_0(\varepsilon)$.
It suffices that $\varepsilon\le1/50$: the drop of a block below needs
$\varepsilon<\nu/8=0.0518\ldots$.

For an odd $h$-bit start, take $r=\lfloor h/8\rfloor$. Require at every $l\le r$ that

$$
 \left|\sum_{i<l} e_i-2l\right|\le\varepsilon h,\qquad
 \left|\sum_{i<l}{\bf1}_{e_i>1}-l/2\right|\le\varepsilon h.             \tag{3}
$$

For independent positive geometric $e_i$ with weights $2^{-e_i}$, failure has probability $O_\varepsilon(2^{-c_\varepsilon h})$. The centered moment generating functions for one letter are $e^{-2t}e^t/(2-e^t)$ and $\cosh(t/2)$; their logarithms are $O(t^2)$ near zero. Apply the exponential Markov inequality in both directions and sum over $l$. Every successful length-$r$ cylinder needs only $1+\sum_{i<r}e_i<h-1$ parity digits for large $h$. Its conditional proportion among odd $h$-bit starts is exactly $2^{-\sum e_i}$ by the parity bijection. Thus failure on the positive integer shell has the same bound. The bijection is
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118, clause (A)]]. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)

On a successful block from $v$, $\log_2(y_l/v)=-\nu l+O(\varepsilon h)+o(1)$ uniformly. The exact formula

$$
                    y_l=v\,3^l 2^{-\sum_{i<l}e_i}
                                  \prod_{i<l}(1+1/(3y_i))               \tag{4}
$$

first gives $y_l\ge2^{0.8h}$ using the product lower bound 1. Its whole logarithmic correction is then $O(h2^{-0.8h})$. Stop the block at a minimum among $y_0,\ldots,y_r$. Its log height drops by at least $\nu r-\varepsilon h-o(1)\ge c_0h$ for an absolute $c_0>0$. Repeat from that minimum until the entering bit length is at most $\varepsilon B+1$. The sum of the entering bit lengths of completed blocks is $O(B)$. Each block starts at a minimum of its used history. The real identity also appears in
[[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10, clause (b)]].

To count a first failed block beginning at a given $h$-bit $v$, fix the number $i=O(B)$ of previous odd arcs and their total exponent $s\le B+2i$, the latter by $3w+1\le4w$. Each previous odd value was at least $v$. By (4),

$$
             0\le 2^s v/3^i-n
               \le 2^B(\exp(i/(3v))-1)
               =O(B\,2^{B-h}) \qquad(h\ge\varepsilon B-O(1)).
$$

Thus polynomially many choices of $i,s$ and this integer enclosure give $\operatorname{poly}(B)2^{B-h}$ possible $n$ per $v$. Multiply by $O_\varepsilon(2^{(1-c'_\varepsilon)h})$ bad points in the shell and sum over $h\ge\varepsilon B-O(1)$. This gives the exceptional set in (2). On every remaining path, summing (3) through full blocks and the last partial block gives the uniform gap error. Summing the real errors up to the cut proves its clock. The local floor $2^{0.8h}$ gives the claimed lower bound through the last point.

## 2. The counted incoming paths

Write $D=2^{2^{2^{163}}}$. By
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522]],
for $3\nmid t$ and $X\ge Dt$, at least $X/(D t^{25/11})$ distinct odd
$x\in[X/32,X)$ reach the odd part of $t$ by accelerated steps, and at
every value $v$ on each of these paths with $i$ accelerated steps
remaining, $2^{3i}\le v^{202}$. The targets used below are odd and
prime to 3, so the endpoint is $t$ itself, and the remaining clock is
$i\le(202/3)\log_2 v$.

In particular, if $b(t)=o(B)$ and $X=2^B$, these are $2^{B-o(B)}$ true predecessors. Removing the exceptions to (2) on their five bit shells costs exponentially fewer points:
with $C_\varepsilon$ the implied constant of the exceptional set of (2), at least half of the
sources are retained as soon as
$(25/11)\,b(t)+\log_2D+\log_2(6C_\varepsilon)\le\delta_\varepsilon B$. The descent (2) occurs before reaching $t$, since $t<2^{\varepsilon B/2}$. By the bound just proved there are only $O(\varepsilon B)$ odd arcs left at that descent. For the retained sources the full incoming clock $p$ is therefore $\kappa B+O(\varepsilon B)$; every subinterval of it has half its length in positive gaps up to $O(\varepsilon B)$. All constants are uniform in $b(t)=o(B)$ for each fixed $\varepsilon$.

## 3. An actual record and its true predecessors

Suppose (1) fails at $a>a_c$. Taking $\Lambda=B_0=m\to\infty$ gives distinct prefixes with $F-aR>m(\log_2(n+1)+1)$. Discard initial evens, then the first odd if it is divisible by 3. The new head $y$ is an odd ternary unit with $b(y)=O(b(n)+1)$. The remaining list has $F'\ge F-1$ odd sources and at most $R$ runs. In this list put $D_i=i-A R_i$, counting the initial run, and $D_0=0$. Take the first $j$ achieving the maximum through $F'$. With $\gamma=1-A/a>0$,

$$
                  D_j\ge\gamma F-O(1)\ge\gamma j-O(1),\qquad b(y)=o(j).
$$

Here $\gamma>0$ because $a>a_c\ge A$, and
$j\ge D_j\ge\gamma F-1>\gamma m(\log_2(n+1)+1)-1$ while $b(y)\le\log_2(n+1)+2$.
Thus $j\to\infty$. Every suffix ending at $j$ has positive score (odd sources minus $A$ times internal gaps), since it has score at least $D_j-D_i>0$ when it starts at index $i<j$. The entire core has score at least $\gamma j-O(1)$.

Attach a nonperiodic odd ternary-unit parent $t$ of $y$ with $b(t)\le b(y)+12$. Indeed the positive parents are $(2^e y-1)/3$ for $e$ of a prescribed parity. Each three successive such exponents give all three parent residues modulo 3 since 4 has order 3 modulo 9. There are at least two distinct unit choices through $e=12$, and at most one parent on a cycle. Every path reaching $t$, followed by $y$ and the stated core, has distinct odd sources. Any repeat involving an ancestor before or at $t$ would force $t$ to be periodic. A consumed segment starting and ending at odd sources has distinct shortcut states whenever its odd sources are distinct: two equal evens in different strings would lead to equal next odds, and a single even string strictly decreases.

Write $d=(A/2-1)_+$. The strict assumption $a>a_c$ gives $\gamma(L-\kappa)>d\kappa$. Fix small $\xi>0$ and take $B=\lfloor j/(L-\kappa+\xi)\rfloor$.
The order of the choices is: $\delta$ from the hypothesis; then $\xi$ with
$(1-\delta)(1+2\xi/L)<1$; then $\varepsilon$, from $(\xi,a,A,L)$ alone; then the record;
then $B$. Apply section 2 to $t$ and $X=2^B$. Choose $\varepsilon>0$ sufficiently small relative to $\xi$ and to the strict margin. For all the retained sources $x$, all suffixes survive on attaching their incoming paths to the core. Indeed a suffix of their $p$ incoming arcs costs at most $d\kappa B+O_A(\varepsilon B)$ in boundary cost minus new odd sources, while $\gamma j$ exceeds this by a fixed positive multiple of $B$. A bounded number of extra arcs also fits that margin.

It remains to hit the exact bit horizon. For any odd ternary unit $v$ and integer $h\ge b(v)+12$, there is a positive odd $u$ of $h$ bits with $S^2u=v$. Set $k=\lfloor\log_2(v/9)\rfloor,\;s=h-1-k\ge12$. Among $3\le e\le8$ of the required parity the intermediate $(2^e v-1)/3$ attains both unit residues. Pick the one permitting a second reverse exponent $s-e$, whose parity is prescribed independently of that choice. Then

$$
                         u=2^s(v-2^{-e}-3\,2^{-s})/9.
$$

The subtraction in parentheses is less than $1/4$. The lower threshold $9\cdot2^k$ lies at least $1/4$ below $v$: for $k\ge0$ these are unequal integers; for $v<9$ check $1,5,7$. The upper threshold is strictly above $v$. Thus $b(u)=h$.

Take $v=S(x)$ to guarantee a ternary unit. It has $b(v)\le B+1$, and $p-1$ arcs left to $t$. After prepending the two new arcs, the number of odd sources through the record is $q=j+(p-1)+1+2=j+p+2$. Put $h=\lfloor q/L\rfloor$. From the definitions,

$$
                    h = B+(\xi/L)B+O(\varepsilon B)+O(1).
$$

Choosing $\varepsilon$ small first ensures $h\ge b(v)+12$ for large $B$. All these $u$'s are counted by $E_{A,L}$: the horizon is exact, the suffix score margin pays the added arcs, and $v$ reaches the nonperiodic $t$, ensuring distinctness as above. Each $u$ determines $v=S^2u$; a given $v$ has $O(B)$ possible odd parents $x<2^B$, since $2^e v=3x+1\le 3\cdot2^B$. Therefore for $H=\lceil B(1+2\xi/L)\rceil+O(1)$, $E_{A,L}(H)\ge2^{B-o(B)}$. First take the limit along the records, then let $\xi\downarrow0$; this proves upper population exponent one.

## 4. The opposite inequality

Suppose (1) holds at $a<a_c$. For a genuine $B$-bit exception outside the error of (2), the cut precedes the endpoint since $L>\kappa$. The remaining $j=(L-\kappa+O(\varepsilon))B+O(1)$ odd sources form a distinct suffix entering at most $2\varepsilon B$ bits. Its internal gap count $r$ satisfies both

$$
         r<j/A,\qquad r\le(L/A-\kappa/2+O(\varepsilon))B+O(1).
$$

The second bound subtracts the first $p_0$ gaps from the whole-prefix inequality. Its local run count is $r+1$. For $A\le2$ use the first bound and $a<A=a_c$. For $A>2$ use the second and $a(L/A-\kappa/2)< L-\kappa$. In either case $j-a(r+1)\ge c'B-O_{A,a}(\varepsilon B)-O(1)$ for a fixed $c'>0$. Equation (1) at the cut bounds this by $2|\Lambda|\varepsilon B+|B_0|$, a contradiction for sufficiently small fixed $\varepsilon$ and large $B$. Only the power-saving exceptional set from (2) survives; summing over shells gives the asserted upper bound. For $A>2,L=2$, (2) alone covers the entire horizon before the cut since $\kappa>2$. It gives $r\ge(q-1)/2-O(\varepsilon B)>q/A$, and therefore an unconditional power saving on $E_{A,2}$,
which is clause (e).

**Remark (the plane of slope and horizon).** The argument of clause
(e) uses only the whole-prefix inequality, the case $i=0$, and it gives
more. Let $A>2$ and let $L$ be real with $0<L<\kappa A/2$; read the
definition of $E_{A,L}$ with this $L$. Take a $B$-bit start outside the
error of (2) and an integer $q$ with $LB\le q\le L(B+1)$.

- If $q-1\le p_0$, then (2) gives $G_{q-1}\ge(q-1)/2-O(\varepsilon B)$,
  and $q>A\,G_{q-1}$ would give
  $(A/2-1)LB\le A/2+O_A(\varepsilon B)$.
- If $q-1>p_0$, then $G_{q-1}\ge G_{p_0}\ge\kappa B/2-O(\varepsilon B)$,
  and $q>A\,G_{q-1}$ would give
  $L(B+1)>A\kappa B/2-O_A(\varepsilon B)$.

Both fail for a small fixed $\varepsilon$ and large $B$. So no such
start is counted, and $E_{A,L}(H)=O(2^{(1-\delta)H})$ with no
hypothesis, for every real $A>2$ and $0<L<\kappa A/2$. Clause (e) is
the case $L=2$.

**Remark (a quantitative form of clause (b)).** Let $L>0$ be real,
$1<A<7/3$ and $0<\delta<1$, and suppose
$E_{A,L}(H)=O(2^{(1-\delta)H})$. Let $a>A$, and put $\gamma=1-A/a$ and
$d=(A/2-1)_+$ as in section 3. If

$$
L>(1-\delta)\,\kappa\,\Bigl(1+\frac d\gamma\Bigr), \tag{5}
$$

then $a$ is admissible. To see it, run section 3 with
$B=\lfloor j/u\rfloor$ for a fixed real $u$ such that

$$
\max\Bigl(0,\ L-\kappa,\ \frac{d\kappa}{\gamma}\Bigr)<u<\frac L{1-\delta}-\kappa ,
$$

in place of $u=L-\kappa+\xi$. The three bounds do what they do there.
Since $u>d\kappa/\gamma$, the score $\gamma j$ of the record exceeds
the cost $d\kappa B+O_A(\varepsilon B)$ of the incoming suffixes by a
fixed multiple of $B$. The number of odd sources through the record is
$q=j+p+2=(u+\kappa)B+O(\varepsilon B)$, and
$h=\lfloor q/L\rfloor$ satisfies $Lh\le q<L(h+1)$; since $u>L-\kappa$,
$h\ge b(v)+12$ for large $B$, so the two arcs can be prepended. The
starts obtained, $2^{B-o(B)}$ in number, are counted at
$H=h+O(1)=\frac{\kappa+u}{L}B+O(\varepsilon B+1)$; since
$u<L/(1-\delta)-\kappa$, $(1-\delta)H<(1-c)B$ for a fixed $c>0$ and a
small $\varepsilon$, against the hypothesis. A real $u$ with the three
bounds exists exactly when (5) holds.

As $\delta\to0$, (5) becomes $\gamma(L-\kappa)>d\kappa$, that is
$a>a_c(A,L)$: clause (b). Because $1-\delta<1$, (5) holds for some
$a<7/3$ as soon as $L\ge\kappa\,(1+d/(1-3A/7))$, that is

$$
L\ge\kappa\quad(A\le2),\qquad
L\ge\frac{\kappa A}{14-6A}\quad(2<A<7/3) .
$$

So on this closed region a power saving of any size gives an
admissible slope below $7/3$. For $2<A<7/3$ its lower edge is where
$a_c(A,L)=A(L-\kappa)/(L-\kappa A/2)$ equals $7/3$, and it lies above
$\kappa A/2$ since $14-6A<2$: the horizons at which the saving is
proved and those at which it would give a slope below $7/3$ are
disjoint, and the closures of the two regions meet only at
$(A,L)=(2,\kappa)$.

Section 4 uses of $L$ only that $L>\kappa\max(1,A/2)$: the cut
precedes the endpoint because $L>\kappa$, and the denominator of $a_c$
is positive. So clause (c) holds with the same $a_c$ for every real
$L>\kappa\max(1,A/2)$. The statement keeps an integer $L\ge3$.

## 5. A slope at most 7/3 gives L527

This section proves clause (a). It uses the statement of
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]
and nothing else of the corpus.

**Scores.** On the orbit $x_t=T^t(n)$ put $a_t=v_2(x_t+1)$ and
$S_t=3a_t-2t$. A time $t$ is present-dominated (pd) when $S_t\ge S_u$
for every $u\ge t$. L527 says that no divergent orbit has the property
H1: for every $V$, every sufficiently late pd time $t$ has $a_t>V$.
Suppose an orbit is divergent and has H1. A divergent orbit has no
repeated term, since a repeat makes the orbit periodic and bounded; so
$\rho(n)=\infty$ and (1) holds on it at every $t$.

**Runs.** If $x_t$ is odd then $T(x_t)+1=3(x_t+1)/2$, so
$a_{t+1}=a_t-1$. A maximal odd run that starts at a time $c$ with
$a_c=d$ therefore has exactly $d$ terms, at the times $c,\ldots,c+d-1$,
with $S_{c+i}=S_c-5i$; its exit $e=c+d$ is an even time, with $a_e=0$
and $S_e=S_{e-1}-5$. At an even time $u$, $S_u=-2u$. So every time that
is not the start of a run has a score below the score of the start of
its run, or of the run before its gap. Since
$x_{t+1}+1\le\tfrac32(x_t+1)$, $a_t\le\log_2(n+1)+t\log_2\tfrac32$ and
$S_t\to-\infty$, because $3\log_2\tfrac32<2$. Hence the maximum of $S$
over any tail is attained, and its first maximizer is a pd time.

**Successive pd run starts.** A run is finite, so even times occur
arbitrarily late. Let $e$ be a late even time. By H1 the time $e$, of
depth 0, is not pd, so some later time scores above $S_e$. The first
maximizer of $S$ over $u\ge e$ is then the start $c'$ of a later run,
and it is pd. So pd run starts occur arbitrarily late. Now let $c$ be a
late pd run start and $e$ its exit, and take $c'$ as above. No run
start strictly between $e$ and $c'$ is pd: such a start $c''$ would
have $S_{c''}\ge S_{c'}$, against the choice of $c'$. So $c'$ is the
next pd run start after $c$. Put $d'=a_{c'}$ and $G=c'-e$. From
$S_{c'}>S_e$,

$$
Q:=3d'-2G>0 .
$$

Moreover $Q\to\infty$ along the late pd run starts. Indeed the time of
the run of $c$ with $j$ terms of the run still to come has score
$S_e+5j$, and the largest score from $e$ on is $S_e+Q$; so that time is
pd exactly when $5j\ge Q$. The pd time of least depth in the run has
depth $\lceil Q/5\rceil$, and H1 makes it tend to infinity.

**One stretch.** The times of $[e,c')$ begin and end with an even
time. Let them contain $r$ complete runs with $o$ odd terms. Then
$o\ge r$ and $G\ge o+r+1\ge2r+1$. From $e$ to the exit $e'=c'+d'$ of
$c'$, the counts grow by $\Delta O=o+d'$ and $\Delta N=r+1$. For
$A\ge1$, using $o\ge r$ and then $r\le(G-1)/2$,

$$
\Delta(O-AN)\ \ge\ d'-A-(A-1)\,r\ \ge\ d'-A-\frac{(A-1)(G-1)}2 .
$$

With $G<3d'/2$ this gives, for $1\le A<7/3$,

$$
\Delta(O-AN)\ \ge\ \Bigl(1-\tfrac34(A-1)\Bigr)d'-\frac{A+1}2 ,
$$

whose coefficient of $d'$ is positive; at $A=23/10$ it is
$d'/40-33/20$. At $A=7/3$ the first bound is exactly

$$
\Delta\bigl(O-\tfrac73N\bigr)\ \ge\ \frac{Q-5}3 .
$$

**Conclusion.** H1 gives $d'\to\infty$ and $Q\to\infty$ along the late
pd run starts. So for every $1\le A\le7/3$ the increments of $O-AN$
between successive exits tend to $+\infty$, and $O_t-AN_t\to+\infty$
along the exits. If $a\le7/3$ is admissible, then $A=\max(a,1)$ is
admissible, and (1) bounds $O_t-AN_t$ by $\Lambda\log_2(n+1)+B_0$ at
every $t$. This is a contradiction, so no divergent orbit has H1.

The inequality $3d'>2G$ for selected pd run starts is in
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453]],
and the growth of the clearance $Q$ in
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577, clause (E)]];
neither is used as a premise here.

## 6. The numbers of clause (d), and constants of the argument

- $\kappa=2.409420839653\ldots$ and
  $a_c(9/4,32)=2.273136341992\ldots$, so
  $a_c(9/4,32)<23/10<7/3$.
- At $A=9/4$, $a_c(9/4,L)<7/3$ exactly when $L>9\kappa/2=10.84\ldots$,
  that is for every integer $L\ge11$.
- In section 3 the strict margin is $\gamma(L-\kappa)-d\kappa$, which is
  positive exactly when $a>a_c$. At $A=9/4$, $L=32$, $a=23/10$:
  $\gamma=1/46$ and the margin is $0.342095855\ldots$ for each unit of
  $B$.
- In section 1 one may take $\varepsilon\le1/32$; the mass that fails
  a test at some $l\le r$ is at most $4r\exp(-5\varepsilon^2h/8)$; the
  bit length entering the next block is at most $79h/80$ for large $h$,
  so the entering lengths sum to at most $80B$ and there are at most
  $10B$ earlier odd terms; and $\delta_\varepsilon=\varepsilon^3/4$
  serves for large $B$.
- In section 2, for fixed $\varepsilon$: once
  $b(t)\le\min(\varepsilon/4,\,11\delta_\varepsilon/50)\,B$ and $B$ is
  large, at least $2^Bt^{-25/11}/(2D)$ of the counted sources survive
  the removal of the exceptions.
- In section 3 the padding is $9u=2^sv-2^{s-e}-3$, and at most $B+2$
  sources $x<2^B$ share one $v=S(x)$.

The first three items are recomputed by the
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/evidence/_index|evidence]].
The last three are constants fixed by the full reading named on the
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|card]];
they were not derived again for this page.

## 7. What was checked by program

**For this page.** The evidence recomputes the constants of clause (d);
checks the definitions of the Setting on real orbits; checks section 5
on words that satisfy H1 by position; checks the padding of section 3
and the residues of the parents; and recomputes the count
$E_{9/4,L}(H)$ for small $H$.

**By the full reading, and not rerun here.** Exact counts of
$E_{9/4,L}(H)$ over all $2^{34}$ odd starts below $2^{35}$:

| $H$ | $L=10$ | $L=11$ | $L=12$ | $L=13$ | $L=32$ |
|---:|---:|---:|---:|---:|---:|
| 26 | 0 | 1 | 1 | 0 | 0 |
| 29 | 62 | 20 | 1 | 0 | 0 |
| 31 | 189 | 26 | 1 | 0 | 0 |
| 33 | 476 | 45 | 1 | 0 | 0 |
| 34 | 734 | 55 | 1 | 0 | 0 |
| 35 | 1,161 | 72 | 1 | 0 | 0 |

At $L=32$ no start below $2^{35}$ reaches even the lower end
$32\,b(y)$ of its window: the largest ratio of the number of odd terms
consumed before a repeat to the bit length is $358/26$, at the start
63,728,127, and $322/26$ when every suffix test must pass, at the same
start; in the 35-bit shell the largest endpoint $q$ passing every
suffix test is 402, against 1,120 required. A search backwards from a known path found four
starts counted at $L=13$ beyond the census and none at $L=32$. These
are data on the count; they say nothing about its growth.

## 8. What the argument uses, and what it does not give

**It uses** the counted paths of L13522 with their bound along the
path, in section 2; the bijection between parity words and residue
classes, in section 1; and the statement of L527, in section 5.

**What a correct argument of this kind must respect.** Each of these
was run through the argument by the full reading, which found the line
at which it fails.

- Words that have H1 by position, with odd terms per run tending to
  $7/3$: section 3 needs one positive head $y$ with $b(y)=o(j)$, and
  the least positive integer that follows such a word is far too large.
- The 2-adic integer $-1$ and its positive lifts $2^b-1$: the lift
  consumes $b$ odd terms in one run, which the term
  $\Lambda\log_2(n+1)$ pays for; a succession of lifts gives no common
  small head.
- Sums of terms $2^a3^b$ with free exponents, as in
  [[theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/_index|L1457]]:
  the exact formula (4) orders the exponents and makes the correction
  odd.
- Cycles of the maps $3x+q$ and rational starts: the offset changes
  the numerator of the step, unlimited laps repeat a state, and the
  count of integers in a short interval of section 1 fails for
  unbounded denominators.

**It does not give** the power saving. No estimate of $E_{9/4,32}(H)$
is proved for large $H$; clause (e) is at $L=2$, outside the range of
clause (b). Nothing is asserted at the slope $a_c$. The best bound
proved for every orbit is unchanged by this claim.
