---
name: theory/models_computation/L14001_small_universal_maps/derivation/reset14
title: Reaching 1 at modulus 14
desc: |
  One transfer loop handles halving and two floor operations. Every
  input outside the reset class increases. The only cycle is 1 and its
  basin is computably enumerable complete.
tags: []
sources: []
created: 2026-12-17T19:56:21Z
updated: 2026-12-17T19:58:07Z
---

# Reaching 1 at modulus 14

[[theory/models_computation/L14001_small_universal_maps/derivation/_index|..]]

[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/separation|separation]]: At a prime absent from the modulus, progressions with opposite
answers separate at finite precision. The full sets at 14 force both
primes, even allowing errors of density zero.

[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/word|word]]: A marked word stores the finite control. The lowest three bits
select an operation. A failed B switches the next action, and the
terminal A gives an exact subtraction.

***

**Theorem.** There is an effectively specified map $f$ of the positive integers,
rational affine on each residue modulo 14, with
$$
 f(n)=1\quad(n\equiv1\pmod {14}),\qquad f(n)>n\quad(n\not\equiv1\pmod {14}),
$$
such that reaching 1 is computably enumerable complete and divergence to
infinity is its complement. Only the starting integer varies.

The main change from
[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/_index|the reset at 15]]
is the program. We store it in a rotating binary word. Two operations on that
word use floors. A single loop can implement the return from both floors and
from halving. It can even serve as the transition from the halving subtraction
to the return loop itself. The lowest three bits of the simulated integer select
the operation. They will be read one at a time on three pairs of residues.

The intermediate variable $X$ is an exponent parameter. No floor or examination
of its digits occurs directly in a row of the final map.

## 1. The program to simulate

Use the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/word|rotating program]],
including its terminal A signal. In particular $6\mid m$, $L=2^m-1$, $M=4L$, and
$c_A,c_B$ are positive odd numbers. We use the following four operations,
stopping at the specified A signal.

| $X$ | New value |
|---|---|
| even | $X/2$ |
| $1\bmod4$ | $(X+L)/2$ |
| $3\bmod8$ | $X+c_A+K_A\lfloor336X/M\rfloor$, with $K_A=M/2$ |
| $7\bmod8$ | $X+c_B+K_B\lfloor X/(13M)\rfloor$, with $K_B=M(\Lambda-13)$ |

Both active results are even. The next operation halves them, so the two
operations together perform exactly the update in the linked proof. The program
takes a computable input $X$ and has a fixed signal $X_h$ reached exactly on the
halting computations of a universal program. We use the exact subtraction test
there, without ever comparing the integer to $X_h$.

Use scale $U=12$ and set
$$
 b_A=UM/336=L/7,\quad b_B=13UM,\quad
 \delta_A=90 b_A-U X_h,\quad \delta_B=2.
$$
At an active operation $i$, subtract $b_i$ from $UX+\delta_i$ until the first
nonpositive remainder. Let $n$ be the number of subtractions and
$d=b_i n-UX-\delta_i$ the depth. On every legal input $n$ is one plus the
corresponding floor. For B this follows from $0<\delta_B<U$. For A it follows
from the separation of the fractional parts in the program proof. In fact
$0<\delta_A<b_A$, the fractional part at the halt signal is in $(.332,.334)$,
and all other A fractional parts are below $.251$.

* On ordinary A, including the special correction after a failed B, $n$ is odd.
  Since $b_A$ is an odd multiple of 3 and $6\mid\delta_A$, we have $0<d<b_A$ and
  $d\equiv3\bmod6$.
* At the halt signal $n=90$ and $d=0$.
* On B we have $0<d<b_B$ and $d\equiv4\bmod6$.

The starting register and the program word can be taken from a fixed universal
machine with a many-one complete halting problem. The
[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/word|virtual program]]
uses register primes at least 7. The extra factor $10G$ of the rotating program
is coprime to these primes.

## 2. Scalar conventions and the table

We first use a coordinate $y$ before a final translation. Choose
$$
 k>\max(b_A,b_B,3),\qquad s=k+1,\qquad
 a=k+6j
