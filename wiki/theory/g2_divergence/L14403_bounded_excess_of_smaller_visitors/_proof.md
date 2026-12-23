---
name: theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors/_proof
desc: |
  Compare remaining odd counts on an aligned suffix. Cut the
  visitor before its last M+e odd departures up to the alignment.
  In the converse a restricted affine merger turns a fixed escape
  into two positive paths with prescribed clock bounds.
tags: []
sources: []
created: 2026-12-23T02:50:05Z
updated: 2026-12-23T02:50:05Z
---

***

For [[theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors/_index|L14403]],
use $T(2v)=v$, $T(2v+1)=3v+2$, and let $J_h$ count the odd
departures in $h$ steps. The proof of the converse uses the
[[theory/g2_divergence/L14403_bounded_excess_of_smaller_visitors/evidence/_index|three finite tables]]
and the reciprocal bound of L6000.

## 1. Words and aligned paths

Call a word allowed if it is a concatenation of $1,110,111010$.
This includes the empty word. Equivalently the word, if nonempty,
starts with one, has no $00$, and a completed run $10$ of just
one odd departure must immediately follow a run $1^a0$ with $a\ge3$.
To parse the word, group each such pair, leaving the extra $a-3$
ones as separate letters. Each remaining complete run ends in
$110$ and trailing ones are free. Thus prefixes are allowed.
Every nonempty prefix has multiplier greater than one since the
three generators have multipliers $3/2,9/8,81/64$. All positive
realizations stay strictly above their input after every step.

Adding $2^h m$ to an integer preserves its first $h$ bits and
adds $3^{J_h}m$ at the end, by induction on the steps. Taking
$m=1$ separates the two lifts of a residue modulo $2^h$ by
their next bit. Thus every word of length $h$ specifies exactly
one class modulo $2^h$. We use this identity also with negative
$m$, extending $T$ to signed integers. Nonpositive inputs stay
nonpositive.

Consider any suffix of an allowed word on a path $X_0,\ldots,X_l$
and any $Y_0,\ldots,Y_l$ with $X_l=Y_l$. The suffix may begin
inside a run. Put
$$
 j_i=J_{l-i}(X_i)-J_{l-i}(Y_i),\qquad
 U_i=3^{-j_i}(4Y_i+1)-(4X_i+1).
$$
For the bits $a,b$ of $X_i,Y_i$, respectively,
$j_{i+1}=j_i+b-a$. From $2(4Tn+1)=3^{n\bmod2}(4n+2)$ we get
$$
 U_i=2\cdot3^{-a}U_{i+1}+1-3^{-j_i}.
$$
Since $U_l=0$, any tail on which all $j_i\ge0$ satisfies
$$
             4Y_i+1\ge3^{j_i}(4X_i+1).                         \tag{1}
$$

For a word $w$ of length $l$ from $X$ define $H$ by
$$
 H(\varnothing)=0,\quad H(1v)=\tfrac23H(v),\quad H(0v)=1+2H(v).
$$
Then $2^l(T^l X+1)=3^{J_l(X)}(X+1+H(w))$. Prepending the
three generators to a word with $H<4$ gives respectively
$$
 \tfrac23 H,\qquad \tfrac49(1+2H),\qquad
 \tfrac8{27}\big(1+\tfrac43(1+2H)\big),
$$
all less than four. Thus $H<4$ on allowed words. Just after a
zero, the remaining suffix is either allowed or starts with
$10$ followed by an allowed word, in which case $H<6$.

Suppose $j_{i-1}$ is the last negative value. Then the preceding
bits were $0,1$ and $j_i=0$. The zero followed an odd departure
in the full original word, even if the suffix began at that zero.
Hence $X_i\equiv1$ and $Y_i\equiv2\pmod3$. They differ, so $i<l$.
Both next bits are one since the original has no $00$ and
$j_{i+1}\ge0$. By (1) their difference $d=Y_i-X_i$ is positive
and $d\equiv4\pmod6$. The remaining words $w,v$ have equal odd
counts and equal endpoints, so $d=H(w)-H(v)\le H(w)$.
Only $d=4$ and $w$ beginning with $10$ are possible. The
difference four forces both paths to start this tail with $10$.
Their difference then becomes three, with counts still tied.
They cannot end there, and the next original bit is one whereas
the other is zero. This contradicts nonnegativity on the tail.

Consequently (1) holds throughout. When comparing from the
original beginning, a tie $j_0=0$ gives
$0\le Y_0-X_0\le H(w)<4$. For $l\ge2$ both words begin with
$11$ by the run rule and nonnegative $j_i$, so the difference
is divisible by four. For $l=1$ both bits agree and the
branch is injective. In either case a tie implies $Y_0=X_0$.

