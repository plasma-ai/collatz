---
name: theory/models_computation/L14001_small_universal_maps/derivation/reset14/word
title: A rotating binary program with two floors
desc: |
  A marked word stores the finite control. The lowest three bits
  select an operation. A failed B switches the next action, and the
  terminal A gives an exact subtraction.
tags: []
sources: []
created: 2026-12-17T19:56:21Z
updated: 2026-12-17T19:56:21Z
---

# A rotating binary program with two floors

***

The
[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/_index|table at 14]]
needs a fixed arithmetic program with a recognizable halt. This page constructs
it. Its state is a positive integer $X$. Run the following map until the
terminal A signal described below.
$$
 2F(X)=X+\begin{cases}
 0& X\text{ even},\\
 L&X\equiv1\pmod4,\\
 c_A+(M/2)\lfloor 336 X/M\rfloor&X\equiv3\pmod8,\\
 c_B+M(\Lambda-13)\lfloor X/(13M)\rfloor&X\equiv7\pmod8 .
 \end{cases} \tag{1}
$$
All constants are positive integers. In particular, only the last two rows need
a large division, and each takes just one floor. Both take the input without any
shift. The selector has modulus 8, but the actual affine modulus is large. The
division by two on an active row will take a separate step of the simulated
program. Letters A and B refer to actions in the word. A request names the
action taken when the data are even. Odd data switch to the other action.

## The arithmetic

The grid placement below gives a cyclic word $W$ of $m$ bits, $24$ bits per
block, column spacing $K$ bits, and jumps $k_A,k_B$ that are multiples of 24
strictly between 0 and $K$. Here $K\mid m$. Take a large integer $s$ and set
$$
 D=k_B+sK,\quad \Lambda=2^D,\quad L=2^m-1,\quad
 M=4L,\quad h=L/(2^K-1),\quad c_i=3h(2^{k_i}-1).
$$
These choices make (1) positive and integral even off the simulation. Indeed
$m/K=10G^2$ below is even but $h=1+2^K+\cdots+2^{m-K}$ is odd, so $L,c_A,c_B$
are odd and $M/2$ even.

Store $n=2^u13^v$ as the data. At a marked block start represent
$$
 X=Mn+q,\qquad q=W+3h
$$
where $W$ is oriented to place that block first in low-bit-first order. Thus all
the blocks in one column are marked by adding 3. Block values before marking are
$1,16,4$ for neutral N, request A, request B, respectively. In addition, put
$20\cdot 2^{18}$ into the block immediately preceding every **special** B
request specified below. In high-bit-first order these six high bits are
$010100$. No high part is touched by marking, and unmarked blocks and marked N
blocks have no adjacent ones, including across block boundaries because every
top bit is zero.

A mark turns $1,16,4$ into $4,19,7$, respectively. The word has $0<q<L$. Between
two marked requests every bit passed is either in a neutral marked block or in
an unmarked block, including the remainder of the request just executed after
its mark moves. No adjacent ones occur along this part of the word. The bit
immediately before a marked request is zero.

A passive step rotates the low bit $\epsilon$ by replacing $q$ with
$(q+\epsilon L)/2$, and halves $n$. During passive steps $n$ has the required
factors of two. The selector observes $q+4n\bmod 8$, so the two passive rows are
independent of the data. At A and B requests the marked low digits are 3 and 7
respectively. Even data give the ordinary action and odd data interchange the
two actions. On either active row the term $c_i$ removes the marks and writes
them $k_i$ bits ahead. The unmarked current block is even. Thus after dividing
by two, $q'=(W+3h2^{k_i})/2$ is the intended rotation for action $i$, with the
marks in their new positions. No mark wraps around before this first division
since $k_i<K$.

In the A row, $\lfloor336X/M\rfloor=336n+\lfloor84q/L\rfloor$. At all ordinary A
requests the preceding high field is zero, so $0\le q/L<10^{-5}$. At a special B
request the high field is 20 followed by at least thirteen zero bits, giving
$20/64\le q/L<20/64+10^{-5}$. Indeed the preceding 24-bit block determines this
fraction to within $2^{-23}$, and its low part including any mark is at most 19.
Since $84\cdot20/64=26.25$, the A correction is exactly $168Mn$ or $168Mn+13M$.
Thus the data before halving become
$$
 169n\text{ at ordinary A},\qquad 169n+13\text{ at special B switched to A}.
