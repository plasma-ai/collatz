---
name: theory/models_computation/non_well_founded_loop_exclusion/L14493_weights_on_consecutive_digits/_proof
desc: |
  Compare multiplication by two and three on long strings of
  digits, then use visits from prescribed end digits.
tags: []
sources: []
created: 2026-12-23T06:55:09Z
updated: 2026-12-23T06:55:09Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L14493_weights_on_consecutive_digits/_proof

***

For [[theory/models_computation/non_well_founded_loop_exclusion/L14493_weights_on_consecutive_digits/_index|L14493]]
take $b,k,N,V$ as stated. We first show why the two shortcut
branches suffice even when multiplication by two and by three
both act on whole blocks of digits of the base.

## Keeping the carries

Let $\phi$ on $\mathbb R/\mathbb Z$ read the first $k$ fractional
digits, using terminating expansions on boundaries. Write
$$
 S_h(x)=\sum_{j=0}^{h-1}\phi(b^jx),\qquad \mu=\int_0^1\phi(x)\,dx.
$$
For $0\le x<1$ write $b^h x=u+z$ with $u$ integral and
$0\le z<1$. Subdivide $[0,1)$ at $1/3,1/2,2/3$ into intervals
closed on the left. Let $v$ be the midpoint of the interval of
$z$, fix $B=b^s\ge24$ and set $t=\lfloor Bv\rfloor$.
The three numbers $t/B,(t+1/2)/B,(t+2/3)/B$ are within $1/B$
of $v$ and belong to the same interval. Thus
$$
 \left\lfloor2t/B\right\rfloor
 =\left\lfloor(2t+1)/B\right\rfloor=\lfloor2z\rfloor,\qquad
 \left\lfloor(3t+2)/B\right\rfloor=\lfloor3z\rfloor.
$$
For $m=B(b^h+u)+t$ the block of $h$ digits above the last
$s$ places in $m,2m,2m+1,3m+2$ therefore reads the first
$h$ fractional digits of $x,2x,2x,3x$, respectively. An
initial block is present in all four numerals. Up to $O(1)$
the weight sums are the corresponding $S_h$, since only
boundedly many windows meet the ends or lie outside the block.

The steps $2m\to m$ and $2m+1\to3m+2$ lie above the cutoff
for large $h$. Hence
$$
 S_h(2x)\ge\max(S_h(x),S_h(3x))-O(1).
$$
All three integrals equal $h\mu$. Each of the two differences
with $S_h(2x)$ is bounded on one side and has mean zero, so its
$L^1$ norm is bounded. On each residue class of the index modulo
$k$, the centered terms in $S_h-h\mu$ use disjoint digits. They
are independent under Lebesgue measure. The fourth moment in a
single class is $O(h^2)$ since every index must repeat for a
nonzero term. The triangle inequality gives a fourth norm of
$O(\sqrt h)$ also for the whole centered sum. For $a=2,3$ use
$\|F\|_2\le\|F\|_1^{1/3}\|F\|_4^{2/3}$ to obtain
$$
              \|S_h(a\cdot)-S_h\|_2=O(h^{1/3}).
$$

## Frequencies on a geometric progression

For an integer $q$ with $b\nmid q$ put
$C(q)=\sum_{i=0}^{k-1}\widehat\phi(b^i q)$. The function $\phi$
is constant on each interval of length $b^{-k}$ of its grid,
so its coefficients vanish at nonzero multiples of $b^k$.
For $k-1\le j<h$, the coefficient of $S_h$ at $b^j q$ is
$C(q)$. For $k\le j<h$, the coefficient of $S_h(a\cdot)$ there
is zero if $a\nmid bq$. Otherwise divide the frequency by $a$.
If $a\mid q$ the quotient has the same exponent $j$ of $b$.
If $a\nmid q$ but $a\mid b$, the exponent is $j-1$.
Consequently the coefficient is independent of $j$ in all cases.
By Parseval its difference from $C(q)$ has square at most
$O(h^{2/3})/(h-k)$, and hence vanishes. Thus
$$
 C(q)=
 \begin{cases}
 C(q/a),& a\mid q,\\
 C(bq/a),& a\nmid q,\ a\mid b,\\
 0,& a\nmid bq .
 \end{cases}