$$
with $j>0$ large enough to make all three biases $h_i$ below positive. Set
$w_A=0,w_B=1$ and
$$
 \begin{aligned}
 W_i&=s(b_i+U K_i),&
 h_i&=s(a-k+U c_i-\delta_i-U K_i)+w_i\quad(i=A,B),\\
 h_H&=s(a-k)+s+1-k.
 \end{aligned}
$$
For the two passive entries let $b=0$ or $L$. H will subtract $2U$ per turn from
$U(X+b)$ and add $sU$ units to scratch. Thus it makes precisely $(X+b)/2$ turns,
always ending exactly at zero.

Let $I>14$ be 1 modulo $7\cdot2^{k+3}$, and write $D_0=14/I$. The normalizing
row divides by $D_0$. All rows described as padded use $D_0^N$ times the
displayed affine formula, with the same sufficiently large $N$ specified below.
The table uses columns modulo 7 and parity of $y$.

| | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| even | normalize | enter H, $b=0$ | A helper | enter H, $b=L$ | B helper | B loop | enter A |
| odd | transfer, also H exact | first bit removed | A loop | second bit removed | reset | H loop | enter B |

A visit to a center $o$ carries the scalar
$$
 y=o+7^x 2^v\mu
$$
with $\mu$ a positive rational unit at 2 and 7. We use $x$ for the working
exponent and $v$ for scratch. Some formulas describe intermediate rational
coordinates. The raw scalar orbit consists entirely of positive integers after
translation.

For a slope $S=7^u2^v P$ with $P$ a unit at both primes, define its two factors
$$
 [S]_2=7^{u-v}P\pmod{2^{k+3}},\qquad [S]_7=2^{v-u}P\pmod7.
$$
They multiply under composition. These are the factors by which the two units
$$
 m_2=7^{x-v}\mu\pmod{2^{k+3}},\qquad m_7=2^{v-x}\mu\pmod 7
$$
change when the data term is multiplied by $S$. Each factor of $D_0$ or its
inverse has both factors 1. With the valuations $u,v$ fixed, the two factors of
a slope can be prescribed independently by CRT on $P$.

At a return to the decision point our invariant is
$$
 y=C+7^{a+UX}\mu,\qquad
 m_2=-C V^X\pmod{2^{k+3}},\quad m_7=-1\pmod 7,
 \qquad V=1+2^k. \tag{1}
$$

## 3. The centers and the rows

The transfer row uses the padded formula
$$
 T(y)=C+S(y-C),\qquad S=7\cdot2^{-s}P_T,\qquad
 [S]_2=1,\quad [S]_7=3 .
$$
Choose $C>0$ with $v_7(C)=k$ and
$$
 C/7^k\equiv-1\pmod 8,\qquad C/7^k\equiv2^k\pmod7 .
$$
The centers for the three subtractions are
$$
 o_H=C+(D_0^{1-k}-1)C/S,\qquad
 o_i=2^{w_i} C/(7^k P_i)\quad(i=A,B).
$$
Here $P_A,P_B$ are positive integer units at both primes. Choose them so
$o_A\equiv2$ and $o_B\equiv5\bmod7$. This is possible by the prescribed value of
$C/7^k$. Thus $o_A$ is odd and $o_B$ is even. The two helpers are the unpadded
multiplications
$$
 G_i y=7^k 2^{-w_i} P_i y\qquad(i=A,B).
$$
In particular $G_i o_i=C$ and $[G_i]_7=1/o_i\bmod 7$. The B helper is used only
on even integers.

The H center is odd since $s+1-k>0$. At 7 its residue is
$$
 o_H\equiv 2^{s+1}/P_T=1/3=5\pmod7.
$$
The following identity will take care of the exact H exit.
$$
 D_0^{k-1}T(o_H)=C. \tag{2}
$$

The three subtraction loops are the padded formulas $o_i+S_i(y-o_i)$. Use the
slopes and factors
$$
\begin{array}{c|c|cc}
 &S_i &[S_i]_2 &[S_i]_7\\ \hline
 H &7^{-2U} 2^{sU} M_H& V^{-1}& 1\\
 i=A,B &7^{-b_i} 2^{W_i} M_i & V^{K_i}&1
