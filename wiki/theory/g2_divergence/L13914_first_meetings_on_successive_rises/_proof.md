---
name: theory/g2_divergence/L13914_first_meetings_on_successive_rises/_proof
desc: |
  Compare two lists on the same ternary input. A signed
  inverse contracts through the first run except on the
  branch that gives the second list.
tags: []
sources: []
created: 2026-12-16T11:52:00Z
updated: 2026-12-16T11:52:00Z
---

# theory/g2_divergence/L13914_first_meetings_on_successive_rises/_proof

[[theory/g2_divergence/L13914_first_meetings_on_successive_rises/_index|..]]

***

Use the [[theory/g2_divergence/L13914_first_meetings_on_successive_rises/_index|sample and notation of the statement]].
All logarithms in the binary entropy $H_2$ have base two.

## Two families of congruence tests

Take a single random ternary integer $d$ uniform in $4\bmod27$,
meaning that every next trit is independent and uniform.
On these ternary inputs a unit means nonzero modulo three.
Use the **same** $d$ in both families $q=0,1$. The possible signed
offsets consist of $(h,c,i)=(0,-1,0)$ and all negative odd
$c<-1$ that first reach $-1$ under the signed shortcut after
$h$ even and $i$ odd steps. Such a path ends with an even step,
and $|c|<2^h$ since odd steps before the hit increase magnitude.
In fact $i\le h/\log_2(4/3)$ since on negative odd inputs of
magnitude at least three each such increase is by a factor at
least $4/3$.

Start at $Z=2^{h+q}(d+1)+c$. Read an arbitrary reverse shortcut
word, using either $x\mapsto2x$ or $x\mapsto(2x-1)/3$ whenever
integral at three. Stop at the **first** length $b$ with $j$
odd inversions and $3^j>2^{b+h+q}$. Require a finite stop
and a unit at the stop. A fixed successful word gives an event
modulo $3^{j+1}$. Assign the least successful $i$ in family
zero if one exists. Otherwise assign $*$ if family one succeeds,
and infinity if neither succeeds.

Here is why a finite test really gives a meeting. Write
$f_i=(3/2)^i(d+1)-1$ for $0\le i\le a$. For $i\le a$ the
start $Z$ differs from $c$ by a multiple of $2^{i+h}$.
It follows the same signed word to $2^q(f_i+1)-1$. Reversing
from $Z$ at the stop gives a positive unit for ordinary integer
$d$, since integral parents of positive integers are positive.
Its size is at most $2^{b+h+q}(d+1)/3^j<d$ once $2^{b+h+q}<d$.
For $q=0$ it therefore meets by date $i$. For $q=1$ it visits
$2f_i+1$. For $i<a$, $T(2f_i+1)=2f_{i+1}+1$.
Since $f_a\equiv2\bmod4$,
$$
            T^3(2f_a+1)=(3f_a+2)/4=T^{a+2}d .
$$
Thus every fixed successful test with $i\le a$ works on
all sufficiently large rows in its class.

## Removing long visits

Put $X=2^m$, $L=\lfloor.96m\rfloor$. The sample size
$M=2^{m-p}/27+O(1)$ is $\gg X^{.98}$. The targets $T^N d$
are distinct since the fixed parity word gives an affine map
of positive slope. They are below $U=3X(3/2)^{m/50}$ since
$T(v)+1\le(3/2)(v+1)$.

For $n$ steps from the positive integers through $V$, the
number of distinct endpoints is
$$
      O\big((V/2^n+1)2^{.967n}\big).
$$
Indeed the first $n$ parities biject the residues modulo $2^n$.
With the first $j$ parities held fixed, adding $2^j$ to the
input changes the state at date $j$ by a power of three,
flipping the next parity. The starts with
more than $.61n$ odd steps therefore number at most
$(V/2^n+1)2^{nH_2(.61)}$. For the rest the endpoints are
at most $3^{.61n}(V/2^n+1)$ by expanding the recursion.
Both $H_2(.61)$ and $.61\log_2 3$ are below $.967$.

