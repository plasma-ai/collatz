---
name: theory/g2_divergence/L14436_rational_heights_of_critical_rotation_windows/_proof
desc: |
  A split in a rotation interval forces two different numerators
  in one binary class. Avoiding the shorter part gives a periodic
  suffix. Deleting points from a convergent partition computes the
  measure of avoidance. Comparing each clipped block with a
  translated grid controls the full law at growing widths.
tags: []
sources: []
created: 2026-12-23T03:08:44Z
updated: 2026-12-23T03:08:44Z
---

# theory/g2_divergence/L14436_rational_heights_of_critical_rotation_windows/_proof

***

We prove [[theory/g2_divergence/L14436_rational_heights_of_critical_rotation_windows/_index|the word and orbit bounds in L14436]].
The argument uses the affine shortcut identity and the rotation
partition. Only the lower bound $8/113$ uses the fact that
$\alpha$ is not quadratic. We prove this fact by a determinant
estimate. For (5) and (6) we compare the clipped sums directly
with a grid, then use the product identity on distinct states.

## One word and one denominator

For a binary word $V$ of length $\ell$ put $s(V)=\sum_t V_t$.
The composition of its prescribed branches is
$$
 x\longmapsto\frac{3^{s(V)}x+A_V}{2^\ell},\qquad
 A_V=\sum_{t:V_t=1}2^t 3^{s(V[t+1,\ell))}.
$$
This follows by composing one more branch at the right. In every
rotation factor $V$ the count $s(V)$ differs from $\ell\alpha$
by less than one, by telescoping the floors. Thus $3^{s(V)}<3\cdot2^\ell$.
Apply this also to the suffix starting at each one. Its count
includes that one, so the corresponding summand in $A_V$ is less
than $2^\ell$. Hence $0\le A_V\le\ell 2^\ell$.

A prescribed inverse branch $y\mapsto(2y-w)/3^w$ for $w=0,1$
preserves odd denominators and gives parity $w$. Iterating
backwards from zero supplies a follower of every finite binary
word. Thus the minimum defining $H$ exists, including for words
outside the rotation language.

For a rotation word $W$, keep the same positive odd denominator
$R$ along a follower of height $H$, writing $P_t$ for the possibly
unreduced numerators. Then
$$
 2P_{t+1}=3^{w_t}P_t+w_tR,\qquad |P_t|\le(3+t)H.
$$
Two equal factors of length $n$ give starting numerators congruent
modulo $2^n$, by subtracting their affine identities. If the
numerators are equal at dates $a<b$, the common future makes
$W$ a prefix of the completion with preperiod $a$ and period $b-a$.

Take $j=j(W)$, which is at most $m$ by repeating the whole word.
The length-$n$ rotation factors number at most $n+1$ because
the phases are cut at $0,-\alpha,\ldots,-n\alpha$ modulo one.
For $j\ge2$ take $n=\min(j-2,\lfloor(m-1)/2\rfloor)$. The first
$n+2$ length-$n$ factors fit, as $2n+1\le m$. Two agree, and
both dates are less than $j$. Their numerators differ by minimality
of $j$, giving $2^n\le(2m+6)H$. The lower bound in (1) for $j=1$
follows from $H\ge1$.

For an attaining completion $UBBB\cdots$ write $i=|U|$, $d=|B|$,
$r=s(U)$ and $D=2^d-3^{s(B)}$. The integer $D$ is nonzero and odd.
The $B$ composition fixes $A_B/D$, so the starting rational is
$$
                  X=\frac{2^i A_B-D A_U}{3^r D}.             \tag{7}
$$
Inverting the prescribed branches around the fixed point verifies
the closing block. The same inverse construction gives the prefix.
Both $U$ and $B$ lie in $W$, so $|D|\le2^{d+1}$ and the two entries
in (7) have magnitude at most $(2j+6)2^j$. Indeed the numerator
is bounded by $(d+2i)2^j$ and the denominator by $6\cdot2^j$.
Change both signs if necessary. This proves (1).

