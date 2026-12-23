---
name: theory/models_computation/tao_power_rate/L14445_ordered_windows_and_synchronized_meetings/_proof
desc: |
  A bound on the remaining affine action forces four consecutive
  110 blocks. Follow a signed orbit to distinguish the two
  continuations. Move a common suffix across each cut and use
  a commutator to find the first unequal tuple count.
tags: []
sources: []
created: 2026-12-23T03:06:42Z
updated: 2026-12-23T03:06:42Z
---

# theory/models_computation/tao_power_rate/L14445_ordered_windows_and_synchronized_meetings/_proof

***

Use the notation of the
[[theory/models_computation/tao_power_rate/L14445_ordered_windows_and_synchronized_meetings/_index|statement]].
We derive the restrictions on all smaller partners before
comparing the observations.

## 1. Realizing the words

The input classes for $A,B$ modulo eight are $3,1$ respectively.
Three steps give the stated maps $(9x+c)/8$ with $c=5,7$.
Given the output modulo $2^a$, the input is determined modulo
$2^{a+3}$ by $(8x_{\rm out}-c)/9$. Reduction modulo eight forces
the required class. Starting at the odd terminal residue and
working backwards fixes the input modulo $2^{N+e}$. The Chinese
remainder theorem combines this with the chosen class modulo
$3^b M$, giving arbitrarily large positive realizations.

Both starts are $1\bmod8$ because of the leading $B$. Combining
$1\bmod4$ with $4$ or $7\bmod9$ gives the two classes stated.
Also $B(x)+7=9(x+7)/8$. A run $B^k$ forces $8^k\mid x+7$ at its
start. The first such run after $A^4$ begins after fifteen steps,
a fixed affine map of the original start. This proves the initial
height assertion for fixed $d,M$, since the permutation group on
$M$ residues is finite.

## 2. Where a smaller partner must pass

Consider any complete word of $A,B$ ending odd. Suppose some
smaller positive integer synchronizes with its start by the end.
Both equalities persist to the end. Strip the partner's initial
halvings, retaining their cost in its elapsed time. Pair the odd
states of the two paths in order through the final odd state.
There are equally many since each earlier odd state contributes
one departure.

Write $x,w$ for a paired reference and partner state, $\delta$
for partner time minus reference time and $R=2^\delta w-x$.
Initially $R<0$ since $2^\delta w$ is the original partner.
At the end $\delta=R=0$. A reference gap $g$ and a partner gap
$h$ to the next odd states give
$$
 \delta'=\delta+h-g,\qquad 2^g R'=3R+2^\delta-1.                 \tag{1}
$$
Here $h\ge1$, and the reference gaps come in pairs $(1,2)$ for
$A$ and $(2,1)$ for $B$. For $\delta>0$, $R$ is an odd integer.
For $\delta=0$ it is even, and for $\delta<0$ it is nonintegral.

Call a reference state aligned if at a block boundary. We claim
$$
 R+2^\delta <
 \begin{cases}
 7 & \text{at an aligned state},\\
 (1+7\cdot2^g)/3 & \text{at the other odd state of a block}.
 \end{cases}                                                     \tag{2}
$$
Indeed let $u$ be the multiplier of the remaining reference path
to the common end $z$, the power of three from its odd departures
divided by the power of two from its duration. The partner has
multiplier $2^\delta u$ since it has the same remaining odd count
and $\delta$ fewer steps. For a shortcut step with multiplier
$a$ one has $T(w)+1\ge a(w+1)$. Hence
$$
 z+1\ge u2^\delta(w+1)=u(x+R+2^\delta).
$$
Each reference block sends $x+7$ to at most $9(x+7)/8$ in this
shifted coordinate. Thus $z+7\le u(x+7)$ at alignment. Otherwise
take the first gap to $(3x+1)/2^g$ and apply the aligned estimate,
giving $z+7\le u(x+(1+7\cdot2^g)/3)$. This proves (2), including
strictness. Its two unaligned bounds are $5$ and $29/3$.

At the last negative $R$, formula (1) requires $\delta>0$.
For $\delta\le2$ the only possible nonnegative successor would
have $\delta=2,R=-1,R'=0$, impossible since $\delta'\ge1$.
For $\delta\ge4$ a nonnegative successor requires
$R+2^\delta\ge(1+2^{\delta+1})/3\ge11$, contradicting (2).
Thus $\delta=3$ and the only negative odd possibility is $R=-1$.
Now $R+2^\delta=7$, forcing an unaligned state with $g=2$.

These bounds force the sequence
$$
 (3,-1)\to(2,1)\to(2,3)\to(1,3)\to(1,5)\to(0,4)                 \tag{3}