$$

At any B action the floor is $\lfloor n/13\rfloor$. If $13\mid n$ the data
before halving become $\Lambda n/13$. A requested A with $u=0$ always has $v>0$,
and hence this switch to B works as well. A requested B at a label with $v=0$
will occur only at a label with $n=2^u$, $u$ a large multiple of 12, so
$n=13r+1$ with $r$ odd. The B formula then gives $\Lambda r$ with a surplus of
$M=4L$ in the numerator of (1).

**The surplus vanishes in two passive steps.** Immediately after the first
division, the error is $2L$, so the next bit is unchanged. This bit is zero in
the unmarked B block 4 and the row is passive. After that step the error is $L$.
The intended next two low bits are $1,0$ from the unmarked 4, and the error
changes the residue modulo four from 1 to 0. The actual step therefore omits the
usual $+L$, cancelling the error exactly. All these bits precede the next marked
block.

Put a special B request $D$ bits after every B label. After the first B use $s$
neutral moves, so this site is reached precisely then. On ordinary success the
new data are $n/13$, even and still divisible by 13, and the special B takes B.
On failure they are $r$ odd, so it takes A and the corrected numerator is
$169r+13=13n$. In terms of both data exponents and grid displacement the two
moves have the net effect of the formal BA. The intermediate register $r$
requires no interpretation as powers of two and thirteen.

## The virtual program

Fix a machine with a computably enumerable complete halting set. A finite
collection of nonnegative counters with increment and conditional decrement
suffices to simulate it. Represent the two sides of a tape by stacks coded as
integers in a fixed base with nonzero symbols, with the scanned symbol in the
control. Pushing multiplies by the base and adds a digit, popping divides by the
base and stores the remainder in the control. Both are implemented by
transferring through a scratch counter, counting a fixed number of increments or
decrements at a time. The empty stack supplies a blank. A unary input counter
suffices to initialize the tape.

Use a single positive register $z$ with distinct primes at least seven for the
counters, whose values are the corresponding valuations. At a guard, test
$p\mid z$ for the prime of the instruction. Multiply $z$ by $x/y$ with $y\mid z$
and go to the destination determined by the result. An increment uses $p$ on
both branches, a conditional decrement uses $1/p$ or 1. Extra factors coprime to
the register primes are harmless.

Use two nonnegative virtual counters $(a,b)$ with moves
$$
 A_0=(-1,3),\qquad B_0=(1,-1).
$$
Request either move at a finite control label. On a failed request take the
other move, with a separate destination. A pass starts with $(dH,0)$ for some
positive $d,H$ and repeats
$$
 A_0^{d-1}(B_0 A_0)^k A_0
$$
until the first failure, requiring $d\ge 2$ when $k>0$. Each group costs $d$
units of $a$ and supplies $3d+2k$ units of $b$. Even during the last group every
paired move is legal because $a\ge1$ at the start of each pair, and the initial
As have supplied $b$. Thus exactly $H$ complete groups occur. A cycle of $p$
copies of the group records $H\bmod p$. Failure of the next A takes B and starts
a drain of $b$ by Bs. At the end the counters are $((3d+2k)H,0)$, and the next
failed B performs the initial A of the next pass, credited as its first move.
Only the initial pass begins with its own first request. Use separate finite
labels for the roles so every failure has the intended successor.

At a register guard take $a=2z$, $b=0$. The test pass $d=1,k=0$ triples $a$, and
its group count $2z$ detects $p\mid z$. For the selected branch choose a power
of two $c$ with $cx\ge 9y$, and put $cx/(3y)=u_0/v_0$ in lowest terms. The next
pass uses $d=2v_0$ and $k=u_0-3v_0$. Indeed $v_0\mid3z$, so $2v_0\mid 6z$, and
the output is $2cxz/y$. This implements the desired update up to harmless
factors, and $z$ grows at least ninefold on each continuing guard. To halt,
enter the distinguished terminal route on the failed B at the end of the last
drain. If necessary insert one dummy guard before that drain.