For all sufficiently large $m$, if $j>m/3$ then (1) puts the
word above the cutoff $2^{m/4}$. If $j\le m/3$, (7) is the unique
least-height follower as a rational number. Indeed any two followers
of height at most $(2j+6)2^j$ have cross determinant divisible by
$2^m$ by the common word identity. Its magnitude is at most
$2(2j+6)^2 2^{2j}<2^m$. Reducing (7) decides the cutoff in this case.

## Where two continuations occur

Write $z_t=\{u+t\alpha\}$. The intervals of the length-$(h-1)$
partition are closed on the left and open on the right. Adding
$-h\alpha$ splits just one interval. If $z_0,\ldots,z_{m-h}$ meet
both parts, two length-$(h-1)$ words agree with different following
bits. Then $j>h$. Indeed if $i+d\le h$, after at most $i$ letters
both copies are in the periodic tail and agree on at least $d-1$
letters there. Their last $d-1$ common letters force the next bit
by the equal weight of all rotations of a period.

Here are the two continued fraction facts needed for this cut.
Take sufficiently large consecutive denominators $a<b$ with
numerators $p_a,p_b$. The errors $a\alpha-p_a,b\alpha-p_b$
alternate in sign and have decreasing magnitudes $\delta_a,\delta_b$.
In fact, writing the next complete quotient after $p_b/b$ as
$\xi>1$, we have $\alpha=(p_b\xi+p_a)/(b\xi+a)$, so the first
error is $-\xi$ times the second. The determinant of the two
convergent pairs is $\pm1$ by the continued fraction recursion.
Thus $b\delta_a+a\delta_b=1$.

For $a\le h<b$ the shorter part of the split interval has length
$\delta_a$. The two lengths are the minima of $\{t\alpha\}$ and
$1-\{t\alpha\}$ over $1\le t\le h$. To bound both below, express
$(t,k)$ in the integral basis $(a,p_a),(b,p_b)$. For $0<t<b$
the first coefficient is nonzero, and if the second is nonzero
their signs are opposite. Thus $|t\alpha-k|\ge\delta_a$ for every
integer $k$. Taking $t=a$ attains this bound on one side.

Any $a+b$ consecutive samples have gaps $\delta_a,\delta_b$.
Orient the circle so a step of $a$ in index advances by $\delta_a$.
Number the samples from zero. Send an index below $b$ to that
index plus $a$, and every other index to that index minus $b$.
This permutation is addition of $a$ modulo $a+b$, with one cycle
by coprimality. Its positive advances sum to one by the determinant
identity. These are therefore the successive gaps. Every half-open
arc of length at least $\delta_a$ contains a sample, even at equality.

## Minimum over phases

Use $h=q-1$ and the pair $q_-,q$. At least $q_-+q$ samples are
available, so both parts are hit and $j\ge q$. If $J>q$, use
$h=J-1$, now in $[q,Q)$. Exactly $q+Q$ samples are available,
so again both parts are hit and $j\ge J$.

To attain the bound, let $p$ be the numerator at $q$. The count
in $q$ steps from $z$ is $\lfloor z+q\alpha\rfloor$. It equals $p$
except on one half-open arc of length $\delta_q$. Removing the
final sample of the $q+Q$ partition merges a $\delta_q$ gap and a
$\delta_Q$ gap. Thus some translate of the remaining $q+Q-1$
samples misses the exceptional arc. Consecutive counts agree, so
subtracting them gives period $q$ on $2q+Q-2$ letters. Truncate
on the right if $m$ is smaller. Otherwise extend the same rotation
on the left by $m-(2q+Q-2)$ letters. In either case $j\le J$.
Since $J\le m/2$ throughout the specified range for large $q$,
(1) proves (2). At $m=2Q+q-2$ both successive formulas for $J$
give $Q$, and the next length interval starts there.

