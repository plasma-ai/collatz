---
name: theory/models_computation/L14498_class_transposition_transitivity/_proof
desc: |
  A register counts the cost of testing successive geometric
  sums. Two implementations make reaching a connected terminal
  set equivalent to termination from every positive input.
tags: []
sources: []
created: 2026-12-23T07:13:43Z
updated: 2026-12-23T07:13:43Z
---

# theory/models_computation/L14498_class_transposition_transitivity/_proof

[[theory/models_computation/L14498_class_transposition_transitivity/_index|..]]

We prove the [claim](_index.md) using the arithmetic constructions
of [[theory/models_computation/L14007_six_transposition_finite_orbits/_index|L14007]]
and [[theory/models_computation/L14008_five_transposition_finite_orbits/_index|L14008]].

## 1. Source and orbit graph

There are fixed integers $T\ge2$, odd squarefree $d\ge3$ and
$J\ge1$ with the following property. Put
$$
 r_j=\frac{T^j-1}{T-1}.
$$
Given $k\ge1$, start at any positive integer $x$. Find the least
$j\in\{1,\ldots,J\}$ such that $d\mid r_j x$. Halt if there is
none. Otherwise restart at
$$
 x'=T^j x+k r_j x/d. \tag{1}
$$
Deciding halting from **every** positive $x$ is $\Pi^0_2$-complete.

We use the
[[research/models_computation/ct_finite_orbits/six_generators|geometric search proof, Sections 1 to 3]]
with its
[[research/models_computation/ct_finite_orbits/five_generators/coefficient|single-coefficient modification]].
The first converts uniform FRACTRAN halting
([[../library/endrullis_grabmayer_hendriks_2009_fractran_productivity/_index|Endrullis, Grabmayer and Hendriks, Theorem 2.2]])
to counter programs and encodes states and cases by prime factors.
Every infinite run eventually alternates one state marker and one
case marker. The second proof uses a fixed bounded simulation,
loading the program number plus three at one case. Its choice of
$k$ is one modulo the cube of each prime of $d$. At the special
data prime it prescribes additional digits to produce exactly
that load. This preserves the marker argument on arbitrary
initial integers. We use this intermediate result about (1)
directly. The two constructions below are effective in $k$.
They produce finite lists using integer arithmetic and
exponentiation, with no bound required on the output length.

Canonical residues make every swap preserve the nonnegative
half-line, since both entries have parameter $t\ge0$ there.
Support membership is decidable by testing the generators.
Full support is decidable by testing one common period of the
moved sets. For every pair of supported nonnegative integers
one asks for a finite word sending the first to the second.
This gives $\Pi^0_2$ membership, including for the families
specified by $k$.

Include the swap $P=\tau_{0(2),1(2)}$, giving full support.
Identify $2i$ and $2i+1$ with a vertex $i$. A directed formula
$i=a+mt\to b+nt$ between canonical progressions specifies
$$
 \tau_{2a(2m),(2b+1)(2n)}.
$$
The resulting graph is used **undirected**. Its components
lift to the orbits since $P$ connects the two copies of each
vertex. We will exhibit a connected terminal set and an
invariant on edges, namely whether the simulated forward
computation reaches that set. We also show how to follow
each forward step by an actual path.

## 2. Cost of a search

In both constructions the registers $E,A,B,U,Q$ are
nonnegative integers. Define
$$
 G=k(r_J+1)+dT^J .
$$
At the start of a search the registers are
$(E,x,0,0,0)$ with $x\ge1$. Each trial scans all units of $A$.
One scan removes one unit of $A$, adds $T$ to $B$, and costs
one unit of $E$. If $U>0$ decrease it by one. Otherwise set
$U=d-1$ and increase $Q$ by one. At the end of the trial
charge one more unit of $E$. On failure ($U>0$) transfer
all $B$ to $A$ and try again, retaining $U,Q$. On success
($U=0$) exchange each unit of $Q$ for $k$ units of $B$ and
$G$ units of $E$. Transfer all $B$ to $A$ and start a fresh
search. The first construction charges the last unit after
the exchanges, the second just before. The registers must
cover each charge when it occurs.

At the end of trial $j$, up to and including the first
success, there have been
$r_j x$ scans. Indeed the successive lengths are
$x,Tx,\ldots,T^{j-1}x$. The updates give
$$
 Q=\lceil r_j x/d\rceil,\qquad U=dQ-r_j x
$$
before any exchanges. Thus the first success occurs at the
least divisible index, initially with no bound $J$ imposed.
At success $Q=r_j x/d>0$, the next initial value is (1),
and the next $E$ is
$$
 E'=E-r_j x-j+GQ.
$$
Writing $H=E-r_J x$ at search starts, and similarly $H'$,
we obtain
$$
 H'-H=kQ-j,\qquad
 (H'-x')-(H-x)=-j-(T^j-1)x. \tag{2}