For a drain that finishes with a failed B, the next pass already has its first
A. If its group has length one, advance the group count as well. The test then
fails after the correct number of completed groups.

These properties will be used below. At least one counter is always positive. An
explicit B request always has $a>0$, including during the drain since its first
B came from a failed A. The continuing computations have unbounded counter
values at label entries, and halting happens on a failed B at $b=0$.

## Placement

Place the labels in two layers. A path goes from one layer to the other, with a
long neutral stretch in a column reserved for that path. Only B adds powers of
two.

Take $N$ larger than the number of labels plus twice the number of edges plus
20. Choose coprime $P,Q>10N$ avoiding the register primes and put $T=PQ$. Let
$G=2(P+sT)>10^6NT$ and $R=10G^2$. Use register primes at least 7. Choose $s$ by
CRT so that $G$ is coprime to all register primes. Enlarge the initial virtual
register by $10G$, a factor coprime to these primes. This leaves the simulated
instructions unchanged, and makes $10G$ divide the counter $a$ on every final
failed $B_0$ at a pass boundary. The grid has horizontal coordinates modulo
$P,Q$ and height modulo $R$, numbered by
$$
 I=(Qx+Py\bmod T)+Tz\pmod{TR}.
$$
A, B, N increase $I$ by $Q,P,T$ respectively. Put $m=24TR$, $K=24T$, $k_A=24Q$,
$k_B=24P$. Each horizontal step changes just its horizontal coordinate and has
height carry zero or one. An ordinary placement at successive heights inserts
one N if necessary to provide the missing carry. Every A supplies two units of
$v$, every B (when legal) removes one unit and supplies $D$ bits of rotation
budget $u$. Each bit consumes one unit of $u$.

Here a letter A or B includes the passive rotations up to the new marked block,
a total of $k_A$ or $k_B$ bit steps. A neutral move N takes $K$ bit steps to the
next block in the marked column. In particular a B followed by $s$ neutral moves
takes $D$ bits.

Use labels at $(0,0,z_i)$ and $(0,0,z_i+R/2)$ for $z_i=1000GTi$, $1\le i\le N$,
with all edges going to the opposite layer. At a virtual label with counters
$(a,b)$ use
$$
 u=100GTK a,\qquad v=GT b.
$$
Let $Z=5G^2+1000GT(i_{\rm dest}-i_{\rm src})$ be the height distance to the
destination. If the edge uses $Tx$ actions A and $Ty$ actions B, the net changes
are correct when
$$
 (G/2)y-Z=\delta,\qquad 2x-y=\eta,\qquad
 (\delta,\eta)=\begin{cases}
 (-100GT,3G)&\text{A edge},\\
 (100GT,-G)&\text{B edge}.
 \end{cases}
$$
Indeed $TyD=KyG/2$ and the total displacement is $KZ$ bits. Thus
$y=2(Z+\delta)/G$ is even, and $x=(y+\eta)/2$ integral since $G$ is even. We
have $9G<y<11G$ and $4G<x<8G$.

Assign each ordinary edge in each layer its own distinct $c$ between 10 and $N$.
The private column is $(-c,-c)$. The bar below denotes a neutral stretch there.

* An A edge has word $B^j A^{Tx-2T-c} B^{Ty-c-j}\mid B^c A^{2T+c}$, where $j=0$
  on a requested A and $j=1$ on a failed request for B.
* A B edge has word $B^d A^{Tx-c} B^{Ty-2T-c-d}\mid A^c B^{2T+c}$. Choose
  $GT/4<d<GT/2$, congruent to 1 modulo $Q$ for a requested A and 2 modulo $Q$
  for a requested B.