$$
in $(\delta,R)$. The first gap gives $R'=1$ and
$\delta'\ge2$, hence $\delta'=2$ by alignment. At $(2,1)$ the
numerator in (1) is six and $\delta'\ge1$, so only gap one works.
Then $R'=3$, $\delta'\ge2$ and (2) forces $\delta'=2$. The paired
gap two gives $R'=3$ again, now with $\delta'\ge1$ and aligned,
so $\delta'=1$. At $(1,3)$ the numerator ten forces gap one.
Now $R'=5$ with clock difference one or two. Two would give
the nonintegral value $18/4$ at the paired gap two with a positive
next clock difference. From $(1,5)$ this gap gives $R'=4$,
forcing $\delta'=0$ by parity.

At the resulting aligned state a block must remain because $R\ne0$.
A $B$ would give $R'=3$, requiring $\delta'\ge1$ at an unaligned
state before gap one. This violates the strict bound five in (2).
Thus the next block is $A$. The first gap in (3) finished an $A$
and the next four gaps supplied two more. We have proved that
some occurrence of $A^4$ is necessary. At the end of its third
block, with reference state $Z$, the partner must be $Z+4$ at
equal date and equal odd count.

## 3. The alternatives after the unique occurrence

In either word only the initial $B$ is followed by $A^4$. Every
later run of $A$ has length two. For a start $8t+1$ the first
$B$ gives $9t+2$, while $8t-2$ reads $011$ and gives $9t-1$.
The difference is still $-3$ with no excess odd steps. The proposed
partner is positive and prime to three by the starting class.

At the start of $A^3$ write the reference as $512L-5$, using
$A(x)+5=9(x+5)/8$. Its partner $512L-8$ halves three times to
$64L-1$, then takes six odd steps to $729L-1$. The reference
ends at $Z=729L-5$ with the same six odd departures. Thus the
pair required in Section 2 is realized. On the fourth $A$ the
reference $8a-5$ goes to $9a-5$ and the partner $8a-1$ takes
three odd steps to $27a-1$. At equal dates the partner now has
one excess odd departure and equals $3x+14$ at reference $x$.
Each $B$ preserves this relation since $3x+14\equiv1\pmod8$
when $x\equiv1\pmod8$ and $B(3x+14)=3B(x)+14$.

After the $k$ copies of $B$, the first word continues with $QB^2$
and the second with $A^2B^{21}$. We calculate both from the
relation $x,3x+14$.
For $A^2$ write $x=64a-5$. The partner $192a-1$ takes six odd
steps to $2187a-1$. At the new reference $y=81a-5$ this is
$$
                  27y+134=27(y+7)-55
$$
with three excess odd departures.

To follow the ensuing $B$ blocks we may use a signed representative.
Indeed the same integer rule on all integers gives
$$
 T^h(c+2^h a)=T^h c+3^{J_h(c)}a
$$
with unchanged first $h$ parities, by induction on $h$.
The orbit
$$
 -55,-82,-41,-61,-91,-136,-68,-34,-17,-25,-37,-55
$$
has seven odd departures in eleven steps, four in the first five
and four in the first eight. For a run $B^j$ write $y+7=8^j a$.
After $3j$ steps the reference $z$ has $z+7=3^{2j}a$, and
the partner is $T^{3j}(-55)+3^{3+J_{3j}(-55)}a$.

**First word.** For $j=9$ the 27 steps comprise two laps and
five steps, hence 18 odd departures. The partner becomes
$27(z+7)-136=27z+53$, still three ahead in odd count. The remaining
$A^2B^2$ takes twelve steps.

* Write $z=64a-5$. The partner is $27\cdot64a-82$. The six steps
  from $-82$ to $-34$ above use three odd departures. At reference
  $z'=81a-5$ the partner is $729a-34=9z'+11$, now two ahead.
* Write $z'=64a-7$. The partner is $9\cdot64a-52$. The six steps
  $-52,-26,-13,-19,-28,-14,-7$ use two odd departures. Both
  endpoints are $81a-7$ and the excess is zero.

Thus $QB^2$ uses 30 and 29 odd departures respectively, giving
synchronization at $3(1+4+k+15)=3(k+20)$.

**Second word.** For $j=21$ the 63 steps comprise five laps and
eight steps, hence 39 odd departures. The partner becomes
$z+7-17=z-10$ and the excess is zero. Thus $A^2B^{21}$ uses
46 and 45 odd departures respectively. The state difference
at date $3(1+4+k+23)=3(k+28)$ precludes any earlier
synchronization of the required pair.
A later one would give a smaller positive synchronized partner
at this new aligned start, but its suffix has no $A^4$. Section 2
excludes that case as well. Every possible smaller partner had
to pass through the required pair, so this excludes them all.

