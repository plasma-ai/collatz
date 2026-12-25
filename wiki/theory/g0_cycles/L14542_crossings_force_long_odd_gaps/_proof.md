---
name: theory/g0_cycles/L14542_crossings_force_long_odd_gaps/_proof
desc: |
  Compute the denominator of each shifted difference. Follow both
  predecessors of a crossing and count the marked sites by their
  logarithms. Interlace two periodic choices of a single moving
  odd site to obtain positive rational cycles.
tags: []
sources: []
created: 2026-12-24T05:45:52Z
updated: 2026-12-24T05:45:52Z
---

# theory/g0_cycles/L14542_crossings_force_long_odd_gaps/_proof

***

Use the [notation of L14542](_index.md).

## 1. Selecting the shifts

The shortcut branches are $x/2$ and $(3x+1)/2$. For a rational
of odd denominator, parity means the parity of its numerator.
Composition in the prescribed order gives
$2^n x_n=3^K x_0+N(w)$, so the starting value must be $N(w)/D$.
Moving the first bit $a$ to the end gives a word $w'$ with
$2N(w')=3^aN(w)+aD$ by the sum formula. Since $D$ is prime
to six, all rotations have the same reduced denominator $d$.
The parity of each numerator is its first bit, so the prescribed
steps are actual steps. A repeated site before completing the lap
would give a period of the cyclic word, contrary to primitivity.
Each odd site is a unit modulo three by its incoming equation
$2^{e_{i-1}}x_i=3x_{i-1}+1$.

For $C\mid D$, the condition $C\mid N(w)$ is equivalent to
$d\mid b=D/C$. The order $s_b$ divides $g$ since $F_g=D$.
Reduction gives $s_d\mid s_b$, and $b\mid F_j$ holds precisely
for $s_b\mid j$. This proves the formula for $H_b$ in (1).

For $1\le j<g$, compose the $l=jP$ odd returns starting at $i$.
With an integer $N_i$ this gives
$$
  2^{E_i} B_i=N_i-F_j x_i.
$$
At each odd prime the denominator on the right has exactly the
exponent in $d/\gcd(d,F_j)$ since $x_i$ is reduced. The factor
$2^{\max(0,-k_i)}$ clears the binary denominator of $B_i$.
This proves (2), including prime powers shared by factors of $D$.

Oddness rules out $B_i=0$ unless $k_i=0$, which would repeat a
site. Since $\sum_i E_i=l\cdot n$ with $l$ the lag and $n$ the lap
length, $\sum_i k_i=0$. Thus the ratios $x_{i+l}/(2^{k_i}x_i)$
have product one and take values on both sides of one. Each of
the $H_b-1$ selected lags has at least one downcrossing.
The lag $K-l$ at $i+l$ gives the reciprocal ratio and therefore
as many downcrossings as the lag $l$ has upcrossings. The two
counts on a circular string agree. At a half lag the signs
reverse after half the lap. The first half of the edges therefore
contains an odd number of sign changes, and the other half
exchanges their directions. This proves the parity in (3).

Since $k_{i+1}=k_i+e_i-e_{i+l}$,
$$
              2^{e_{i+l}}B_{i+1}=3B_i+1-2^{k_i}.
$$
At a downcrossing $k_i>0$. For a selected lag (2) now makes
$B_i$ integral, and it is odd since $x_{i+l}$ is odd.
Hence $3B_i+1<2^{k_i}$ forces $k_i\ge3$. The ordered pair
of sites determines the cut and lag. If $X\le16M$, only
$k_i=3$, $B_i=1$ is possible. From $8x+1$ the next two odd
sites are $6x+1$ and $9x+2$, by exact division by four and
then two. This proves the peak assertion.

Under the additional inequality $X<9M+2$, take $b=d$. There
are no such pairs, so $H_d=1$. A proper divisor of $g$ divides
$g/\ell$ for some prime $\ell\mid g$. Thus $s_d=g$ holds
exactly when $d\nmid F_{g/\ell}$ for every such prime.
Each $F_{g/\ell}$ divides $D$, so this is (4). The order
modulo $d$ is the least common multiple of its orders on the
full prime powers dividing $d$. This gives the local order
condition by Euler's theorem.

## 2. Two predecessor lists

Assume $8X\le75M$ and $M\ge870$. Every gap is at most four
since $32M>3X+1$. A target $z$ with incoming gap $e$ has
$z\equiv(-1)^e\pmod3$ and predecessor $(2^e z-1)/3$.
All reductions use denominators prime to six.

Take any pair $u_0=x,v_0=8x+1$ counted by $J$. Use subscripts
for successive predecessors. The forward calculation above gives
$x\le(X-2)/9<25M/24$. Both targets must be $2\bmod3$ since
they are units. A gap one on the lower arm would go below $M$,
and a three on the upper arm would exceed $X$. Thus the first
gaps are three and one, with
$$
              u_1=(8x-1)/3,\qquad v_1=2u_1+1.
$$
In any pair $u,2u+1$ of units modulo three both residues are
two. Two gaps of one preserve this relation. On the second
and third reverse steps an upper three would give at least
$(256x-17)/27>X$ (the bound at the second step is larger).
A lower three with upper one gives $2z-1,z$ with
$z\ge(64x-11)/27>2M$. Both residues must now be one.
A gap four would exceed $X$ on either arm. Two gaps of two
preserve the relation and strictly increase both values, so
this would continue indefinitely, impossible on a cycle.

Hence both arms take ones on the second and third steps, giving
$$
        u_3=(32x-19)/27,\qquad v_3=(64x-11)/27.
$$
The fourth lower gap is three since one would go below $M$.
If the upper gap is three this gives case A. Otherwise
$$
       u_4=(256x-179)/81=2v_4-1,\qquad v_4=(128x-49)/81.
$$
Both residues are one and $u_4>3M$, so its next gap is two.
If the upper gap were also two, $(4v_4-1)/3>2M$ would start
the same impossible increase. Thus the upper takes four,
giving case B.

In A after four steps and B after five, the pair is $u,2u+3$
with $u=(256x-179)/81$ and $(1024x-797)/243$ respectively.
For $u\ge14M/5$ the upper gap can only be one or two by size.
The residues are opposite. If the upper takes two, its new site
is $b'=(8u+11)/3$. For a lower one the new lower site $a'$
satisfies $b'=4a'+5$, forcing $b'\equiv1\pmod3$.
For a lower three, $b'=a'+4$ forces $a'\equiv1\pmod3$.
The respective site $b'$ or $a'=(8u-1)/3$ exceeds
$(3X+1)/4$, precluding its required even gap.

So the upper takes one and the lower takes two, since four
would exceed $X$. The pair becomes $a',a'+2$ with
$a'=(4u-1)/3>37M/10$. The residues are two and one,
and size forces gaps one and two respectively. This restores
the pair $u',2u'+3$ with $u'=(8u-5)/9$. In A, $u'$ is at
least $(2048M-1837)/729>14M/5$. In B, $u>4M$ and even
$u''=(64u-85)/81>14M/5$. This proves all the displayed
strings, before checking that they occupy distinct locations.

## 3. Counting the marked sites

The $2J$ sites are distinct since the two ranges are disjoint
and $x\mapsto8x+1$ is injective. Dividing the upper sites by
eight puts all marked values in the interval from $M$ to
$25M/24$, since $x+1/8<X/9$. Their phases
$r(i)=\{\log_2(x_i/M)\}$ therefore lie between zero and
$a=\log_2(25/24)$.

If two marks were $j$ odd returns apart for $1\le j\le11$,
the lap equations along the intervening arc would give
$$
 \|j\log_2 3\|\le a+11/(3M\ln 2)<\log_2(256/243),
$$
where the norm is distance to the nearest integer. Indeed
$\ln(6144/6075)\ge69/6144>11/(3\cdot870)$.
For these eleven values of $j$, the powers of two bracketing
$3^j$ have lower exponents $1,3,4,6,7,9,11,12,14,15,17$,
respectively. Comparing both ratios to $256/243$ gives their
minimum at $j=5$, a contradiction. This works also across
the cut. Consequently $K\ge24J$ and the strings of at most
eleven gaps are disjoint. Counting each gap size proves the
bounds in (5) involving $r_e$.

Finally put $\omega_i=8-\sum_{h=0}^4\log_2(3+1/x_{i+h})$.
We have $a<\omega_i<1$ by $(25/24)(3+1/870)^5<256$
and $3^5>128$. The phase satisfies
$$
 r(i+5)=r(i)-\omega_i+\mathbf1_{\{r(i)<\omega_i\}}.
$$
Every mark contributes one. Summing over the entire lap cancels
the phase terms and gives $2J\le8K-5n$ since
$\sum_i\log_2(3+1/x_i)=n$. This does not require $5$ coprime
to $K$.

## 4. Wider spread

Assume $81X\le4096M$. Use the finite tables and assignment rules
of [[theory/g0_cycles/L14358_crossings_and_long_odd_gaps/_proof|L14358, proof Sections 2 to 5]].
Here is why they apply. Count triples $(z,y,h)$ with $z=2^h y+c$
at the two odd sites, $c$ a positive odd integer, $3c+1<2^h$.
Every selected downcrossing gives a distinct triple. Retain $h$
explicitly since the ratio need not determine it for small $y$.
Spread gives $3\le h\le5$.

At depth $j$ the two backward expressions have denominator $3^j$
and numerators linear in $y$. Both numerators vanish modulo $3^j$
since $y$ and both predecessor values have denominators prime to
three. Thus the determinant filter in Section 2 holds, and the size
filter only uses positivity and spread. The depth 44 bound follows.
The direct assignments in Section 3 use parity, residues modulo
32 and actual successors, all valid over odd denominators. For the
remaining two rows $(h,c)=(3,1),(5,1)$, the ternary unit test and
agreement of forward gap prefixes at a common arrival are unchanged.
At a fixed arrival and forward distance the site cannot play both
roles since $z>8M$ and $y<X/8<8M$. Its role and $h$ determine
the other site. Thus each recorded $(h,j)$ costs at most one
triple, giving at most eight assignments per long gap.

If $M>10^6$, then $2^e\le(3X+1)/M<256$. Section 4 uses oddness
for its binary test, units modulo three for its four additional
predecessors on each side, and the bound $1+1/(3M)$ on the
multiplicative correction. All hold here. Section 5 counts triples
with the arm specified, so its table gives the second bound in (6).
For positive integers a one-odd-site cycle has $(2^n-3)M=1$
and no crossing. Otherwise the descent check of Section 4 gives
$M>10^6$. This last step concerns integers only.

## 5. Many words with a common divisor

Write $\theta=\log_2 3$, irrational by unique factorization.
Take arbitrarily large reduced upper convergents $A/P$ with
$0<\delta=A-P\theta<1/P$. Indeed consecutive continued fraction
convergents bracket $\theta$ and their determinant has absolute
value one, giving the bound using the next, larger denominator.
Choose odd $t\sim\sqrt{P/\ln P}$, and set
$$
 \begin{aligned}
 u&=t+1,\quad g=4tu,\quad K=gP,\quad n=gA,\\
 L&=2^A,\quad R=3^P,\quad r=R/L<1 .
 \end{aligned}
$$
Then $n-K\theta=g\delta\to0$ from above, giving the asserted
floor for $K$.

In a block of $A$ steps place the $P$ ones at
$\lfloor iA/P\rfloor$ for $0\le i<P$. The gaps are one or two.
The unique index $j$ with $\{jA/P\}=1-1/P$ is interior for
large $P$ since the phases at zero and $P-1$ stay away from one.
The gaps entering and leaving $j$ are one and two, respectively,
by taking differences of the floors. In block $l$ leave this one
in place for $b_l=1$, delaying it by one step for $b_l=0$.
This only exchanges the two gaps.

On even block indices take $b_{2v}=\mathbf1_{\{t\mid v\}}$.
For $b_{2v+1}$ repeat a word of least period $2u$ made of $u$
pairs chosen from $01,10$. An odd period would make every adjacent
pair complementary, impossible with an odd period. A proper least
period dividing $2u$ and even would use at most $u/2$ pairs.
At least $2^u-u2^{u/2}$ choices remain. An odd shift preserving
the combined tape would equate subsequences of distinct least
periods $t,2u$. The least even period is
$2\operatorname{lcm}(t,2u)=g$. The least cyclic period $p$
of the shortcut word has integral weight $pP/A$ and hence
$A\mid p$. Reading the variable positions now gives $p=n$.
Distinct choices give distinct words. Dividing by at most $n$
rotations still gives $2^{\Omega((n/\ln n)^{1/4})}$ classes,
since $n$ has order $P^2/\ln P$ and $u$ has order
$\sqrt{P/\ln P}$.

The affine equation between successive block starts is
$Lz_{l+1}=Rz_l+N_l$. The integer $N_l$ is a constant plus a
fixed multiple of $b_l$. Split the tape into its even and odd
parts, zero on the other parity, of periods $2t$ and $4u$.
For any periodic forcing of period $s\mid g$, iteration through
$s$ blocks gives a periodic solution with denominator dividing
$L^s-R^s=F_s$. This solution is also the unique $g$-periodic
one since $r<1$. Adding the solutions, including the constant,
proves
$$
 d\mid B=\operatorname{lcm}(F_{2t},F_{4u}),\qquad
 B\mid F_g,\qquad C=F_g/B\mid N(w).
$$
This $C$ works for every choice and rotation. Since $L-R\ge1$,
$F_g\ge L^{g-1}$, while $\log_2 B\le A(2t+4u)=o(n)$.
Thus $\log_2 C=n-o(n)$.

## 6. Additive spread

Let $y_l$ be the odd site at the variable one in block $l$ and
$v_l=y_l/2^{b_l}$. The next variable one comes after $P$ odd
returns and $A+b_l-b_{l+1}$ steps. The first outgoing gap is
$1+b_l$. Every intermediate one occurs at a distance from this
start equal to a fixed integer plus $b_l$. Divide the composed
equation by $2^{A+b_l}$. Only the first additive term varies,
equal to $(r/3)2^{-b_l}$. Hence for a fixed $c$,
$$
             v_{l+1}=r v_l+c-(r/6)b_l.                 \tag{7}
$$
Iterating backwards in the periodic sequence expresses each
$v_l$ strictly between $(c-r/6)/(1-r)$ and $c/(1-r)$ since
both bits occur. Consequently a one makes the next value smaller,
a zero makes it larger. The minimum occurs at a zero and the
maximum at a one.

At any intermediate odd site $z$, let $f=\{iA/P\}$ be its base
phase, at most $1-2/P$. If it comes after $h$ odd returns
from $y_l$, the elapsed shortcut time is
$hA/P+1-1/P-f-(1-b_l)$. Thus
$$
 \begin{aligned}
 \log_2(z/v_l)&\ge f+1/P-\delta>0,\\
 \log_2(z/v_{l+1})&\le f+1/P+\delta<1 .
 \end{aligned}
$$
Indeed the forward arc adds positive log corrections and loses
$h\delta/P$ from the slope. On the remaining arc subtract
the elapsed time above from $A+b_l-b_{l+1}$ and run backwards,
subtracting the corrections and gaining $(P-h)\delta/P$.
It follows that $M=\min_l v_l$ and $X=2\max_l v_l$.

For equal-length intervals in the periodic tape, the lengths
on either parity differ by at most one. The even subsequences
therefore differ in their counts of ones by at most one since
they have one per period $t$. On the odd subsequences the count
differs from half the length by at most one, by removing partial
pairs at the ends. Thus the difference there is integral and at
most $2+1/2$ in absolute value, hence at most two. The full
counts differ by at most three. Expand (7) backwards at the two
extrema and sum by parts using this bound on all initial sums of
the differences. This gives
$$
 0<\max_l v_l-\min_l v_l
 \le (r/6)(1-r)\sum_{h\ge1}3r^{h-1}=r/2.
$$
In particular $0<X-2M\le r<1$. Finally,
$$
 g\delta=\sum_i\log_2(1+1/(3x_i))
          \ge K\log_2(1+1/(3X)).
$$
Since $\ln(1+z)\ge z/(1+z)$ for $z>0$, we obtain $X/K\to\infty$
and then $M/K\to\infty$ uniformly. Both peak inequalities in
(4) hold for large $P$, giving $s_d=g$ as claimed.