The initial $B^j$ on an A edge with $j=1$ is the first half of the special BA,
so these first two letters are used as a pair. After the long A run the $v$
budget for the following Bs is sufficient because $2(Tx-2T-c)-Ty=3GT-4T-2c>0$.
On a B edge, $v\ge GT$ initially and the first $d$ Bs are legal. After the
second B run there are at least $GT+2(Tx-c)-(Ty-2T-c)=2T-c>0$ units left. The
terminal budget is nonnegative by the prescribed net change.

### Departures and rotation budget

At a requested B label perform B at height zero and the special B at height $s$
after $s$ Ns. A successful B edge continues with the rest of the departure
before the bar at successive levels. At a requested A label start the B edge at
height zero and continue its departure at consecutive levels. Both B departures
finish before $30GT$. At a successful requested A, execute A at height zero then
wait at $(1,0)$ until level $40GT$. A failed B uses the special BA and waits at
$(1,1)$ until $40GT$. The remaining A departure before the bar uses consecutive
levels and finishes before $70GT$.

In an A departure $u\ge100GTK$ initially, which covers every bit before the bar
even without B boosts. In a B departure the first B supplies $sK$ net after its
own rotations. The wait until the special B consumes this exactly if present,
but in that case the initial $u$ was positive. All later consecutive Bs gain at
least $(s-1)K$ apiece including intervening waits. Since $d>GT/4$ and $s>1000$,
this suffices for the entire long A run and the remaining short waits before the
bar. Thus outside the prescribed switches there is no premature odd datum.

The departure corridors are disjoint. The B departure follows $x=0$, then $y=1$
on an A label or $y=2$ on a B label, then its own $x=-c$. It misses the wait of
the A edge after the possible common first B and special test. The A departure
then proceeds along $y=0$ or 1 and its own $x=-c$. These strips miss all other
private columns. Each step along one departure has increasing height. Earlier
visits by that departure to its own private column precede its private wait.

### Arrivals

Place the suffix following the bar backwards from its target. After each B
insert $s$ neutral moves. After an A insert none except that the **last** A of
an A arrival also receives $s$ neutral moves. Put one extra N after the last
action in either case. On B arrivals put $20G$ additional Ns just before the
last B, at $(0,-1)$. Suffix lengths in bits are now a final $K$, plus $D$ for
each B and $k_A$ for each A, with $20GK$ added if the extra B wait is included
and $sK$ added for the final A wait on an A arrival. At each action the
remaining rotation budget equals the terminal amount plus $K$, plus $k_A$ per
remaining A and the lengths of the remaining additional waits. Thus every
individual action and its intervening bit rotations are funded. Even a label
with zero terminal budget encounters no earlier unintended switch. An arrival
fits within $30G$ levels of the destination since $s<G/(2T)$ and there are at
most $2T+2c$ letters after the bar. Fill the intervening private column by N.
The two net change equations ensure that the budget at the beginning of the
private wait exceeds its required final budget by precisely the number of
waiting bits.

For A arrivals the private approach runs along $x=-c$ until it reaches $y=0$.
The final A run occupies successive positions of the $y=0$ axis. Shared suffixes
agree because their bit lengths are determined by their number of remaining
letters. The $s$-step wait at the end of an approach at $(-c,0)$ cannot meet an
earlier visit there by another final A run. The longer run has fewer than $P$
extra letters, so its preceding portion does not complete another lap before the
shared suffix. For B arrivals the private approach runs along $y=-c$ until it
reaches $x=0$, and the same shared suffix argument holds there. All these B
approaches and their long final runs precede the A arrivals, by the extra $20G$
wait. That wait lies at $(0,-1)$ away from the A arrivals. The final B may enter
the A arrival band, but it also starts at $(0,-1)$ and ends at $(0,0)$ with only
neutral moves left there. A and B both carry on their last move and occupy the
very same final $s+1$ waiting sites. This keeps that wait disjoint from the
earlier passes of the final A run through $(0,0)$. Distinct labels have disjoint
arrival and departure bands. This proves consistency of the grid.

### Halt

For each halt use the failed B departure with
$$
 j=4+Tl,\quad 0\le l<10G,\qquad
 B A^{j-1} B^{2j-3} A B^2 .