\end{array}
$$
where the $M_i$ are positive integer units at 2 and 7.

### Reading the bits

From (1) take $k$ normalizations. The result $y_0=y/D_0^k$ satisfies
$$
 y_0\equiv 1\pmod7,\qquad
 y_0\equiv -I^k(C/7^k)X\equiv X\pmod 8 .
$$
Indeed $V^X\equiv1+2^kX\bmod 2^{k+3}$ and at $v=0$ the data term is $m_2$ modulo
that precision. In particular all $k$ divisions are possible and the 7-order
before them was exactly $k$.

Use the following unpadded rules on the two designated odd cells.
$$
 B_1(z)=9(z-1)/2+24,\qquad B_2(z)=9(z-1)/2+4.
$$
The first takes column 1 to 3 and the second takes 3 to 6. Each reads off an odd
low bit and shifts right, preserving the required lower bits of the quotient.
More precisely $B_1(y_0)\equiv (X-1)/2\bmod4$ and
$B_2(B_1(y_0))\equiv(X-3)/4\bmod2$ on their respective paths. These give exactly
the four entries in the table.

### Entries

Put $R_0=C/D_0^k$, $R_1=B_1(R_0)$, $R_2=B_2(R_1)$. After $j=0,1,2$ bit removals
the displacement from $R_j$ is the original data term multiplied by
$$
 Q_j=(9/2)^j D_0^{-k}.
$$
An entry row is the padded formula
$$
 o_i+(S_{\rm in}/Q_j)(y-R_j), \tag{3}
$$
using its own slope $S_{\rm in}$. This specifies the slope from the decision
point before normalization. Choose a positive integer unit multiplier in each
slope with the following powers and factors. Use $j=0,1$ respectively for the
two H entries, and $j=2$ for A and B.
$$
\begin{array}{c|c|cc}
 &S_{\rm in} &[S_{\rm in}]_2 &[S_{\rm in}]_7 \\ \hline
 H,\ b=0,L &7^{Ub-a}2^{h_H}P & V^b &5\\
 A &7^{\delta_A-a}2^{h_A}P & V^{c_A-K_A}/[G_A]_2 &-2\\
 B &7^{\delta_B-a}2^{h_B}P & V^{c_B-K_B}/[G_B]_2 &-4
\end{array}
$$
The three entry $m_7$ values are therefore $-5,2,4$ respectively.

## 4. The returns

At ordinary subtraction visits the working and scratch exponents are both
positive. The center determines the cell, and after each padded turn $N$
normalizations implement the displayed formula as long as the working exponent
stays nonnegative. A positive working exponent and a positive scratch exponent
select the appropriate loop again.

### Halving

H starts with $x=U(X+b)$ and $v=h_H$. Write $X'=(X+b)/2$. At exact exhaustion
$x=0$, $v=h_H+sUX'$, and $m_7=-5$. Thus the current scalar is odd and in column
$5-5=0$. It takes the transfer row, now followed by $N-(k-1)$ normalizations. By
(2) this gives center $C$, working exponent $k$, and scratch
$$
 h_H+sUX'+k-1-s=s(a+UX'-k).