Thus $A=T^L([1,2X]\cap\mathbb Z)$ has size $O(X^{.969})$.
Its full forward closure contains at most
$$
              n|A|+O(U^{.967}),\qquad n=\lfloor\log_2 U\rfloor ,
$$
sites up to $U$. In any ordering of $A$, follow each start up
to but excluding the first repeat or first site already included.
The disjoint simple lists, some possibly infinite, cover the
closure. Remove the last $n$ sites of each finite list, or the
whole list if shorter. On the rest $T^n$ is injective, since
each image is still on its own list. Use the endpoint bound on
the remaining sites up to $U$.

Any meeting through $N$ with visitor duration at least $L$
puts the final target in that closure. Its fraction is
$O(2^{-m/700})$ since
$.967(1+\log_2(3/2)/50)<.978314<.98-1/700$.
Discard these rows when proving necessity.

## The cut on a visiting path

All targets are at least $d$ since $3^r>2^{r+1}$ for each
complete run length $r\ge2$. The output of each displayed
zero is one modulo three and has only the even parent. Hence
a first contact occurs at date zero or after an odd step.
Restart the visitor at its last site below $d$. This is an
odd unit since the next step reaches at least $d$.

Use the cut from the [[theory/g2_divergence/L13879_smaller_units_on_successive_rises/_proof|proof of L13879]],
sections on moving the cut and counting reverse words. Its
deterministic construction uses only the run lengths, positivity
and the duration cutoff. At a first contact after $t$ odd steps
of the current run, remove the last $t$ odd steps and associated
halvings from the visitor. The cut is $2^h(v+1)+c$ at the
current run start $v$, with $-2^h<c<0$. The signed path from
$c$ reaches $-1$ for the first time at the end. Indeed, the
last visitor step is even by first contact and $-1$ stays odd.
The first rise gives precisely the offsets of family zero.
Contact at $d$ itself uses $(0,-1,0)$.

For a cut at the start $d$ of the first rise with level $H$
and offset $z$, write $b$ for the preceding visitor duration,
$j$ for its odd count and $y$ for its restart. The cut gives
$b+H\le L$ and $2^H(d+1)+z\ge2^H d$. Since $d/2\le y<d$
and all later sites are at least $d$,
$$
 \frac{2^{b+H}}{3^j}
 =\frac{2^H y}{2^H(d+1)+z}
    \prod_{\substack{0\le i<b\\T^iy\ {\rm odd}}}
      (1+1/(3T^i y))<\exp(2L/(3X)).
$$
Thus $2^{b+H}<3^j$ by the integer gap, as
$2^L(1-\exp(-2L/(3X)))=o(1)$ and equality is impossible
for $b>0$. This supplies the required stopped prefix. Every
ancestor used by the visitor is a unit.

## Moving through the earlier rises

Here are the details isolating the exceptional date. Moving past
a zero in reverse replaces $(2^h,c)$ by $(C,D)=(2^{h-1},2^{h-1}+c)$.
To pass an earlier full run of $r$ ones, reverse $r$ visitor
gaps $g$ (one odd departure and the following even
departures, including a possible truncated final gap).
At each gap replace $D$ by $(2^gD-1)/3$ and
multiply $C$ by $2^{g-1}$. This is the cut of L13879.
In particular the output coefficient at the start of each full
run is at least two, and its signed offset $z$ has
$-C<z$ and $z+1<4C$ there. The proof there covers $r\ge2$,
including the case of equality. Consequently the signed
input to each full run obeys $|D|/C\le9$.

To see the coefficient rule, the start $u$ of a run of $r$
odd steps has $2^r\mid u+1$ and the pre-halving endpoint
satisfies $T^ru+1=(3/2)^r(u+1)$. Thus the term left to
multiply $u+1$ after reversing the $r$ gaps is
$C2^{\sum g-r}$. At each intermediate step the part subtracted
from the actual visitor site is integral. The signed inversions
are therefore integral as well.