$$
If either prime is absent in $b$, remove all its factors
from $q$ to get zero. If $6\mid b$, write $b=2^u d$ with
$d\ge3$ odd. Remove all factors of two from $q$. For odd
$q$ the relation gives $C(q)=C(bq/2)=C(dq)$. Iterate and
use Fourier decay. Again every $C(q)$ vanishes.

Write $f=\phi-\mu$ and put
$$
 Pf(x)=b^{-1}\sum_{j=0}^{b-1}f((x+j)/b),\qquad
 g=\sum_{i=1}^{k-1}P^i f.
$$
Each application averages away a digit, so $P^k f=0$.
At frequencies $q$ not divisible by $b$, the coefficient
of $f+g$ is $C(q)=0$. At $bq$ the coefficient is that of
$g$ at $q$, since $\widehat{Pf}(q)=\widehat f(bq)$.
Hence $f(x)+g(x)=g(bx)$ on every digit interval. Summation
telescopes and gives $V(n)=\mu L+O(1)$ on numerals of
length $L$. For a fixed integer $z>N+1$ the $j$ halvings
from $2^jz$ to $z$ give $\mu\ge0$ on letting $j$ tend to
infinity. The $j$ odd steps from $2^jz-1$ to $3^jz-1$ give
$\mu\le0$. This proves the first assertion, including the
case of nonnegative weights by their mean.

## Visits with both ends prescribed

After cancellation the data of the second assertion determine
$V$. We give the visit argument for these data, allowing
different lengths at the two ends. Fix a leading block of
value $p$ and length $l$, a trailing block of length $r$,
and a total length congruent to $D$ modulo $s$. One may
always prescribe a nonempty leading block. Fix $y\ge N$
prime to three. We reach $y$ from these data without going
below $N$.

First merge $b^r$ consecutive starts. With $t$ low bits of
the first start prescribed, the sites at time $t$ are affine
in the unread quotient $v$ with slopes $3^j$ for the respective
odd counts $j$. This follows by induction on $t$. Each slope
is odd, so we can prescribe any number of low bits of one site.

If one site $x_1$ has $g>0$ more odd steps than $x_2$, the
difference $I=x_1-3^gx_2$ is fixed. If zero, prescribe a joint
odd step to replace it by $(1-3^g)/2$. For nonzero $I$ put
$a=\nu_2(I)$ and prescribe $x_2\equiv2^a\bmod 2^{a+1}$. The
first site is divisible by $2^{a+1}$. After $a$ joint halvings
a further step reduces $g$ by one. Once counts agree, order
the sites as $x,x+H$. For positive even $H$ halve both.
For $H>1$ congruent to $1$ or $3$ modulo four prescribe $x$
congruent to $1$ or $2$, respectively. Two steps restore equal
counts with gap $(3H+1)/4$ or $(3H-1)/4$. For $H=1$ prescribe
$x=8u+4$. Both reach $3u+2$ in three steps with one odd step.
These operations merge each start in turn without breaking
an earlier agreement.

Thus for some $t,h,a,c$ and all large $v$,
$$
 T^t(2^t v+a+i)=3^h v+c
 \qquad (0\le i<b^r).
$$
Extend the common path by any prescribed parities, updating
$t,h,a,c$. After an odd step the new constant is prime to
three. Powers of two exhaust the units modulo $3^h$ in period
$\lambda_h=2\cdot3^{h-1}$ for $h\ge1$, by
$\nu_3(4^{3^j}-1)=j+1$ from successive cubing. We may arrange
$$
                  v=(2^q y-c)/3^h