At every large $m$ some word has
$H(W)\ge2^{\lfloor m/2\rfloor-1}/(2m+6)$. Put $h=\lfloor m/2\rfloor$
and take the largest convergent denominator $a\le h$. Translate
the two samples at $0,a$ to opposite sides of the cut, each at
distance $\delta_a/2$ from it. Both parts have length at least
$\delta_a$ and both samples are available. Their unequal next
bits give distinct numerators congruent modulo $2^{h-1}$.

## The phase distribution

Suppose $q\le h<Q$ and $3h\le m$. The longer part at the cut
is always hit. Indeed among the first $2h$ samples, each of the
first $h$ has another sample ahead on the circle by stepping
forward in index by a minimizer of $\{t\alpha\}$ for $1\le t\le h$.
For each of the last $h$ step back by a minimizer of $1-\{t\alpha\}$
in the same range. Thus every circular gap is at most the longer
part's length. The $m-h+1$ available samples include these $2h$.

It follows that $j\le h$ requires missing the shorter part. Conversely
that part, translated by $h\alpha$, is $[0,\delta_q)$ when
$q\alpha=p+\delta_q$ and $[1-\delta_q,1)$ for the other sign.
This follows from the two endpoints $-h\alpha$ and $-(h-q)\alpha$.
Thus $z_t$ belongs to it exactly when the $q$-count ending at
$t+h$ differs from $p$. Missing it for $0\le t\le m-h$ makes the
suffix from $h-q$ periodic with period $q$, by differencing again.
This gives $j\le h$ and proves the asserted probability identity.

For $M$ samples the measure of translations avoiding a fixed
arc of length $\delta_q$ is the sum of $(g-\delta_q)_+$ over
the circular gaps $g$. At $M=q+Q$ it vanishes. Remove the last
$r\le q$ samples. No two are neighbors, as their index differences
are below $q$. Each has an incoming gap $\delta_q$ and outgoing
gap $\delta_Q$ in the chosen orientation, so contributes $\delta_Q$
after removal. At $M=Q$ all remaining gaps are at least $\delta_q$.
Further deletions preserve that property, and the gap sum becomes
$1-M\delta_q$. This proves (3).

## Matching the height cutoff

At $m=2Q+q-2$, (2) gives minimum log height $Q+O(\log m)$, which
exceeds $m/4$ eventually. For the opposite bound use
$m=4q+\lceil8\log q\rceil$. Avoiding the exceptional $q$-count
arc for $m-q+1$ samples gives a pure period as above. By (1)
its height is at most $(2q+6)2^q\le2^{m/4}$ for large $q$.
Adding a sample costs at most $\delta_q<1/q$ in measure. Therefore
$$
 C_m\ge F_q(m-q+1)\ge F_q(3q)-O((\log q)/q).
$$

For the converse take an arbitrary large $m$, put
$h=\lceil m/4+\log(2m+6)\rceil+2$ and choose the consecutive
denominators $q\le h<Q$ afresh. By (1), every word below or at
the cutoff has $j\le h$. As $3h\le m$ eventually,
$$
 C_m\le F_q(m-h+1)\le F_q(3q)+o(1).
$$
Indeed $m-h+1\ge3h-O(\log h)\ge3q-O(\log q)$ by eventual
monotonicity of $3t-c\log t$ for fixed $c$. The same cost per
sample applies. This proves equality of the upper limits in (4).

## A positive lower bound

Write $r=Q/q$ and $s=\delta_q/\delta_Q$. If $r\ge4$ infinitely
often, $F_q(3q)\ge1-3/r\ge1/4$ there. Otherwise all late ratios
are below four. If infinitely many partial quotients are at least
three, the corresponding late ratios satisfy $r>3+1/4$ since
$q_-/q>1/4$. This gives $F_q(3q)\ge1/13$ along those indices.