$$
Its first two letters form the special pair. Wait as on an ordinary A edge, then
place the remaining letters at consecutive levels. The first $j-1$ As supply
$2j-2$ units of $v$ including the unit formally spent on the initial B, and the
last A supplies the final two. The word ends at $(4,8)$ and first meets that
column on the final move. The long run of Bs lies at $x=3$, and the preceding As
at $y=1$. Use N at every height on $(4,8)$. All ordinary edges avoid this column
or use only N there, and private columns are elsewhere. The halt word has at
most $31GT$ letters, hence every rotation is funded before the terminal wait and
its departure fits below level $80GT$.

At its source $(0,0,z_*)$, the initial budget $u=100GTK a$ is divisible by $m$
by the padding of the initial virtual register. The total displacement in bits
up to exhaustion of $u$, including the final neutral wait, equals the initial
$u$ plus $2jD$. Thus exhaustion occurs at
$$
 Kz_*+2jD\equiv K(z_*+lG)+4\cdot24G\pmod m .
$$
The horizontal pair here is $(0,8)$ because $G=2P+2sT$. The only private waits
are at $(-c,-c)$ and the terminal neutral column is $(4,8)$. This leaves the
exhaustion site available in the band specified next.

### The terminal A signal

Choose one common exhaustion height $z_0$ between $2G^2$ and $3G^2$. It can be
attained from every halt. In fact in block coordinates the exhaustion site is
$T(z_*+lG)+4G$, and $4G\equiv8P\bmod T$. Choose $z_0\equiv(4G-8P)/T\bmod G$,
using $8P<T$ and $G\mid z_*$. Every $l\bmod10G$ is available, as required.

Fill all unspecified sites with N except that $(0,8,z_0)$ gets an ordinary A,
value 16. In the immediately preceding block set the eight high bits to
$01000001$ by adding $65\cdot 2^{16}$. The block has no adjacent ones and leaves
the top bit zero, as needed in all passive rotations. Its only new effect on an
ordinary A floor could occur at the new site, which is never requested on
ordinary computation. Indeed all ordinary paths in that height band are on
private columns and the terminal path uses its own neutral column.

At exhaustion the current block is unmarked. The two initial steps are passive
and even. The next integer is
$$
 X_h=L+q_2,\qquad q_2\equiv4\bmod8,\qquad
 65/1024\le q_2/L<65/1024+10^{-5},
$$
where $q_2$ is the current word including the other column's marks after two
rotations. This follows from the two leading zeros provided by the initial low
bits, followed by the eight specified bits and then at least eleven zeros. In
particular $X_h\equiv3\bmod8$ and
$$
 \lfloor336X_h/M\rfloor=89.
$$
In contrast ordinary A floors are $336n$ and special A floors are $336r+26$,
both even.

Write $U$ for any positive multiple of four and define
$$
 d_A=UM/336,\qquad C_A=d_A-(UX_h\bmod d_A).
$$
This is integral since $4M/336=L/21$ and $6\mid m$. Starting at $UX+C_A$ and
subtracting $d_A$ until nonpositive takes $\lfloor336X/M\rfloor+1$ turns on
every A input. Indeed the fractional part of $336X_h/M$ is between $.332$ and
$.334$, whereas at ordinary and special A it is below $.251$. Therefore the
final remainder is zero precisely at the terminal input. In particular the
number of turns is odd on ordinary and special A and exactly 90 at the terminal
signal. When $U\equiv4\pmod8$, the stride $d_A$ is odd and $C_A$ is even because
$C_A=90d_A-UX_h$. Thus every ordinary or special A overrun has odd depth. This
gives a stopping test for a machine that implements these subtractions on the
legal inputs. The simulation begins at the initial label with $n=2^{100GTK a}$
for the padded virtual counter $a$. It is computable from that counter. A
continuing run follows successive edges forever. Exactly the halting runs take
the terminal route, and only there does the A subtraction end at zero. This is
the stopping test used by the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/_index|scalar table]],
with $U=12$.