$$
integral for an unbounded progression of $q$. The resulting
starts are $2^{t+q}y/3^h+O(1)$. At all times up to $t$ each
site tends to infinity with $q$, after which $q$ halvings
reach $y$. The block includes the required suffix.

If $b$ is not a power of two, append one odd step. The
irrationality of $\log_b 2$ lets the base-$b$ logarithm of
$2^{t+q}y/3^h$ fall strictly inside
$$
    D-l+(\log_b p,\log_b(p+1))\pmod s
$$
with a fixed margin infinitely often. This gives the prefix
and length class for all starts at once.

For $b=2^\alpha$ append $e$ halvings, $d$ odd steps and one
halving, with the final counts again denoted $t,h$. Choose
$d\ge 1+\nu_3(\alpha s)$ so that
$$
 \log_2 y-h\log_2 3
 \in\alpha(D-l)+(\log_2 p,\log_2(p+1))\pmod{\alpha s}.
$$
This uses irrational rotation in $d$, independently of $e$.
The last $d+1$ steps give $c\equiv-1/2\bmod3^d$. Choose
$q_0$ solving $2^{q_0}y\equiv-1/2\bmod3^d$ and then
$e\ge0$ so $t+q_0\equiv0\bmod{\alpha s}$. The solutions of
$2^q y\equiv c\bmod3^h$ reduce to $q_0$ modulo $\lambda_d$.
Since $\gcd(\alpha s,\lambda_h)$ divides $\lambda_d$, we can
also impose $t+q\equiv0\bmod{\alpha s}$. The same prefix and
length conclusion follows.

Choose the data of a minimum of $V$ above or at $N$. The
constructed path gives the minimum at $y$. For $3\nmid b$,
two choices of one free digit differing by one give distinct
residues modulo three, so every type has a representative
prime to three. This proves the second assertion.

## Application to the weights stage

In the forward encoding write $n=2^\nu M+u$ with $9\le M<18$
and $0\le u<2^\nu$. The string has a left marker, the two
ternary digits of $M-9$, the $\nu$ binary digits of $u$
including leading zeros, and a right marker. In reverse use
the reversal of the binary numeral without its leading one,
with the two markers also interchanged. Section 8.2 of
[[../library/nashida_2026_arctic_interpretation_barriers/_index|Nashida]]
gives the simulations from $62$ onwards and embeds these
strings with $w-1$ extra right markers at each end.

Sum the weights of all overlapping windows of length $w$,
marking the first one if the root uses dependency pairs.
Each step replaces just the affected list of windows, with
marked initial windows at a marked root. Weak orientation of
all the constraints gives a sum at the starting point at least
as large as the sum at the next point. Section 8.3
places this weights stage before graph or usable-rule
restriction. Thus the comparison applies for
every $n,T(n)\ge\max(72,9\cdot2^{w-1})$.

Except for bounded end terms this is a sum on ordinary binary
windows, reversing the argument of the weight in the reversed
system. By the first assertion it telescopes. Each binary tail
has at least $w-1$ letters, so the remaining weights depend
only on its first and last $w-1$ letters and, in the forward
case, on $M$. These are fixed binary blocks at the ends. The
visit argument above applies to each possible type, and all
types have representatives prime to three. Hence the endpoint
sums agree. Every step in every such simulation preserves
weight and survives to the next round. For flat context closure
with root labeling each letter carries its right neighbor with
fixed terminal context. If the previous label could change,
the rule includes that preceding letter. The argument is then
the width-two argument with this boundary convention.

For $w=2,3$ the cutoff is $72$. By Lemma 5.6 and Section 8.1
each positive-length segment for the shortcut map in the family
has a parity word built from $10110110$ and $10110110110$.
Its start has the form $a+2^m t$, $0\le a<2^m$ and $t\ge1$.
At total length $m\ge8$, a prefix of length $i$ has at least
$i/2$ odd steps. The start is at least $2^m$, so every site through time $m$ is at least
$2^{m-i}3^{i/2}\ge3^{m/2}\ge81$. This covers the family
in Question 2.