## 2. Projecting a smaller visitor to a bounded start

Let $3^M\mid x$, $M\ge1$, $0<z<x$ and $T^s z=T^t x$, with
the $t\ge1$ reference bits allowed. If $s\le t$, compare the
suffix of length $s$ with the visitor. By (1) we would have
$z\ge T^{t-s}x\ge x$. Thus $r=s-t>0$. Align the last $t$
steps of the visitor, starting at $Y=T^r z$, with the whole
reference word. Put $e=J_t(x)-J_t(Y)\ge0$. Equality would
give $Y=x$. A multiple of three has only its double as a
predecessor, so then $z=2^r x$. Hence $e\ge1$. By (1) and the
identity for $H$ on the two words $w,v$,
$$
 Y=3^e x+D,\qquad
 (3^e-1)/4\le D=3^e(1+H(w))-1-H(v)<5\cdot3^e.                 \tag{2}
$$

Write $k=J_r(z)$, so the excess in the statement is
$g=k-M-e$. If $k\le M+e$, the integer
$w_0=z-2^r3^{e-k}x$ has the same $r$ bits as $z$ and lands at
$D>0$. Hence $w_0>0$. As $z<x$, this implies
$2^r<3^{k-e}$ and
$$
 D\ge 3^k w_0/2^r>3^e w_0 .
$$
By (2) we have $1\le w_0\le4$. None can reach above $3w_0$,
as seen from $1,2,1$ and $3,5,8,4,2,1$. This proves $g\ge1$.

Within the **first** $r$ steps of the visitor, cut just before
the last $M+e$ odd departures. The preceding part has $g$ odd
departures. Let $h$ be the number of steps from the cut to $Y$,
and $v=T^{r-h}z$. With $R=2^h/3^M$, subtract $Rx$ at the cut.
Again the new endpoint $D$ is positive. Thus
$$
 b=v-Rx>0,\qquad J_h(b)=M+e,\qquad T^h b=D.
$$
Each odd step multiplies the site plus one by $3/2$, and an
even step never increases it. Hence
$Rx<v+1\le(3/2)^g(z+1)\le(3/2)^g x$. In particular
$$
 b\le F_h(b):=\frac{2^hT^h b}{3^{J_h(b)}}
   =\frac{RD}{3^e}<5(3/2)^g.                                   \tag{3}
$$

For any fixed $b$ the corrected size $F_h(b)$ starts at $b$,
is unchanged at even steps, and gains a factor $1+1/(3T^i b)$
at each odd departure $i$. Bounded $g$ for unbounded $M$ thus
gives one fixed $b$ recurring in (3) with $h\ge M+1$ unbounded.
Its nondecreasing $F_h$ is bounded for all $h$. Every positive
cycle contains an odd step and would multiply $F_h$ by a fixed
factor greater than one each lap. The orbit of $b$ therefore
never repeats and tends to infinity.

## 3. A merger with the required run rule

Let $e\ge8$ and $9/8\le(D+1)/3^e<9/4$, with $e,D$ integral.
We seek an allowed word on $X$ that merges $Y=3^e X+D$ with
$X$ after the same number of steps on both paths. At each
date keep the current relation
$$
 Y+1=p(X+1)+C,\qquad p=3^E,\qquad u=C/p.
$$
Initially $E=e$ and $C=D+1-p$, so $u$ lies in $I=[1/8,5/4)$.
If the reference bit is $a$, the visitor bit is
$b=(a+C)\bmod2$. Substitution yields
$$
 \begin{aligned}
 E'&=E+b-a,\\
 2C'&=3^b(C+1-b-(1-a)p),\\
 2u'&=3^a(u-(1-a)+(1-b)/p).
 \end{aligned}                                                  \tag{4}
$$
The numerator for $C'$ is even. Reaching $E=C=0$ gives both
equality and odd-count difference $e$ on **every** realization
of the chosen word.

Use the following states for the run rule. States 0 through 3
count trailing ones capped at three. Use states 4 and 5 instead
for zero and one trailing ones if the previous completed run
had at least three. Start at 0, allow every state as terminal,
and forbid the blank entries.

| State | On 0 | On 1 |
| --- | --- | --- |
| 0 | | 1 |
| 1 | | 2 |
| 2 | 0 | 3 |
| 3 | 4 | 3 |
| 4 | | 5 |
| 5 | 0 | 2 |