$$
Here $(T^J-1)r_j=(T^j-1)r_J$. These identities apply even
for $j>J$.

Suppose an infinite computation makes infinitely many such
restarts. Then $x$ grows without bound and $H-x$ stays
bounded above by its first value $D$. To complete the scans
of trial $J+1$ before any exchange would require
$$
 E\ge r_{J+1}x+J=(r_J+T^J)x+J.
$$
This contradicts $E\le(r_J+1)x+D$ for large $x$. Thus a
tail follows (1) with its cutoff and gives a nonhalting input.

Conversely, multiply a nonhalting input of (1) by $Jd+1$.
This preserves the selected indices and scales all iterates
since the factor is coprime to $d$. Start with $H=J+1$.
The scans and trial endings through success use at most
$r_J x+J$ units, leaving at least one even if all charges
precede the exchanges. Since $Q\ge x/d\ge J$ at success,
(2) preserves $H\ge J+1$. This computation can run forever
with positive $E$ in either construction.

## 3. Eleven swaps

Write $y=i+1$ on the contracted nonnegative graph. Use
the valuations of $y$ at
$$
 (2,23,19,7,13,17)\quad\text{as}\quad(E,\phi,A,B,U,Q)
$$
respectively. Besides $P$, include the swaps
$\tau_{0(2),5(6)}$, $\tau_{0(2),9(10)}$ and
$\tau_{0(4),5(8)}$. They implement multiplication by three
and five on all $y$ and the map $y\mapsto 2y+1$ on odd $y$.

All odd $y$ are connected. Write $D(y)=2y+1$ on these
arguments. For $y>1$ divide by three if possible, and
otherwise use $D^{-1}$ if $y\equiv3\bmod4$. For
$y\equiv1\bmod12$ use $D$ then divide by three. In the
remaining case $y=12t+5$, use the path
$$
 y\to36t+15\to72t+31\to144t+63
 \to48t+21\to16t+7\to8t+3 .
$$
The moves are multiplication by three, twice $D$, two
divisions by three and $D^{-1}$. Every case reaches a
smaller positive odd value, giving the assertion by induction.

### The seven remaining swaps

All rows require $E>0$. A plus sign in a guard means positive.
A transfer moves one unit. Unlisted registers stay unchanged.

| Row | Further guard | Changes |
| --- | --- | --- |
| 1 | $\phi+, A+, U=0$ | $E-1,A-1,B+T,U+(d-1),Q+1$ |
| 2 | $\phi+, A+, U+$ | $E-1,A-1,B+T,U-1$ |
| 3 | $\phi+, A=0, U+$ | $E-1,\phi-1$ |
| 4 | $\phi+, A=0, U=0, Q+$ | $E+G,B+k,Q-1$ |
| 5 | $\phi+, A=0, Q=0$ | $E-1,\phi-1$ |
| 6 | $\phi=0, B+$ | $B\to A$ |
| 7 | $\phi=0, B=0$ | $\phi+1$ |

For each row take $h$ the product of primes with positive
guards, including two, and $l$ the product of primes with
zero guards. Multiply $h$ by the prime powers of the changes
to get $h'$, integral because every decremented register has
a positive guard. Use the contracted formula
$$
 y=h(1+lt)\ \longrightarrow\ h'(1+lt).
$$
The residues in $i$ are $h-1,h'-1$ modulo $hl,h'l$.
In order, the seven values of $l$ are
$13,1,19,247,323,23,161$. Each edge realizes its register
change. Conversely, on any guarded input $y/h$ is a unit
modulo $l$. Multiplying by suitable nonnegative powers of
three and five puts this quotient in the class of one
without changing any register.

Here is an explicit verification of that last step. Each
$l$ divides a product $pq$ in the table. Three generates
the units modulo $p$, and $w=5\cdot3^{-e}$
is one modulo $p$ and generates the units modulo $q$.

| $p$ | $q$ | $e$ | $w\bmod q$ | order of $3\bmod p$ | order of $w\bmod q$ |
| --- | --- | --- | --- | --- | --- |
| 19 | 13 | 4 | 6 | 18 | 12 |
| 19 | 17 | 4 | 3 | 18 | 16 |
| 7 | 23 | 5 | 11 | 6 | 22 |

For each order $m$, raise the entry to $m$ and to $m/s$
for each prime $s\mid m$. Only the first power gives one.
After matching the first coordinate by three, powers of $w$
match the second. Negative powers can be replaced by positive
ones in the finite group. Projection gives the assertion
for every listed divisor.

The seven pairs $(h,l)$ are distinct and $h>1$. The even
source progression determines both numbers. Its first
element is positive, whereas the three auxiliary swaps
and $P$ all start at zero and have different targets.
All moduli use only the stated eight primes.