$$
Both factors of the effective slope are those of $S$. Each further transfer turn
adds 1 to $x$ and subtracts $s$ from $v$. Until scratch is zero, the scalar is
odd and divisible by 7, as required. After $a+UX'-k$ turns we have the exponents
of (1) with $X'$. The new markers are
$$
 m_2=-C V^{X+b-X'}=-C V^{X'},\qquad
 m_7=(-5)3^{1+a+UX'-k}=-1\pmod7 .
$$
Here $6\mid a-k$ and $6\mid U$.

### The two floors

On an active branch $i$ start at $x=UX+\delta_i$, $v=h_i$. Write
$$
 X'=X+c_i+K_i(n-1).
$$
On the last subtraction, take only $N-d$ normalizations. The raw coordinate is then
$$
 D_0^d o_i + 2^{h_i+W_i n+d} I^{-d}\mu',
$$
where $\mu'$ is the current unit. For positive depth this is even, and its
column is the current $m_7$, namely 2 for A or 4 for B. Indeed the data now has
working exponent zero and the powers of $D_0$ preserve the factors. It takes the
correct helper. At depth zero only A can occur. Its center is odd and its column
is $o_A+2=4\bmod7$, so it resets.

For $d>0$, apply $G_i$ and normalize $d$ times. The center is now $C$. The new
working exponent is $k-d>0$ and the scratch is
$$
 h_i+W_i n-w_i=s(a+UX'-k+d). \tag{4}
$$
This follows by substituting $d=b_i n-UX-\delta_i$. Thus $a+UX'-k+d$ transfer
turns bring the exponents back to (1). The two-adic marker is
$$
 -C V^X V^{c_i-K_i}[G_i]_2^{-1} V^{nK_i}[G_i]_2=-C V^{X'}.
$$
The marker at 7 is, for the two cases respectively,
$$
 (2/2)3^d=3^3=-1,\qquad (4/5)3^d=(4/5)3^4=-1\pmod7 .
$$
This proves the entire induction. In all uses of normalization, the intermediate
expressions with divisions still due are divisible by 14. Indeed the desired
final expression is integral at 2 and 7, and each outstanding factor of $D_0$
adds one to both orders. The only possible denominator of the next actual
normalization on integers is 14. No off-prime denominator occurs in an actual
scalar iterate.

## 5. Integral coefficients and positivity

Here is an order of choice avoiding any denominator or size assumption on the
centers. Fix all exponents, then $I$, then $N$ sufficiently large. All
valuations at 2 and 7 of slopes are already specified. The centers $o_i,C$ are
integral at both primes. $R_j$ has orders at least $-k-j$ at 2 and at least zero
at 7. Thus choose $N>k+3$ so large that multiplication by $14^N$ clears the 2-
and 7-parts of the denominators in every padded slope and intercept, including
(3), and $N$ exceeds every depth.

First choose $P_A,P_B$ as above. Choose $P_T,M_i$ and the four entry multipliers
to be arbitrarily large in their prescribed CRT classes, all divisible by
$9^2 I^{N+k}$. This extra divisibility is prime to 14 and can be imposed with
the two unit conditions. In particular the slopes $D_0^N S_{\rm in}/Q_j$ have no
remaining denominators away from 2 and 7. Make all raw slopes greater than 1.
Now $C$ is free up to its specified residues. All $o_i$ are fixed rational
multiples of $C$, so one can choose $C$ divisible by an arbitrarily large
specified factor coprime to 14. Use this to make the three centers integers and
clear all remaining denominators of the padded intercepts away from 2 and 7. In
(3) the part of $R_j$ independent of $C$ is dyadic and the raw slope is already
integral. This proves integrality of all the padded rows. The three other kinds
of nonreset rows (normalization, bit removal and helpers) are integral on their
assigned classes and have slopes greater than 1.

Finally translate the scalar by $y=z+J$ with $J$ sufficiently large and
$J\equiv10\bmod14$. The odd column-4 reset is then the class $z\equiv1\bmod14$.
Define $f(z)=1$ on it and $f(z)=g(z+J)-J$ on every other class, where $g$ is the
indicated raw rule in the table. All thirteen nonreset slopes exceed 1, so we
can ensure $f(z)>z$ on all their positive inputs. This is a total
positive-integer map with the asserted modulus.

For the desired initial $X$, choose a positive integer $\mu$ satisfying the two
unit congruences (1) by CRT, large enough that $z=C+7^{a+UX}\mu-J>1$. This is a
computable choice. Every program step takes a finite positive number of raw
iterations. Exactly the halting simulations reach the reset, and all other
simulated orbits increase without bound. Reaching 1 is computably enumerable by
iteration. On the entire domain every orbit either reaches 1 or tends to
infinity, proving both assertions.

The class of 1 modulo any affine modulus intersects the reset class infinitely
often. Its affine rule must therefore be constant 1. Since no other class modulo
14 sends a positive integer to 1, that modulus is divisible by 14. Changing the
reset to the identity preserves divergence. In that variant the same argument
uses the unique row of slope one.

## 6. A fixed sequence of seeds

For any computably enumerable set $S_0\subseteq\mathbb N_0$, we can take a
single map as above and fixed integers $A,B,D,E$, with $B,D,E>0$, so that
$$
 z_j=A+B\,7^{D\,2^{Ej}}>1,\qquad
 z_j\text{ reaches }1\ \Longleftrightarrow\ v_7(j)\in S_0
 \qquad(j\ge1). \tag{5}
$$
In particular take $S_0$ computably enumerable complete and $j=7^i$ to reduce
membership of $i$ to one starting point. The constants are unrelated to the
labels A and B.

Use the prime 7 for the unary input counter of the virtual program. Prepend
instructions clearing every other work counter, and then run the counter
simulation for $S_0$. Start at the first test pass, which requests A and has a
positive first virtual counter. The first operation of the rotating program will
be an ordinary A, followed in our table by an even H. The finite program is
fixed before all the subsequent parameters. With $G,T,K$ now the constants of
the rotating program, initialize its virtual register as
$$
 z=10G\cdot 2^{k+3} j .
$$
All incidental factors of $j$ at the other work primes are erased by
initialization. We have $7\nmid 10G$. The initial virtual counters are $(2z,0)$,
so the starting rotation budget is $100GTK\cdot 2z=E j$. The initial marked word
$q$ is fixed and the first program integer is
$$
 X_j=q+M2^{Ej}.
$$
Consequently $X_j$ is constant modulo $2^{k+3}$. The two congruences for $\mu$
in (1) are independent of $j$. At 2 this uses that the order of an odd unit
modulo $2^{k+3}$ divides $2^{k+2}$, and at 7 it uses $3\mid U$. Choose one large
positive integer lift $\mu$. This gives (5) with
$$
 A=C-J,\qquad B=7^{a+Uq}\mu,\qquad D=UM.
$$


For a complete $S_0$, the indices reaching 1 have noncomputable natural density
$\sum_{i\in S_0}6/7^{i+1}$. Indeed the indices with $v_7(j)=i$ have density
$6/7^{i+1}$ and the tail from $i\ge r$ has upper density at most $7^{-r}$. After
the contributions below $i$ are removed, absence of $i$ leaves at most
$7^{-i-1}$ and presence gives at least $6\cdot7^{-i-1}$. A computable
approximation would decide membership successively. This density concerns
indices $j$ only.

## 7. Recovering the output on entry to the reset class

Use the universal interpreter of the
[[theory/models_computation/L14001_small_universal_maps/_proof|proof of L14001]],
with paired input $i$ and $j=7^i$. For output recovery allow the lift of $\mu$
to depend on $i$. Choose once a prime $p$ outside 2, 7 and the prime divisors of
the numerators and denominators of the thirteen nonreset slopes. Impose also
$\mu\equiv p^i\bmod p^{i+1}$. The Chinese remainder theorem gives arbitrarily
large positive solutions without changing either marker. This separate input
convention leaves the fixed map and the sequence in Section 6 unchanged.

Up to entry to the reset class the displacement from the moving center is
multiplied at each raw step by the corresponding slope. Indeed use the same
affine formulas on the center, along the row sequence of the actual orbit. At
the entries this gives $R_j$ and then the padded $o_i$ by (3). The loop and
helper identities bring the center back to $C$ on each return, including the H
exit by (2). At the terminal A the depth is zero, so the final center is exactly
$o_A$. Every multiplier is a unit at $p$. If $z$ is the positive integer just
before reset, then
$$
 v_p(z+J-o_A)=v_p(7^{a+UX_j}\mu)=i.
$$
For the convention with nonnegative states the decoder first adds one to the
stopped state to obtain $z$.

Simulate the interpreter on the recovered $i$ for at most $z$ counter
instructions. Every instruction consumes at least one iteration and the positive
integer increased strictly before the stop. Thus this bound suffices on every
halting input. Return zero on timeout or if the valuation argument is
nonpositive. This gives a total decoder. Undefined inputs never reach the
stopping class.

The
[[theory/models_computation/L14001_small_universal_maps/evidence/_index|arithmetic checks]]
use a short word and a small table to exercise the switches, the halt and all
fourteen residues.
