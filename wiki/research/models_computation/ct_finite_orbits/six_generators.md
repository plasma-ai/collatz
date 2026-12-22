---
name: research/models_computation/ct_finite_orbits/six_generators
title: Finite orbits of six class transpositions
desc: |
  Five guarded translations search for a divisible geometric sum.
  One parity swap turns them into six class transpositions. Deciding
  finiteness of every orbit is Pi^0_2-complete for each fixed k >= 6.
tags: []
sources: []
created: 2026-12-16T16:33:01Z
updated: 2026-12-16T16:33:01Z
---

# Finite orbits of six class transpositions

***

A canonical class transposition exchanges $r+mt$ with $s+nt$ for
each $t\in\mathbb Z$ and fixes every other integer. Here $m,n>0$,
$0\le r<m$, $0\le s<n$, and the progressions are disjoint. The edges
joining exchanged pairs give an undirected graph. Its components
are exactly the orbits of the generated group.

**Theorem.** For each fixed $k\ge6$, deciding whether every orbit of
$k$ given distinct canonical class transpositions is finite is
$\Pi^0_2$-complete under computable many-one reductions. Orbit sizes
need no common bound.

The reduction uses one number to do two jobs. At the first divisible
geometric sum, its index identifies a counter instruction and the
quotient updates the counters. Five translations implement this
search. To count them as individual transpositions we need just one
more swap, between even and odd copies of the same integer.

## 1. A search with three parameters

Fix integers $T,d\ge2$ and $J\ge1$. Put $r_j=(T^j-1)/(T-1)$. From
$x>0$ find the **least** $1\le j\le J$ with $d\mid r_j x$. If there
is none, halt. Otherwise repeat with
$$
 x'=T^j x+r_j x/d. \tag{1}
$$
Every update strictly increases the input.

We first reduce uniform halting to termination of (1) on every positive
input. Use [[../library/endrullis_grabmayer_hendriks_2009_fractran_productivity/_index|Endrullis, Grabmayer and Hendriks,
Theorem 2.2]] on uniform FRACTRAN halting. For a finite list of positive
fractions, multiply by the first fraction giving an integer and halt if
none does. Halting on every positive integer is $\Pi^0_2$-complete.

Use a finite control and one nonnegative counter for each prime in
the reduced fractions. Add an unused counter if necessary. In the main
state these counters are the exponents of the input. Test denominators
in order by single decrements. Restore a failed test before trying the
next. On success add the numerator exponents and return to the main
state. Halt when all tests fail. Unroll these fixed sequences, recording
partial progress in the state. Outside the main state the control graph
is acyclic, so an arbitrary intermediate start halts or reaches the main
state. Every vector there represents an input, and other primes have no
effect. Thus uniform halting is hard even when a state $s$ and the set
$S$ of positive counters prescribe halt or a new state with changes in
$\{-1,0,1\}$, never decrementing a zero counter.

### Reading valuations

Take $d$ odd and squarefree. At each prime $p\mid d$ prescribe an order
$\ell_p>1$ for $T$ modulo $p$. Let $L$ be the lcm of the orders, coprime
to $d$. Since $T-1$ is a unit at these primes, the first successful
index before imposing the cutoff and its complementary divisor are
$$
 j=\operatorname{lcm}_{p\mid d,\ p\nmid x}\ell_p,\qquad D=L/j
$$
with empty lcm one. When $\ell_p\nmid j$, we have $p\mid x$ and
$p\nmid r_j$. As $dT^j+r_j$ is a unit at $p$, (1) removes exactly one
factor of $p$. When $\ell_p\mid j$ the valuation cannot decrease.