At the newest run read the $t$ signed gaps from $-1$ backwards.
The first gap is odd by integrality at $-1$ and is at least
three since the last visitor step is even. A gap three gives
$-3$, which cannot be inverted again, so $t=1$ and the pair
after moving past the zero is $(2,-1)$. Otherwise the first
gap is at least five. For the negative magnitudes $w_i$ put
$u_i=w_i/2^{G_i-i}$ where $G_i$ is the sum of the first $i$
gaps. The recursion $3w_{i+1}=2^{g_{i+1}}w_i+1$ from
$w_0=1$ gives $u_1\le11/16$ and
$$
  u_{i+1}=(2/3)u_i+1/(3\cdot2^{G_{i+1}-i-1})
              \le(2/3)u_i+1/48 \qquad(i\ge1).
$$
Here $h=G_t-t$, so $D/C=1-2u_t$.
For $t\ge2$, $u_t<1/2$ and hence $D>0$. For $t=1$ the
gap $g\ge5$ gives $D=-(2^{g-2}+1)/3\le-3$ with
$|D|/C\le3/8$.

Positive signed integers stay positive on reversal. Negative
ones other than $-1$ cannot reach $-1$ on reversal. For these
two cases, each gap contracts $|D|/C$ by a factor at most
$3/4$, since a new negative odd magnitude $w$ is at least
three and the factor is $(2/3)/(1-1/(3w))$. Therefore a
negative ratio of magnitude at most $3/8$ gives a positive
signed input after one full run and the next zero.

From $(2,-1)$, if all gaps through the preceding full run
are one, the next cut site is $2(v+1)-1$ at its start $v$.
At $v=d$ this is divisible by three. Otherwise $v$ follows
a zero and is one modulo three, again impossible. If a gap
differs, discard the initial gaps of one on the signed path.
The first deviation is at least three. The same
recursion starting there bounds $u_i$ by $3/4$ (the added
term is now at most $1/12$). The signed ratio relative to
the coefficient starting at two has magnitude at most
$3/8$ by the end. If another zero precedes it, the next
signed input is positive.

Thus the sole case entering the first block with $D=-1$ is
contact at $a+2$ with newest gap three. Reverse the $a$ gaps
there. Drop any initial inverse gaps equal to one. The
remaining $i$ gaps give a signed path from $c$ to $-1$,
ending in an even step. The original cut is now
$2^{h+1}(d+1)+c$, where $h$ counts those signed even steps.
This is exactly a family-one test. In every other contact
past the first halving,
$$
          0< |z|/2^H \le 9(3/4)^a=:\epsilon_a             \tag{1}
$$
at the cut for $d$.

## Summing over offsets and reducing to finite words

For a stopped word of length $b$ with $j$ odd inversions
start from $2^H(d+1)+z$. The word imposes two classes
modulo $3^{j+1}$. In fact the reversed site has denominator
$3^j$ and numerator affine in $d$ with coefficient $2^{b+H}$.
Divisibility by $3^j$ implies integrality at every earlier
inverse step, by cancelling powers of two backwards. Exactly
two lifts give a unit. Under $d\equiv4\bmod27$ their fraction
is at most $18/3^j$, with an additional $O(1/M)$ in the
finite sample of size $M$. Give independent reverse letters
probability $3/4$ of an odd inversion. The word probability
is $P=3^j/4^b$, so $18/3^j<18\cdot4^{-H}P$. The stopped
words are prefix free. Sum over the offsets in (1) **once**,
regardless of the contact date. Their total fraction is
$$
       \ll \sum_{2^H\ge1/\epsilon_a}4^{-H}\epsilon_a2^H
          {}+O((L+1)2^L/M) = O(\epsilon_a^2+(L+1)2^L/M).
$$
Indeed each level has $O(2^H)$ offsets and at most $2^{L-H}$
stopped words per offset. This also bounds the rounding errors
for the two families. It avoids any factor depending on the
number of runs.

## Total variation

