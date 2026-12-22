---
name: theory/models_computation/L14001_small_universal_maps/derivation/reset12/word
title: Reading one base-four digit
desc: |
  A carry marks each request. Two low bits select a floor operation or
  a passive rotation. One passive step repairs a failed B.
tags: []
sources: []
created: 2026-12-17T20:16:53Z
updated: 2026-12-17T20:16:53Z
---

# Reading one base-four digit

***

We use the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/word|virtual counter program and grid placement at 14]].
The grid indices and the action words are unchanged. All distances previously
measured in bits now count base-four digits. The data register becomes
$n=4^u15^v$. Primality of 15 is unnecessary since all we ever need about its
powers is divisibility by 15 and coprimality to 4.

**Proposition.** One can effectively fix $m,K,k_A,k_B,D,X_h$ and positive
constants as below so that the following register program has a computably
enumerable complete halting problem, varying only the starting $X$. The program
stops at the specified A signal. This is the program used by the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset12/_index|twelve scalar rules]].

$$
 L=4^m-1,\quad M=2L,\quad h=L/(4^K-1),\quad
 \Lambda=4^D,\qquad
 c_i=2h4^{k_i-1}+(L-h)/2.
$$

| $X\bmod4$ | Operation | New $X$ |
|---|---|---|
| 0 | passive | $X/4$ |
| 2 | passive | $(X+2L)/4$ |
| 1 | A | $X+c_A+M\lfloor224 X/M\rfloor$ |
| 3 | B | $X+c_B+M(\Lambda-15)\lfloor X/(15M)\rfloor$ |

Every A input, including halt, is $1\bmod16$. All active outputs are even and
their next step is passive. At $X_h$ the A floor is 126 with fractional part
between $.875$ and $.876$. At every other legal A input the fractional part is
below $.095$.

## The word and its marks

Keep the parameters $P,Q,T,G,R,s$ for the grid in the linked placement. Thus
$$
 m=24TR,\quad K=24T,\quad k_A=24Q,\quad k_B=24P,\quad D=k_B+sK .
$$
In particular $k_A,k_B$ are between 2 and $K-1$. Use base-four blocks of 24
digits. In low-to-high order the initial three digits of an unmarked block are

| block | digits at slots 0,1,2 |
|---|---|
| N | $0,0,0$ |
| A | $2,0,0$ |
| B | $2,2,0$ |

All other digits are zero except for the following high fields and the halt site
specified below. Just before each **special B** in the cyclic word, put the four
high digits $2,0,2,2$ in high-to-low order into the preceding block. All
unmarked digits are 0 or 2.

Orient the unmarked integer $W$ so the desired block starts at the low end.
Adding $2h$ marks its entire column. On N the initial zero becomes 2, so all its
digits remain passive. On A and B the initial 2 becomes 0 with a carry, and slot
1 becomes 1 or 3 respectively. No other digits are affected. This use of the
carry makes it possible for the same mark to implement N, A and B with only four
digit values.

**A label is read at slot 1**, one digit past the start. Its word and integer
there are
$$
 q=(W+2h)/4,\qquad X=Mn+q .
$$
The division is exact at both request types. All virtual labels are requests.
When following a path, the slot 0 just before a request was a passive zero, and
passage to slot 1 took one ordinary passive step. At N the marked slot 0 rotates
as an ordinary 2. Every passive rotation with an available unit of $u$ divides
$n$ by four and rotates the word's low digit $d\in\{0,2\}$ by replacing the word
with $(q+dL)/4$.

At the request position an even $n$ leaves the digit unchanged. An odd $n$ adds
2 modulo 4 and interchanges the two actions. The action constant $c_i$ undoes
the marking and moves it ahead by $k_i$ positions. In fact
$$
 q+c_i=(W+2L)/4+2h4^{k_i-1}.
$$
The first term is the unmarked word rotated one place. The new marks fit without
wrapping because $k_i<K$. They start at least one place ahead. Thus the low
digit of this new word is the old **unmarked** slot 1, either 0 or 2. In
particular both $c_i$ are odd. The active operation itself does not rotate. The
next passive step makes the first rotation of the required displacement.

## The arithmetic of the data

At ordinary requests the leading field of $W$ is zero, and
$0\le(W+2h)/L<10^{-5}$. At special B it is between $.5390625$ and
$.5390625+10^{-5}$, since $(.2022)_4=.5390625$. Indeed the highest 24 digits
come from the preceding block and their remaining nonzero digits, even after
marking, are confined to its first three low positions. This bounds the error by
considerably less than $10^{-5}$. The modified high field at the halt site
precedes a block never visited as a request during the ordinary simulation.

At A the floor is
$$
 \lfloor224 X/M\rfloor=224n+\lfloor 28(W+2h)/L\rfloor.