In the remaining case all late partial quotients are ones and twos.
They cannot be eventually constant, since that would make $\alpha$
quadratic by the continued fraction recursion. We verify the required
nonquadraticity below. Infinitely often a two follows a one. At such
late steps $r>18/7$ and $s<11/4$. Indeed for $0<v<1$ and
$a,b\in\{1,2\}$ one has $1/3<1/(a+1/(b+v))<3/4$.
Use this for the reversed quotients before the one and for the
forward quotients after the next digit. Thus
$r=2+1/(1+w)$ with $w<3/4$ and $s$ is the next complete quotient,
at most two plus a fraction less than $3/4$.
Since $2<r<3$, (3) and $Q\delta_q+q\delta_Q=1$ give
$$
 F_q(3q)=\frac{r-2}{1+rs}
 >\frac{18/7-2}{1+(18/7)(11/4)}=\frac8{113}.
$$
The expression increases with $r$ and decreases with $s$.
Thus in every case $F_q(3q)>8/113$ for infinitely many $q$.
This proves (4) subject to the following fact.

## Why the slope is not quadratic

Here is a determinant proof for this particular slope. Unique
factorization makes $\alpha$ irrational. Suppose it is quadratic
and fix a positive integer $D$ with $D\alpha$ an algebraic integer.
For an integer $n\to\infty$ take $N=n^4$ distinct real points
$z=i+j\alpha$ with $0\le i,j<n^2$. Form the square determinant
$A(u)$ with these columns and rows
$$
                 (uz)^p 3^{kuz},
       \qquad 0\le p<n^3,\quad 0\le k<n.
$$
Rows with $p=0$ use the constant monomial one.

We have $A(1)\ne0$. A nonzero combination of the row functions
is a sum of polynomials of degree below $n^3$ times exponentials
with different real exponents. With $\ell$ nonzero polynomial terms
it has fewer than $\ell n^3$ distinct real zeros. For $\ell=1$ this is the
polynomial bound. Otherwise divide by one exponential, differentiate
$n^3$ times and use Rolle's theorem and induction. Each remaining
polynomial retains its degree since its new exponent is nonzero.

At $u=1$, $3^{kz}=3^{ki}2^{kj}$ is an integer. Multiplying each
row by $D^p$ therefore gives a nonzero algebraic integer determinant.
The entries under the other embedding have magnitude at most
$\exp(O(n^3\ln n))$ because both conjugates of $z$ are $O(n^2)$.
Expanding the determinant costs at most $N!$ times the product
of these bounds. Its norm is a nonzero integer, and the row
multipliers also have product $\exp(o(N^2))$. Hence
$|A(1)|\ge\exp(-o(N^2))$.

On the other hand, expand each row in powers of $u$. A row term
of degree $b$ is a scalar multiple of the vector $(z^b)_z$.
Nonzero determinants require distinct degrees, of total at least
$N(N-1)/2$. All entry series have nonnegative coefficients. Thus
the absolute sum at $u=1$ of the surviving determinant terms is
at most $2^{-N(N-1)/2}$ times the sum of absolute permutation
terms at $u=2$, allowing all degree choices there. Every entry
at $2$ is at most $\exp(O(n^3\ln n))$. Consequently
$$
            |A(1)|\le2^{-N(N-1)/2}\exp(o(N^2)),
$$
a contradiction.

## From a clipped word to a rotation

Fix any event $A\subseteq\{0,1\}^m$. Take full consecutive blocks
of $b$ bits from the beginning of $w$ and leave fewer than $b$ bits
at the end. In a full block write $s$ for its initial buffer,
$s'_i$ for the buffer after $i$ bits and $J_i$ for the count of
ones in those bits. Let $P'_i,L'_i$ be the two losses accumulated
within the block, and let $E=P'_b+L'_b$. For $0\le i\le b$,
$$
 J_i=i\alpha-s+s'_i+P'_i-L'_i .