For either family $H=h+q$. On finite rows count only necessary
witnesses with $b+H\le L$. This is the cutoff supplied by the
long-visit deletion and the cut. The ternary model has no such
restriction. Put $R=\lfloor a\log_2(4/3)\rfloor$ and
$B_0=\lfloor m/2\rfloor$. For $h>R$ the same summation over
$O(2^h)$ offsets per level gives a cost $O(2^{-R})$.
For $h\le R$ a stop after $B_0$ requires at most
$(B_0+R+1)\log_3 2\le .65 B_0$ odd letters in the first $B_0$
trials for large $m$. Its prefix weight is at most
$\exp(-.02 B_0)$ by the binomial lower-tail bound for parameter
$3/4$. The factors $O(2^h4^{-h})$ sum to a constant. Add
$O((L+1)2^L/M)$ on the finite rows as above.

All tests retained with $h\le R$ and $b\le B_0$ have $i\le a$
and $b+H<L$. Their sufficiency applies on every finite row.
The tests together depend on only $B_0+1$ ternary digits.
The distribution of those digits differs from the ternary
model in total variation by $O(3^{B_0+1}/M)$, by counting
residues on a progression of step $27\cdot2^p$.

On the finite rows outside the discarded events, an actual
first meeting on the initial rise gives a family-zero test at
its own date. Each retained test gives a meeting by its assigned
date. Thus the least family-zero date is exact when present,
and otherwise family one detects precisely a first meeting at
$a+2$. The other rows have no meeting through $N$. Applying
the same finite tests in the ternary model and adding the
two tail errors gives total variation
$O((3/4)^a+2^{-m/700})$. This compares the entire alphabet.
In the fixed law the mass on numerical letters above $a+2$
tends to zero, giving the claimed later-contact limit.

## Finite upper and lower bounds

The [[theory/g2_divergence/L13914_first_meetings_on_successive_rises/evidence/_index|exact calculation]] bounds each
family separately. For one class modulo $3^r$ replace the cost
$18/3^j$ by $2\cdot3^{r-1}/3^j$. For $j<r$ check compatibility
and the unit condition directly. Keep the current residue
modulo $3^{\max(r-j,0)}$. A nonunit with known residue can
be rejected even before a stop, since only even inversions
could follow. At word length 36 charge each unstopped prefix
its full remaining weight $2\cdot3^{r-1}4^{-H}P$.

Enumerate signed offsets through $h=11$ by first hitting $-1$
from negative odd integers of magnitude below $2^{11}$.
After $e$ even steps the current magnitude times $2^e$
has never decreased. For $h>11$ a stop needs at least $r$ odd
inversions for $r=3,10$. Every reverse sequence through $r$
ones forces one initial residue modulo $3^r$. In the range
of negative odd offsets each residue occurs at most
$2^{h-1}/3^r+1$ times. Thus all higher levels cost at most
$$
  4^{-q}\big(1/(3\cdot2^{11})+2\cdot3^{r-1}/(3\cdot4^{11})\big).
$$
The resulting upper bounds for the two family probabilities
on $4\bmod27$ are $.144062$ and $.008005$. Their sum is
below $.15207$. The two events need not be independent.

For the lower bound on $*$ restrict to
$d\equiv922,40288\bmod59049$, two classes inside $4\bmod27$.
Family one with $(h,c,i)=(2,-3,1)$ gives $Z=8d+5$. Use
reverse gaps $2,2,1^7$. The first gap fails the stopping test.
From the second gap on, $b=j+2$ at each odd inversion and the
test is $(3/2)^j>32$, first true at $j=9$. A doubling cannot
make the test succeed. The resulting smaller unit is
$$
              y=(2^{11}(8d+5)-19427)/3^9 .
$$
The two residue representatives give $767$ and $33535$.
They check the trits only. The sampled starts also obey
the prescribed binary prefix.
Adding $3^{10}$ to $d$ adds $3\cdot2^{14}$ to $y$.
This certifies contact by $a+2$ since $T^3(8d+5)=3d+2$.
The family-zero conditional upper bounds in the two classes
are $.075$ and $.022$. A first meeting at $a+2$ therefore
has limiting mass at least
$(2-.075-.022)/2187>.00087$. This gives all the bounds in the statement.