## 4. The strings of window labels

Put $V=B^\ell$. Move the final $V$ of each piece to the front of
the next. The common prefix becomes $BA^4B^{k-\ell}$, the central
letters $C,D$ become
$$
          C'=VQB^{k-\ell},\qquad D'=VA^2B^{k-\ell},
$$
and the common suffix is $V$. Conjugating by the affine action
of $V$ gives the rotated permutations modulo $M$. Thus both
$(C')^r$ and $(D')^s$ fix every residue modulo $M$. Each such piece
starts at the same residue modulo $M$. It also starts at the same
residue modulo $3^b$ since the preceding $B^{k-\ell}$ has slope
$9^{k-\ell}/8^{k-\ell}$, zero modulo $3^b$.

Within a piece the parities propagate these odd-modulus residues
forwards. Immediately afterwards at least the bits of $V$ are
common, covering all windows starting in that piece. To determine
a state modulo $2^e$, the next $e$ parities suffice. Indeed two
inputs reading those parities have an integer output difference
equal to their initial difference times $3^j/2^e$ for the common
odd count $j$. A label therefore requires at most
$m-1+e=3\ell$ bits from its starting date. The following $V$
supplies enough bits independent of the next piece. The same
argument handles labels in the common prefix.

At the start of the last $V$ both odd-modulus residues again
agree. For the binary residues work backwards from the common
terminal residue, since a fixed step with prescribed parity
has odd numerator slope. Only this suffix can lose dates to
incomplete windows, with the same truncation on both paths.

Consequently each occurrence of $(C')^r$ gives one fixed label
string $U$, and each $(D')^s$ gives another $W$. All dates in
these pieces carry labels. The two full label strings consist
of a common prefix, then the recursion in the statement with
$U,W$ replacing $C^r,D^s$, then a common suffix.

## 5. The exact order of agreement

For any string $S$ of labels form the polynomial
$$
                   L(S)=\prod_{a\text{ in }S}(1+z_a)
$$
in noncommuting variables, one factor per position from left to
right. Coefficients count strictly increasing tuples. Write $F_i,G_i$
for the two central products at stage $i$, $\Delta_i=F_i-G_i$.
With $[f,g]=fg-gf$ we have
$$
 \Delta_0=[L(U)-1,L(W)-1],\qquad
 \Delta_{i+1}=[\Delta_i,G_i-1].
$$
Thus $\Delta_d$ has no terms below degree $d+2$.
Multiplication by the common outer products preserves the part
in that degree because both constant terms are one.

To see a difference, take the label function $g$ indicating that
the first three parities are $010$. This triple starts exactly
at the last bit of an $A$ followed by a $B$. Its counts in $U,W$
are $2r,s$ respectively. Let $c$ be either the constant one or
the indicator that the first parity is odd. Put $h=3$ or $2$
respectively. The sums of $c$ on $U,W$ are $hr(k+13),hs(k+2)$.

In degree $i+2$ weight each monomial by $c$ on the first $i+1$
labels and $g$ on the last, and sum its weighted coefficients in
$\Delta_i$ to get $a_i$. The first commutator gives
$$
        a_0=hr(k+13)s-hs(k+2)2r=hrs(9-k)\ne0 .
$$
With $c$ on all labels instead the sum is zero, since both
central strings have the same number of positions marked by $c$.
In the second commutator only the degree-one part of $G_i-1$
can contribute to the next leading difference. Placing it last
gives zero by this all-$c$ cancellation. Placing it first gives
$$
       a_{i+1}=-2^i h\big(r(k+13)+s(k+2)\big)a_i .
$$
Thus a tuple count differs in degree $d+2$ for both choices of
$c$ under either terminal convention.

Finally, expand a polynomial weight of degree $p$ on $j$ dates by writing
$t$ as a sum of ones over earlier dates, and $J_t(x)$ as a sum
of their odd indicators. All those dates also have complete
windows. Sort the selected and auxiliary dates together, grouping
coincidences. Each ordering gives a function of at most $j+p$
labels at strictly increasing dates. When $j+p\le d+1$ the tuple
agreement applies to each such term.

For sharpness retain just the last $j$ dates in the nonzero
weighted difference $a_d$ of the full strings. Summing over the
discarded dates supplies the factor
$$
          \binom{t_1}{d+2-j}\qquad\text{or}\qquad
          \binom{J_{t_1}(x)}{d+2-j}
$$
at the first retained date, according to $c$. The remaining
weight depends only on the retained labels. Hence for each
binomial at least one fixed tuple has different weighted counts.
This proves both degree cutoffs.