**Programming the increase.** Given units $z_p$ modulo $p^3$ and
elements of the prescribed orders, we can choose one $T$ such that
$$
 \ell_p\mid j,\quad v_p(D-z_p)\le2
 \quad\Longrightarrow\quad v_p(x')-v_p(x)=v_p(D-z_p). \tag{2}
$$
Choose $u>0$ divisible by $\ell_p$ with $uz_p\equiv L\bmod p^3$.
This is possible since $\ell_p$ divides $L$, and $p\nmid u$. Set
$$
 F_i(t)=\bigl(d(t-1)+1\bigr)t^i-1.
$$
An element of order $\ell_p$ is a root of $F_u$ modulo $p$ with
derivative $ut^{u-1}\ne0$ there. Given a root modulo $p^a$, adding
$c p^a$ changes the value modulo $p^{a+1}$ by $c p^a F'_u(t)$.
Choose the next digit successively through $p^4$. Combine all the
lifts by the Chinese remainder theorem and take $T\ge2$.

Now $v_p(T^u-1)=1$ since $F_u(T)$ vanishes modulo $p^4$ and
$v_p(d(T-1)T^u)=1$. Hence $v_p(T^{\ell_p}-1)=1$. Also
$D(j-u)\equiv u(z_p-D)\bmod p^3$, so under (2) the valuation of
$j-u$ equals that of $D-z_p$. In particular $j\ne u$. In
$$
 F_j(T)-F_u(T)=\bigl(d(T-1)+1\bigr)(T^j-T^u)
$$
the right side has valuation $1+v_p(j-u)$. Indeed, in raising
$T^{\ell_p}$ to $|j-u|/\ell_p$, each powering by $p$ increases the
valuation of the difference from one by one and powers coprime to $p$
preserve it, by binomial expansion for odd $p$. This valuation is at
most three, so it is also that of $F_j(T)$. Divide by $d(T-1)$ to
obtain (2) from $x'/x$.

## 2. Encoding the instruction

Index counters by $i$, states by $s$, and the $m$ nonhalting cases by
$v=(s,S)$. Write $f(v)$ for the next state and $\delta_{vi}$ for the
change of counter $i$. Take distinct primes $a_i$, a further odd prime
$h$, and distinct primes $b_s>hA$ where $A=\prod_i a_i$. Use these
prime factors of $d$ and corresponding orders.

| Role | Prime in $d$ | Order |
|---|---|---|
| Counter $i$ | $p_i$ | $a_i$ |
| Auxiliary | $p_*$ | $hA$ |
| State $s$ | $Q_s$ | $b_s$ |
| Case $v$ | $R_v$ | $c_v$ |

The case orders $c_v$ will exceed all $b_s$, be pairwise coprime and
be coprime to $hA\prod_s b_s$. All primes in $d$ are distinct and
coprime to $L=hA\prod_s b_s\prod_v c_v$.

A marker is a state or case prime. Let $H$ be the product of the orders
of the distinct markers dividing $x$, each counted once. Then
$$
 D=He,\qquad e=
 \begin{cases}
 h\prod_{i:p_i\mid x}a_i & p_*\mid x,\\
 1 & p_*\nmid x.
 \end{cases}
$$
Indeed an absent auxiliary prime forces all of $hA$ into $j$. Each
absent marker forces its entire order into $j$ and each present one
leaves its entire order in $D$. With $J=L/(hA)-1$ we have $j\le J$
exactly when $D>hA$, equivalently when at least one marker is present.

### Choosing the orders and primes

For any order $n>1$ we can produce an element of that order modulo
a prime larger than any given bound $M\ge2$. Put $B=n M!$ and take
a prime divisor of the cyclotomic value $\Phi_n(B)$. This value
exceeds one by the product over primitive roots, and $\Phi_n(0)=1$
excludes all primes dividing $B$. The divisor therefore exceeds $M$
and does not divide $n$. Modulo this prime $t^n-1$ has no repeated
root. Its factors $\Phi_r(t)$ for $r\mid n$ cannot share a root,
and any proper order would make $B$ a root of a proper-divisor
factor too. Thus $B$ has order exactly $n$.

Choose $p_i,p_*,Q_s$ in this way above $2+hA\max_s b_s$, making
each larger than earlier choices and imposing also
$$
 Q_s>hA\Bigl(\prod_t b_t\Bigr)2^{(m+1)^2+1}.
$$
Take $z_{p_i}=z_{p_*}=-1$ and $z_{Q_s}=2$.
For each case let $k_{vi}=\mathbf1_{i\in S}+\delta_{vi}$, which
is zero, one or two. Require simultaneously
$$
\begin{aligned}
 c_v&\equiv
 \begin{cases}
  2+Q_t\pmod{Q_t^2} & f(v)=t,\\
  2^{m+1}\pmod{Q_t} & f(v)\ne t,
 \end{cases}\\
 c_v&\equiv
 \begin{cases}
  -1+p_i^{k_{vi}}\pmod{p_i^{k_{vi}+1}} & k_{vi}>0,\\
  1\pmod{p_i} & k_{vi}=0,
 \end{cases}\\
 c_v&\equiv -1+p_*\pmod{p_*^2}.
\end{aligned}
$$
All residues are units. Choose the $c_v$ in sequence, adding the
condition that $c_v$ be one modulo $hA\prod_s b_s$ times all earlier
case orders. This extra modulus is coprime to all the displayed
moduli by induction. Take any sufficiently large positive solution
by the Chinese remainder theorem. This proves the required coprimality
and leaves $L$ coprime to the primes chosen so far.

Finally choose distinct primes $R_v>L$ realizing the orders $c_v$ by
the same cyclotomic argument. Put
$z_{R_v}=b_s h\prod_{i\in S}a_i+R_v$. These are units at their primes.
The product of all the primes in the table gives $d$. Apply (2) to
obtain $T$. Every choice is effective.

## 3. Every infinite run eventually simulates the program

At each update every present marker loses one copy. Call an increase
at an absent marker an emission. We check exactly when this happens.

For absent $Q_t$, let $k,l$ count distinct present case markers
targeting $t$ and targeting other states, respectively. Then
$$
 D\equiv e\Bigl(\prod_{s:Q_s\mid x} b_s\Bigr)2^{k+(m+1)l}\pmod{Q_t}.
$$
The expression on the right is smaller than $Q_t$ since $k+l\le m$.
It equals two precisely when $e=1$, no state marker is present and
a single distinct case marker targets $t$. Indeed $e>1$ forces
$e\ge3$, and $l>0$ forces an exponent at least two. In the matching
case $D=c_v\equiv2+Q_t\bmod Q_t^2$, so (2) adds exactly one copy of
$Q_t$. Otherwise it adds none.

For absent $R_v$ the target $b_s h\prod_{i\in S}a_i$ and $D$ are
at most $L<R_v$. Equality modulo $R_v$ is literal equality. By
coprimality this requires just state marker $Q_s$, the auxiliary
prime present and the positive data set $S$. In this case
$D-z_{R_v}=-R_v$, so (2) again adds exactly one copy. In particular
a halting case emits nothing.

**Intended inputs.** Represent state $s$ and counts $n_i$ by
$x=Q_s p_*\prod_i p_i^{n_i}$, allowing any extra factors prime to
$d$. The first step consumes the state, the auxiliary prime and one
copy of each positive data prime. Absent data primes stay absent by
(2), since $D\le b_s hA<p_i-1$. If no marker is emitted the next
test halts. Otherwise only $R_v$ is present. Now $D=c_v$ and $hA\mid j$.
By (2) the data gain $k_{vi}$ copies, the auxiliary prime gains one,
and $Q_{f(v)}$ replaces $R_v$. The net changes are $\delta_{vi}$.

**Arbitrary inputs.** Total marker multiplicity decreases by the
number of distinct present markers minus the number emitted. At most
one is emitted. On any infinite run this multiplicity eventually
stays constant and positive. Hence each late step has one distinct
marker and emits one of the opposite kind. If this eventual multiplicity
exceeded one, the next step would see two kinds, a contradiction.
Thus single state and case markers alternate. Emitting a case requires
$p_*$ present, and the next step needs it absent to emit a state. Since it loses just one copy, each late state has exactly
one auxiliary factor. This tail is an intended run. Uniform halting
of the given program is therefore equivalent to uniform halting of (1).

## 4. Five translations

For any $T,d,J$ as in Section 1 take eight nonnegative counters. Put
$N=X+Y+Z$ and $W=V+dQ$. Each row adds the displayed changes when
its tests hold and every resulting counter is nonnegative. Put in an
undirected edge for every such move.

| Row | Tests | $\Delta X$ | $\Delta Y$ | $\Delta Z$ | $\Delta V$ | $\Delta Q$ | $\Delta K$ | $\Delta P$ | $\Delta E$ |
|---|---|---|---|---|---|---|---|---|---|
| A | $Z=0$ | $-1$ | $1$ | $0$ | $0$ | $0$ | $-1$ | $-1$ | $0$ |
| B | $X=0$ | $0$ | $-1$ | $1$ | $0$ | $0$ | $0$ | $1$ | $0$ |
| C | $Y=Q=0$ | $T$ | $0$ | $-1$ | $1$ | $0$ | $T+1$ | $T-2$ | $-1$ |
| H | $K\ge d+1$ | $0$ | $0$ | $0$ | $-d$ | $1$ | $-d$ | $d$ | $0$ |
| G | $X=Z=V=K=0,\ P=d-1,\ Y\ge1$ | $0$ | $1$ | $0$ | $0$ | $-1$ | $0$ | $0$ | $r_J+dT^J$ |

Three quantities are constant along every edge,
$$
 I=K-V-X,\qquad D_0=P+V-X-Z,\qquad
 \sigma=E-r_J N+T^J W.
$$
For example C adds $T-1$ to $N$ and one to $W$, so it costs one
unit of $E$ by $(T-1)r_J=T^J-1$.

**Components without growth.** Only $I=0,D_0=d-1$ allows G in
either direction. In any other sector $S=N-(T-1)W$ is constant.
Then $E+W=r_JS+\sigma$ bounds $W$, hence $N$, and the invariants
bound every counter. Each such component is finite.

Fix the remaining sector and $\sigma$, so $K=V+X$ and
$P=d-1+X+Z-V$. Two graph operations expose a unique forward search.

**Remove premature B paths.** Delete vertices with
$X=V=0,\ Q>0,\ Z>0$. Only B edges can touch them. Indeed $Z>0$
excludes A and G, C requires $Q=0$ or in reverse $X\ge T$, and
H requires $V\ge d$ or in reverse $K\ge1$. At fixed $Q,Y+Z$
the deleted vertices form a finite path attached at $Z=0$ by
reversing B. As $Z$ falls, $P=d-1+Z$ suffices for every reverse
step. Each retained vertex has at most one attached path. Removing
them preserves component finiteness in both directions.

**Contract the carry H.** For fixed $(X,Y,Z,W)$ the possible
representatives before deletion satisfy
$$
 V\equiv W\bmod d,\quad 0\le V\le\min(W,d-1+X+Z),
 \qquad Q=(W-V)/d.
$$
The other coordinates are determined. If $X>0$, H joins consecutive
values of $V$. If $X=0$, it joins consecutive positive values but
cannot reach zero because of the extra unit required in $K$. When
$X=0$ and $V=0$ survives with $W>0$, we must have $Z=0$, so the
upper bound is $d-1$ and no other value occurs. For $W=0$ only
zero occurs. Thus these contractions identify finite sets and leave
at most one vertex per quadruple.

Orient all remaining edges by their rows. A, B and C are mutually
exclusive by the zero tests and the positive counters they consume.
G needs $X=Z=0$, $Y>0$ and $W$ a positive multiple of $d$. Its
only representative has $V=0,Q>0$, where B enters a deleted path.
Each row has a unique effect on the quadruple, so every vertex has
at most one successor.

## 5. Why the search controls entire components

Start at $Z=x>0$, $X=Y=W=0$ and first ignore the supply of $E$.
Before each trial $X=Y=0$, $W\le Z$ and $W$ is zero or indivisible
by $d$. We can take $V=W,Q=0$. Use C until $Z$ is empty. Each unit
gives $T$ units of $X$ and one of $V$, increasing $P$ by $T-2\ge0$.
Since $X>0$, H can now reduce $V$ to the least residue modulo $d$.
A moves all $X$ to $Y$ since $K,P\ge X$ at each step.

Together C and A send $(N,W)$ to $(TN,W+N)$. B preserves both.
Thus the $j$th test at $X=Z=0$ has
$$
 Y=N=T^j x,\qquad W=r_j x,\qquad V=W\bmod d .
$$
In particular $0<W\le N$.

* On failure $V>0$. B transfers all $Y$ to $Z$. The positive
  residue and $W\le Z$ allow reverse carries up to $V=W,Q=0$,
  ready for the next trial.
* On success $V=0$. G moves all $Q=W/d$ units to $Y$. Until $Q$
  vanishes, B would enter a deleted path. Now B moves all $Y$ to
  $Z$, returning to a start with precisely the value (1).

For example, with $T=3,d=4,J=2,x=5$ the first test has
$(Y,W)=(15,5)$ with $(V,Q)=(1,1)$. After B, a reverse carry
restores $(5,0)$. At the second test $(Y,W)=(45,20)$ with
$(V,Q)=(0,5)$. Five G steps and the B transfer give $Z=50$.

**Cutoff.** At test $j$ before growth,
$$
 E=(r_J T^j-T^J r_j)x+\sigma=(r_J-r_j)x+\sigma .
$$
Only C consumes $E$. With $\sigma=0$ the reserve therefore funds
exactly the trials through $J$, including the last test at equality.
An infinite run of (1) gives an infinite component because successive
starts strictly increase.

Conversely, an infinite forward path from any vertex must use G
infinitely often. Otherwise only finitely many C steps could remain,
and each A or B step decreases $2X+Y$. Each block of G steps empties
$Q$ and B then transfers all $Y$ to $Z$, producing a start. These
starts tend to infinity since $N$ never decreases and increases at
each G. For fixed $\sigma$, the formula at $j=J+1$ becomes negative
for all sufficiently large starts. A shortage of $E$ can only stop
the unique forward path. Every late start must therefore succeed by
trial $J$, giving an infinite run of (1).

If (1) halts uniformly, every forward path terminates. The endpoints
of an edge have the same terminal vertex, hence so does the entire
undirected component. Its terminal $N$ bounds $N$ throughout, and
$T^J W\le r_J N+\sigma$ bounds $W$. Only finitely many quadruples
remain. Restoring the finite carry sets and the attached finite paths
keeps the component finite.

## 6. Counting individual swaps

For coordinate $i$ choose a distinct prime $p_i$ and put $b_i=p_i^F$
with $F$ a positive common multiple of the $p_i-1$. These symbols
are local to this encoding. We use only that the bases are pairwise
coprime, $p_i\mid b_i$ and $b_j\equiv1\bmod p_i$ for $j\ne i$.
Every nonzero integer has a unique decomposition
$$
 y=u\prod_i b_i^{n_i},\qquad n_i\ge0,\qquad b_i\nmid u
 \quad\text{for every }i.
$$
The signed residual $u$ may contain proper factors of the bases.

Combine all tests on each coordinate, including the lower bounds
needed for decrements. Keep the strongest bound or the compatible
exact value. For each constrained coordinate impose
$$
 n_i=h:\quad y\equiv b_i^h\pmod{p_i b_i^h},\qquad
 n_i\ge h:\quad y\equiv0\pmod{b_i^h}.
$$
The lower bound is equivalent to its congruence. The first congruence
forces equality because the quotient after division by $b_i^h$ is
one modulo $p_i$. For $u=1$ every true equality passes since all other
bases are one modulo $p_i$. Other residuals can only lose edges.

The Chinese remainder theorem gives a single progression $r+m\mathbb Z$
with $0\le r<m$. For the row vector $\Delta$ put
$\mu=\prod_i b_i^{\Delta_i}$. The decrement bounds ensure that the
denominator of $\mu$ divides both $r$ and $m$. Thus $r'=\mu r$ and
$m'=\mu m$ are integers with $0\le r'<m'$. Take one swap per row,
$$
 2r+2mt\longleftrightarrow (2r'+1)+2m't,\qquad t\in\mathbb Z .
$$
Parity separates the two classes. Add the swap $2y\leftrightarrow2y+1$
for all integers $y$.

Contracting these last pairs gives exactly the edges
$y\leftrightarrow\mu y$ on the indicated progressions. Every path
lifts by using the parity swap as needed. Each nonzero edge preserves
$u$ and adds $\Delta$ to the exponents in its forward direction.
Thus each signed residual gives a subgraph of the counter graph, and
$u=1$ gives the whole graph. Zero has at most a loop after contraction
since every multiplier is nonzero. Its original pair is finite.
Expansion into pairs preserves component finiteness in both directions.

The five row vectors are distinct and nonzero. Coprimality of the
bases gives five different even-to-odd slopes, all different from one.
Every source class is nonempty. For $k>6$ replace the parity swap by
$k-5$ swaps, one for each residue of $y$ modulo $k-5$. These distinct
canonical swaps of slope one give the same combined edge set. This
proves hardness for every fixed $k\ge6$.

Finally an integer has finite orbit exactly when some finite set
containing it is closed under the given generators. This certificate
is decidable. Quantifying over all integers and then over certificates
gives $\Pi^0_2$ membership.

## Source and scope

The working note *Finite orbits of six class transpositions* dated
15 December 2026 gives the theorem and the reduction in Sections 1–6.
Its authors and their models are unspecified. The report author
(GPT-6) read the whole argument and rederived the reduction. Two
separate GPT-6 readers checked Sections 1–3 and 4–6 respectively.
They were separate from the report author. Their independence from
the original writers is unknown. These readings carry no verification
record or tier.

The note chooses prime case orders by Dirichlet's theorem in the
displayed reduced classes, larger than all earlier primes. It also
uses that theorem to find primes congruent to one modulo the required
orders. Section 2 here allows composite case orders and supplies the
primes by cyclotomic values. A further GPT-6 reader suggested this
change and the reader of Sections 1–3 checked it. The table also
spells out the three changes determined by the note's invariants.
The [[research/models_computation/ct_finite_orbits/evidence/_index|finite examples]] check the graph
construction separately from the uniform reduction.

This establishes no lower bound on the number of generators needed
for hardness. It leaves three, four and five undecided by this method.
In particular it does not answer
[[problems/class_transposition_groups/kourovka_18_47_three_class_transpositions/_index|Kohl's question for three generators]]
or address transitivity.