$$
Since $0\le s'_i\le1$ and $|P'_i-L'_i|\le E$, an index with
$\|i\alpha-s\|>E$ has
$J_i=\lceil i\alpha-s\rceil$. This is the only integer between
$i\alpha-s-E$ and $i\alpha-s+1+E$.

Let $p/b$ be the convergent. The $b$ phases
$z_i=\{i\alpha-s\}$ for $0\le i<b$ lie within $1/b$ of the
translated grid $\{ip/b-s\}$ in its permuted order. Indeed
$|b\alpha-p|<1/b$ by the determinant identity with the next
convergent, and $\gcd(p,b)=1$. Each arc of length $a$ thus contains $ba+O(1)$
of the phases, by enlarging and shrinking the arc by $1/b$ at
each end. Consequently only $O(1+bE)$ indices can have
$\|i\alpha-s\|\le E$, including the one additional endpoint
$i=b$. This estimate also holds trivially when $E\ge1/2$.

For a start $i$ with $0\le i\le b-m$, if all indices $i$ through
$i+m$ avoid that exceptional set, the ceiling counts there
are floors plus one. Their successive differences give exactly
$W_m(z_i)$. Each exceptional index affects at most $m+1$ starts.
Also the event $W_m(z)\in A$ is a union of at most $m+1$ half-open
intervals, since only the cuts at $-j\alpha$ for $0\le j\le m$
can change the word. Thus among all $b$ phases the number passing
the ideal test is $b\nu_m(A)+O(m+1)$.

The last $m-1$ starts in a block may cross its boundary or fail to
give a full window. Allowing for them, the number of starts in
the block giving complete windows in $A$ is
$$
 b\nu_m(A)+O((m+1)(1+bE)).
$$
Let $D$ count complete windows in $A$ in the whole word. Summing
over full blocks uses $\sum E\le V$. The remaining starts cost
at most $b$, giving
$$
 |D-N\nu_m(A)|\ll (m+1)(N/b+bV)+b .
$$
Because $D\le N-m+1$, replacing $D/N$ by $D/(N-m+1)$ costs at
most $(m-1)/N$. This proves (5) with a constant independent of
$A$ and $m$.

## Two growing widths on the same path

On a fixed positive integer orbit with distinct states, the sum
of the increments before clipping gives
$$
 P_N-L_N+s_N
 =\sum_{i<N}(w_i-\alpha)
 =\log_3(x_N/x_0)-
   \sum_{\substack{i<N\\ w_i=1}}\log_3(1+1/(3x_i)).
$$
The second equality follows by multiplying the shortcut ratios.
The correction sum is $O(\log(2N))$ since the distinct positive
integers $x_i$ have reciprocal sum at most $\sum_{j=1}^N 1/j$.
Using $x_N\ge1$ and $s_N\le1$ gives
$L_N\le P_N+O_{x_0}(\log(2N))$. Thus $V=o(N)$ along the specified
horizons.

The largest convergent denominator $b\le\sqrt{N/(1+V)}$ therefore
tends to infinity. We have $bV/N\le1/b$ and $b/N\le1/\sqrt N$.
For $m\le\lfloor\sqrt b\rfloor$, (5) applied to the height event gives
$|C_{N,m}-C_m|\ll b^{-1/2}+N^{-1/2}$ uniformly.

Choose $m_0(N)$ as the largest width $2Q+q-2$ at most
$\lfloor\sqrt b\rfloor$ from consecutive denominators. Choose
$m_1(N)$ as the largest width $4q+\lceil8\log q\rceil$ below or
at the same cutoff with $F_q(3q)>8/113$. Both choices exist
eventually and tend to infinity since each list is unbounded.
At the first width (4) gives zero phase mass. At the second
the lower estimate from the cutoff comparison gives phase mass
at least $8/113-O((\log q)/q)$. Applying the uniform error at
both widths proves (6).