$$
The second part is 0 ordinarily and 15 at a switched special B, since
$28\cdot .5390625=15.09375$. The resulting data before any passive step are
$225n$ and $225n+15$, respectively.

At B the floor is $\lfloor n/15\rfloor$, since $0\le q<M$. When $15\mid n$ this
gives $\Lambda n/15$ in the updated state before any rotation. This includes an
A request with exhausted $u$, for then $v>0$. Every such B supplies the required
$D$ factors of four.

At a failed B label the input data are $n=4^u$ with $u$ a large even integer, by
the virtual encoding $u=100GTK a$ and $a>0$. Write $n=15r+1$. This is possible
since $4^2\equiv1\bmod15$, and $r\equiv1\bmod8$. The B action produces
$\Lambda r$ with a surplus of $M=2L$. In the new word the unmarked slot 1 of B
is 2. The surplus changes the observed digit to zero. The next passive step
therefore omits $+2L$, exactly cancelling the surplus. This single-step repair
is valid because $4\mid\Lambda$.

The special B lies $D$ digits ahead of the B label. Exactly $D$ passive steps
have occurred by then, counting the first one and the $s$ intervening neutral
spacings. On success the data are $n/15$, even and still divisible by 15, and
this second B is legal. On failure the data are $r$, odd, and the special B runs
A. Its corrected output is $225r+15=15n$, the desired effect of a formal BA
after $D$ rotations. In particular this correction restores the original
positive budget $u$. The intermediate value $r$ needs no interpretation as two
powers.

The congruence on A inputs follows as well. At ordinary A we have $u\ge2$ by the
budget argument below, and $q\equiv1\bmod16$ by the low three slots. At switched
special B we have $q\equiv3\bmod16$ and $Mr\equiv-2\bmod16$, giving the same
residue.

## The grid and its budget

Use the same virtual labels, placement, edge words and waiting lengths as in the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/word|binary construction]].
In units of base-four digits the motions are identical. The horizontal actions
advance by $k_A,k_B$ digits to the next marked site. A neutral wait advances $K$
digits. This is unchanged by using slot 1 as the reference for *every* block. An
A adds two factors of 15, a legal B removes one and supplies $D$ factors of
four, and each passive rotation uses one factor of four. The repaired special
pair has the same net displacement and budget as its two prescribed letters.
Consequently all counter increments, label locations, disjointness of assigned
sites and intermediate budget bounds in that placement apply with the same
integers.

The stronger requirement $u\ge2$ at ordinary A is automatic. Every label budget,
displacement between actions and B boost is a multiple of 24 digits. Thus any
positive budget at an ordinary A is at least 24. If $u=0$ on a requested A, the
action is B instead. At the switched special B only the formula for $r$ is used.

## A fixed halt signal

Use the halt words with $j=4+Tl$ and one common exhaustion height $z_0$ as in
the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/word|terminal A placement]].
In detail the budget at a halt source is divisible by $m$ by the same padding,
and there are $2j$ B boosts. Since the initial phase is now slot 1, the
displacement reaches slot 1 at the block with index
$$
 T(z_*+lG)+4G\pmod{TR}.
$$
This is in horizontal column $(0,8)$ and at the same selected height $z_0$ for
all halt routes. The column being marked is the neutral $(4,8)$. No ordinary
request visits the exhaustion block, which lies between the label bands away
from all private columns. Its preceding block can receive the high field without
affecting the floor at any other block.

At the exhaustion block put unmarked digits $2,0,2,0$ in slots 0 through 3. Put
the two top digits $0,2$ in high-to-low order in the preceding block. Slot 0
rotated normally just before exhaustion. At exhaustion the marked cyclic word
$Q_0$ is oriented with slot 1 at the low end, **without** a mark at this site.
Thus $Q_0\equiv8\bmod64$ and
$$
 .53125\le Q_0/L < .53125+10^{-5},
$$
since the high digits are now $2,0,2$ in base four. The next step acts on
$Q_0+2L$ with observed digit 2, giving
$$
 X_h=Q_0/4+L\equiv1\bmod16,\qquad
 126.875\le 224X_h/M<126.876.
$$
This is the required unique A signal. Only the injected input register varies.
The entire program, its final marks and orientation and $X_h$ are fixed.

## Subtraction depths

For any positive scale $U$ divisible by 448 put
$$
 b_A=UM/224,\quad b_B=15UM,\quad
 \delta_A=127b_A-UX_h,\qquad \delta_B=1.
$$
Both strides are even. Also $0<\delta_A<b_A$ and $\delta_A$ is even. When
subtracting $b_i$ repeatedly from $UX+\delta_i$ until nonpositive, the number of
turns is one plus the indicated floor for every legal input. This uses the
strict separation of the A fractions above, and $0<\delta_B<U$ on B. The overrun
depth $d$ is even and positive for ordinary and switched A, odd and positive for
B, and zero at $X_h$.