This accepts exactly the words of §1. Since the words are
closed under concatenation, each new part can start in state 0.

### Finite cases

The [program](evidence/main.py) establishes the following
three facts. The first uses exact integer offsets. In the
other two, a single allowed bit must work for every possible
successor in a finite enclosure. The next bit can depend on
which successor actually occurs.

**Base.** For each row and each integer $C$ in the indicated
range, an allowed word reaches equality with $E=C=0$.

| $E$ | Range of $40C/p$ | Number of offsets | Maximum length used |
| --- | --- | --- | --- |
| 7 | $[8,94)$ | 4702 | 62 |
| 8 | $[5,98)$ | 15254 | 41 |
| 9 | $[4,96)$ | 45271 | 86 |

In the coordinate $Y=3^E X+D$, start at $(E,D)=(0,0)$ in
each terminal language state. Reading an edge labeled $a$
backwards and trying both $b$, take
$$
 E_{\rm old}=E+a-b,\qquad
 D_{\rm old}=(2D+3^E a-b)/3^b.
$$
When integral with $E_{\rm old}\ge1$ this offset enforces the
visitor parity because $D_{\rm old}\equiv a-b\pmod2$.
Keep $1\le E_{\rm old}\le9$ and
$0\le D_{\rm old}<14\cdot3^{E_{\rm old}}$. These restrictions
can only discard paths. Breadth-first search to depth 86
reaches every requested offset $D=p+C-1$ in state 0. Full
replay uses the stored bits on an actual positive pair for
each offset.

**Bridge.** For $8\le E\le13$ and $u\in I$, a word of length
at most 26 reaches a base interval at its stated exponent.

**Decrease.** For $E\ge14$ and $u\in I$, unless
$(p,C)\equiv(1,0)\pmod{32}$, a word of length at most 17
returns to $I$ with exponent in $[E-6,E-1]$. All intermediate
exponents stay in $[E-6,E]$.

Here are the two finite recursions. Retain the language state,
$p,C\bmod32$ and $i=\lfloor40u\rfloor$ in $[0,279]$.
For the bridge keep exact exponent from 7 through 17,
with no outgoing steps at 7. For the decrease keep the drop
from the initial exponent between 0 and 6, allowing all eight
powers of three modulo 32. The order is eight since
$3^4\equiv17$ and $3^8\equiv1\pmod{32}$. Formula (4) determines
$p'\bmod32$ and $C'\bmod16$. Test both lifts of the latter
modulo 32 and every cell from
$$
 \left\lfloor\frac{3^a i-40(1-a)}2\right\rfloor
 \quad\text{through}\quad
 \left\lfloor\frac{3^a(i+1)-40(1-a)}2\right\rfloor .
$$
Indeed the missing shift in $40u'$ is between zero and
$60/3^8<1/4$, and the upper edge before the shift is integral
or half-integral. The inclusive range contains at most three
cells. Discard any action whose enclosure leaves the table.

Mark all goal cells at round zero, regardless of language
state. The goals are the base intervals for the bridge, and
a drop of 1 through 6 with $5\le i<50$ for the decrease.
At each round retain marks and mark a state if some permitted
bit has only previously marked successors. Induction on the
round gives the asserted word for each actual input. From
state 0 and $5\le i<50$, all $6\cdot32\cdot45=8640$ bridge
cells are marked by round 26. Of the decrease cells starting
at drop zero, $255\cdot45=11475$ are marked by round 17.
The 45 unmarked ones all have the exceptional residue.

### The exceptional residue

Suppose $E\ge14$, $u\in I$ and $(p,C)\equiv(1,0)\pmod{32}$.
Then $8\mid E$ and $A=v_2(p-1)=2+v_2(E)\ge5$.
Indeed $v_2(3^2-1)=3$, squaring adds one thereafter and
raising to an odd power preserves this valuation. As long
as $C$ is even the bits match and $E$ is unchanged. A one
multiplies $C$ by $3/2$, and a zero sends it to $(C+1-p)/2$.

At a run boundary choose the least $k\ge2$ with
$(3/2)^k u\ge5/4$, so $k\le6$. Use $1^k0$. For $k>2$,
if $v_2(C)-k=A$ at the start of the run, increase $k$ by one
before using it. The value $U$ of $u$ just before zero lies
in $[5/4,45/16)$, by minimality for $k>2$ and $u<5/4$ for
$k=2$. Thus the new value
$$
                     (U-1+1/p)/2
$$
lies in $I$ and is less than one. The valuation at the end
is $\min(v_2(C)-k,A)-1<A$ unless the arguments coincide.