### Arbitrary starts and both directions

At $E=0$ stop. For $E>0$ the table gives a unique next
tuple. The only overlap is rows 3 and 5, with identical
changes. The property of eventually reaching $E=0$ is
therefore constant across every table edge in either
direction. The auxiliary moves preserve the tuple or stay
inside $E=0$.

An infinite forward run must use row 4 infinitely often.
Otherwise $E$ eventually never increases, so rows 1, 2,
3 and 5 occur only finitely often. Rows 6 and 7 alone
exhaust $B$ and set $\phi=1$, then cannot continue.
Each consecutive use of row 4 decreases $Q$, so each
block of these moves ends. At its end $A=U=Q=0$, $B>0$
and $\phi>0$. Row 5 exhausts $\phi$, row 6 transfers $B$
to $A$ and row 7 sets $\phi=1$. This yields exactly a
search start of Section 2 with positive $x=A$.

From then on each scan uses row 1 or 2. Failure uses row 3,
success exhausts $Q$ by row 4 then uses row 5. Either trial
ending reduces $\phi$ from one to zero, enabling the transfer
and reset. Section 2 now applies. Under uniform halting every
tuple reaches $E=0$, and every step can be followed by a path,
so all nonnegative integers are connected. A nonhalting input
gives the infinite run of Section 2 with $\phi=1$ initially.
Its tuple is realized by the product of its register prime
powers. The edge invariant separates it from the odd $y$.

Only row 4 depends on $k$. Here $h=2\cdot23\cdot17$,
$l=247$ and $h'=2^{G+1}23\cdot7^k$. The target in the
original integers has the claimed form with
$$
 C=2^{r_J+1}7,\qquad \beta=2^{dT^J+2}23,\qquad
 \gamma=247\beta .
$$

## 4. Sixty-eight swaps with two primes

Write
$$
 i=16(y-1)+q,\qquad 0\le q<16,\qquad y\ge1,\qquad
 a=v_2(y),\quad b=v_3(y).
$$
Here $q$ is a control state. For a formula taking
$y=mt+s$ in state $q$ to $y'=nt+u$ in state $q'$, with
$1\le s\le m$ and $1\le u\le n$, the residues in $i$ are
$16(s-1)+q$ and $16(u-1)+q'$ modulo $16m,16n$.
This specifies one swap by Section 1. Formulas written
with both residues zero in $y,y'$ use $t+1$ on both
sides in place of $t$.

State 0 is terminal. Two rows there take $y=2t+1,2t+2$
respectively to $t+1$ in the same state. Thus all its
vertices are connected by descent. A single swap
$\tau_{14(16),1(32)}$ takes the even copies of states
7 and 15 into the odd copy of state 0. Indeed these source
copies are $14,30$ modulo 32, and $32t+1$ represents
$(0,t+1)$ on the odd side.

### Tables and progressions