Only a coincidence for $k=2$ needs a second attempt. Take
$110$ and then, if still exceptional, choose the least length
again, this time increasing it by one on any coincidence.
Since now $u<1$, even lengthening from two to three gives
$U<27/8<7/2-1/p$, enough to return to $I$. The first attempt
and any second attempt cost at most eleven bits altogether.
Unless we have exited, the valuation is now below $A$.
Use ordinary least lengths from here. Each step reduces
the valuation by exactly one until it reaches four, taking
at most $A-5$ further steps.

For clarity, stop on first leaving the exceptional residue
if $u\in I$. This exit is at valuation four since a matching
step from valuation at least five cannot drop it below four.
If $u$ is outside $I$, exit occurred during ones with
$u\ge5/4$. At most two ones and one zero remain in the planned
run, by the minimum length two and the one possible extension.
They still match, since from four the valuation drops by one
each time. The run thus finishes inside $I$ with valuation
below five. During the first attempts these finishing steps
are already included in the eleven bits. During ordinary
runs at most one further one and the zero remain. The total
cost to leave the residue in $I$ is therefore at most $A+8$.

### Length

Apply the decrease, first leaving the exceptional residue
when necessary. Each visited exponent needing this extra
work is a distinct $8j\le e$. Its cost is at most $13+v_2(j)$.
Since $\sum_{j\le n}v_2(j)=\sum_{r\ge1}\lfloor n/2^r\rfloor\le n$,
the total extra cost is at most $14e/8$. The first exponent
below 14 is at least eight, so the bridge and the base finish
the construction. The length is at most
$$
             17e+14e/8+26+86\le(75/4)e+154.                    \tag{5}
$$

## 4. From an escape to bounded witnesses at each large exponent

Fix a positive escape $b$. If $3\mid b+1$, replace $b$ by $2b$
so that $3\nmid b+1$. On every finite prefix the sites are
distinct. The uniform bound of
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
with lower cutoff one bounds $\log(F_h(b)/b)$ independently
of $h$. Write $F(b)$ for the finite limit of $F_h(b)$.

For each $M$ take the first $h$ with
$$
 V_h=\frac{T^h b+1}{3^{J_h(b)-M}}
     =\frac{3^M}{2^h}F_h(b)\left(1+\frac1{T^h b}\right)<9/4 .
$$
For fixed $M$ this quantity starts above the threshold and
tends to zero. No step reduces it by more than a factor of
two. Hence $9/8\le V_h<9/4$. As $M$ grows, $h\to\infty$ and
$$
 h=M\log_2 3+O_b(1),\qquad
 R=2^h/3^M\le2F(b)
$$
eventually. Put $D=T^h b$ and $e=J_h(b)-M$. Since $D\to\infty$
we have $e\to\infty$ as well.

Use the merger of §3 on $x,3^e x+D$. Since $e\le h-M$ and
$3^{75}<2^{119}$, we have $(75/4)(\log_2 3-1)<11$.
Thus (5) fits within $t=11M$ for large $M$. Append ones
to reach exactly $t$, retaining equality and the count gap
because the two paths have met. The same choice is available
with $t=15M$.

Choose a fixed integer $g\ge1$ with $(3/2)^g>2F(b)$. For
$x=3^M u$ require the chosen word and
$$
                 2^h u+b+1\equiv0\pmod{3^g}.
$$
The first condition fixes $u$ modulo $2^t$ and the second
fixes a unit modulo $3^g$. Take the unique simultaneous lift
in $[2^t3^g,2^{t+1}3^g)$. It gives $v_3(x)=M$. Set
$$
              v=2^h u+b,\qquad z=2^g(v+1)/3^g-1 .
$$
Here $v=Rx+b$, so $z$ is positive and smaller than $x$
eventually by the fixed strict margin $(2/3)^g 2F(b)<1$.
The first $g$ steps of $z$ are odd and reach $v$, as the site
plus one is multiplied by $3/2$ each time and starts divisible
by $2^g$. The next $h$ steps lift the bits of $b$ and reach
$D+3^{M+e}u=D+3^e x$. The final $t$ steps merge this path
with the reference at $T^t x$. Thus
$$
 s=g+h+t,\qquad J_s(z)=g+(M+e)+(J_t(x)-e)=J_t(x)+M+g .
$$
Both $s$ and $\log_2 x$ are bounded by
$t+M\log_2 3+O_b(1)$, at most $t+2M$ eventually. These
witnesses give the claimed finite tests. Each such test
restricts the unrestricted one, so §2 proves the converse.