Put $C_0=21\cdot2^{d-1}$ and $W=5^G7^k$.
In the first table, while $a\ge p$, stay in the state and
replace $(a,b)$ by $(a-p,b+1)$ using $2^p t\to3t$ in $y$.
For each remaining $a=r<p$ take the indicated exit
$(r',q')$ by $2^r(2t+1)\to2^{r'}(2t+1)$. Each such exit
leaves $b$ unchanged.

| $q$ | $p$ | Special exit | All other $r$ |
| --- | --- | --- | --- |
| 1 | 5 | $r=0\to(0,6)$ | $(0,0)$ |
| 2 | 11 | $r=0\to(0,8)$ | $(r,9)$ |
| 3 | 2 | $r=0\to(0,10)$ | $(C_0,11)$ |
| 4 | 6 | $r=3\to(W,13)$ | $(r,12)$ |
| 5 | 7 | $r=0\to(0,14)$ | $(r,10)$ |

In the second table, while $b>0$, stay in the state and
replace $(a,b)$ by $(a+l,b-1)$ using $3t\to2^l t$.
At $b=0$ change state with $y$ unchanged on the two
classes $3t+1,3t+2$. In states 6 and 14 use instead
the four classes $1,2,4,5$ modulo six and divert the
two odd classes to 0. This diverts precisely $a=b=0$.

| $q$ | $l$ | Ordinary destination |
| --- | --- | --- |
| 6 | $1$ | 2 |
| 8 | $7^{T-1}$ | 3 |
| 9 | $11$ | 4 |
| 10 | $7$ | 1 |
| 11 | $2C_0$ | 1 |
| 12 | $6$ | 5 |
| 13 | $2W$ | 4 |
| 14 | $11$ | 5 |

All moduli use only two and three. Large values in the
tables occur as exponents. The loops and exits partition
each state's even copy, since the first test partitions
by $a\ge p$ or the exact value $a<p$ and the second by
divisibility by three with just the indicated refinements.
Together with the three rows for states 0, 7 and 15 this
partitions the even integers. The progression description
is periodic, so checking the partition on nonnegative
integers suffices on all of $\mathbb Z$. In particular
the source sets are distinct. Counting $P$ gives
$$
 1+2+1+(6+12+3+7+8)+(6\cdot3+2\cdot5)=68.
$$
Only the state 4 exit with $r=3$ and the state 13 loop
have targets depending on $k$. Their sources are fixed.

### Synchronization

At $a=b=0$ the first table takes its $r=0$ exit.
The second takes the stated zero exit or diversion.
For all states of the two tables these paths are covered by
$$
 2\to8\to3\to10\to1\to6\to0,\qquad
 9\to4\to12\to5\to14\to0,\qquad
 11\to1,\quad13\to4 .
$$
For $a+b>0$, all loops finish by exhausting their tested
quantity. In the first table, unless going to 0, an exit
preserves positivity of $a+b$. If a positive remainder
is the only nonzero quantity, its replacement is positive.
The second table returns with $a>0,b=0$ since $l\ge1$.
Thus from any active state we reach 0 or a first-table
entry with $a>0,b=0$ in finite time. The cofactor of $y$
prime to six has no effect on these tests.

### Register calculation

At such an entry use the valuations of **$a$** at
$2,3,5,7,11$ as $U,Q,E,B,A$ respectively. A complete
visit to a first-table state and its selected second-table
state, unless terminating, takes
$$
 a\longmapsto r'+l\lfloor a/p\rfloor
$$
and restores $b=0$. This gives the following calculations.

- State 1 goes to 0 if $E=0$. Otherwise it divides $a$
  by five, spending one unit of $E$, and goes to 2.
- At $A>0$ state 2 multiplies $a$ by $7^{T-1}/11$
  and goes to 3. At $A=0$ it restores $a$ and goes to 4.
- State 3 multiplies $a$ by $7/2$ if $U>0$ and by
  $C_0$ if $U=0$. In both cases it goes to 1.
  Combined with the positive-$A$ exit of 2, this adds
  $T$ to $B$, removes one from $A$ and updates $U,Q$
  as in Section 2.
- State 4 has remainder three exactly at $U=0,Q>0$.
  There $a=6t+3$ becomes $W+2Wt=Wa/3$ and returns
  to 4. This exchanges one unit of $Q$ for $k$ of $B$
  and $G$ of $E$. Every other remainder restores $a$
  and goes to 5.
- State 5 multiplies $a$ by $11/7$ while $B>0$,
  returning to 5. When $B=0$ it restores $a$ and
  returns to 1. This transfers all $B$ to $A$.

Any extra factor of $a$ prime to $2310$ persists and does
not affect the updates. Entries into 4 and 5 finish their
loops because $Q$ and $B$ respectively decrease. Thus
even starting partway through a computation, a nonterminating
path must visit 1 infinitely often. Each such visit costs
one unit of $E$, and only the exchanges at 4 increase $E$.
There must be infinitely many blocks of exchanges. After
the first entry to 1, any such block begins with $A=0$
and $U=0$, finishes with $Q=0$ and $B>0$, and leads
through 5 to 1 with a fresh positive $x=A$.

These are precisely the search starts of Section 2.
Here the visit to 1 just before state 2 sees $A=0$
pays the end charge before any exchanges. An infinite
run therefore implies a nonhalting input of (1).
Conversely the nonhalting computation of Section 2 is
realized in state 1 by starting with
$a=5^E11^x$ and $y=2^a$. It stays out of 0.

There is exactly one outgoing row per contracted vertex
and state 0 is closed. Hence reaching state 0 has the
same truth value at the two ends of each undirected edge.
The connectedness of state 0 now proves transitivity
exactly in the uniform halting case.

## 5. Larger counts

To add one generator, replace $P$ by its restrictions to
even and odd indices $i$. Repeat on any one resulting
piece by splitting its progression parameter into even
and odd values. Each piece swaps $2i$ and $2i+1$ on a
dyadic progression of $i$, so is canonical. The pieces
are disjoint and have slope one. In Section 3 no other
row has slope one, as the register changes are nonzero
and the three auxiliary slopes are $3,5,2$. In Section 4
every loop, each state 0 row and the combined row from
7 and 15 change the modulus. Every remaining row changes
the state, whereas the two copies paired by $P$ have
the same state. This proves distinctness after any splits.

The new swaps have exactly the old edge union and recover
the original pairing by their product. Thus support and
the entire orbit relation are unchanged. Equality of the
generated groups is neither needed nor asserted. All
added pieces are fixed independently of $k$. This gives
the stated counts for every larger fixed $K$.
