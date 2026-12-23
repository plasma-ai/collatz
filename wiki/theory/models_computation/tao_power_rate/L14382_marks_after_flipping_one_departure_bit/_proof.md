---
name: theory/models_computation/tao_power_rate/L14382_marks_after_flipping_one_departure_bit/_proof
desc: |
  Count coincidences at a fixed prefix. For a growing prefix,
  replace the high ternary digits of its offset. An early flip
  leaves two linked residue classes. A late flip gives two affine
  arguments on each of two intervals.
tags: []
sources: []
created: 2026-12-23T00:36:57Z
updated: 2026-12-23T00:36:57Z
---

# theory/models_computation/tao_power_rate/L14382_marks_after_flipping_one_departure_bit/_proof

***

We prove the [uniform law and the selection example](_index.md).
Use the finite-place rational Subspace Theorem through the
progression, translate and residue estimates on the card.
Write $J_j(x)$ for the number of odd departures before date $j$.
Intervals used for sampling contain integers only.

## 1. Comparisons for marks

Let $E$ be the finite set where $F(Tx)\ne F(x)$. L14137 gives
the limiting law $\mu$ in total variation. It assigns mass one
to the countable range of $F$. We use four consequences of the
stated inputs.

**Removing a progression.** On an interval of $L$ consecutive
integers consider a fixed number of positive integer affine
arguments with fixed positive integer slopes and arbitrary
integer intercepts. Each argument must be positive throughout.
For a power $q$ of three with $q\le L^{49/50}$, restricting
the variable to any one class modulo $q$ changes the joint law
of the marks by $o(1)$ in total variation, uniformly as
$L\to\infty$. Apply L14125 with $\beta=49/50$, $\xi=1/100$
and date
$$
 p=\left\lceil\frac{\log_2 q}{1-(\log_2 3)/2}+\log_2 L\right\rceil .
$$
Its first entry into $[1,L^\xi]$ for each argument gives the
mark there, since this interval eventually contains $E$.
If there is no entry, use the mark at date $p$. This comparison
keeps both arguments functions of the same variable.

**Large shifts.** Let $D\to\infty$ and fix $0<c<C$. For $x$
uniform on any interval of length at least $cD$ in $[1,CD]$,
with $cD\le |h|\le CD$ and $x+h>0$ throughout, the law of
$(F(x),F(x+h))$ tends uniformly to $\mu\otimes\mu$. Interchange
the arguments if necessary. An interval sum is the difference
of two sums over $[1,U)$ with $U=O_C(D)$. Split each into
$[U/2,U),[U/4,U/2),\ldots$, stopping when the remaining
length is at most $\epsilon D$. On the retained pieces the
positive shift divided by the left endpoint stays between
positive constants depending only on $c,C,\epsilon$. L14137
bounds the error on each by $o(D)$ in unnormalized mass,
uniformly over events. The remaining error is $O(\epsilon D+1)$.
Divide by the interval length and send $\epsilon$ to zero.
One mark alone has its natural limit on the same intervals
by subtraction of initial sums.

**Means in residue classes.** For a
fixed mark $f$ with natural mean $\bar f$, $x$ uniform on
$[1,L]$ and any positive modulus $q=o(L)$,
$$
 \mathbb E\left|\mathbb E[f(x)\mid x\bmod q]-\bar f\right|^2=o(1).
 \tag{3}
$$
Here the class is weighted by its size. Conditioning further
on a dyadic piece in the preceding decomposition with $U=L+1$
can only increase this expectation by Jensen's inequality.
Apply L14139 on each retained piece, where the ratio of modulus
to length still tends to zero. Bound the remainder by
$O_f(\epsilon)$ and send $\epsilon$ to zero.

**Bounded shifts.** For any fixed integer $h$ the number of
$x\in[1,CD]$ with $x+h>0$ and $F(x)\ne F(x+h)$ is $o(D)$.
For $h>0$ discard $x\le\sqrt D$ and tile by intervals of
$2^k$ integers with $k=\lfloor(\log_2 D)/4\rfloor$.
The incomplete interval costs $o(D)$. Both paths stay above
$\sqrt D/2^k$ through $k$ steps, so they avoid $E$ there for
large $D$. By L13744 (b1) all but an $O_h(1/\sqrt k)$ fraction
of each full interval agree at date $k$. Negative shifts follow
by interchanging the inputs. The same $o(D)$ count bounds
exceptions on any subset, in particular a fixed progression.
For $a=0,1,2$ this gives
$$
 \#\{1\le w\le CD:F(3w+a)\ne F(w)\}=o(D).
 \tag{4}
$$
Indeed change $3w+a$ to $3w+2$, use $T(2w+1)=3w+2$, change
$2w+1$ to $2w$, and use $T(2w)=w$. The two uses of invariance
cost only finitely many exceptions.

## 2. Exact cuts and fixed positions

Each word of length $j$ specifies one class modulo $2^j$.
Inductively the two lifts of that class to the next modulus
differ by $2^j$ at input and by $3^{J_j}$ after $j$ steps,
so they give opposite next parities. This also proves the
affine formula on each word, with $C(\varnothing)=0$ and
$$
              C(u0)=C(u)/2,\qquad C(u1)=(3C(u)+1)/2 .
$$
Use $[a]_q$ for the least nonnegative residue of a dyadic
rational modulo odd $q$, or of any fraction whose denominator
is a unit modulo $q$.

Split a length-$n$ word into a prefix $P$ of length $j$ and
a suffix $v$ of length $m=n-j$. Put $q=3^{r(P)}$, $N=2^m$
and $y=X(v)$, with $X(\varnothing)=1$. The site at the cut is
$$
 z=T^j X(Pv)=y+Nd,\qquad
 0\le d<q,\qquad d=[(C(P)-y)/N]_q .
 \tag{5}
$$
Indeed the suffix determines the class modulo $N$, and the
affine formula gives $z\equiv C(P)\pmod q$. To bound $z$,
subtract $2^n$ from the input. This preserves the word and
lowers the cut site by $Nq$. The same shortcut formula maps
nonpositive integers to nonpositive integers, giving
$1\le z\le Nq$. For a fair suffix, $y$ is uniform on $[1,N]$.

A fair word gives a uniform input $x$ on $[1,2^n]$. Except
on exponentially small mass, $x>2^{9n/10}$ and $J_n(x)>n/3$
by the binomial tail bound. For every $j\le n$ there,
$$
 T^j x\ge 3^{J_j(x)}2^{-j}x
   >2^{J_j(x)+n-j-n/10}\ge 2^{J_n(x)-n/10}.
$$
Thus moving the marks to any date through $n$ costs $o(1)$
in total variation. Fixing one letter costs at most a factor
two in this error bound, and fixing any constant number costs
a bounded factor. We use this transfer before replacing any
digits of the offset.

For two fixed prefixes $P,P'$ of equal length followed by
the same fair suffix, order $q=3^{r(P)}\le q'=3^{r(P')}$.
Condition on $y\bmod q'$. Both indices $d,d'$ in (5) are
fixed in each class. Across classes the second is asymptotically
uniform modulo $q'$ as $N\to\infty$, since (5) permutes those
classes. The indices agree exactly when
$C(P)\equiv C(P')\pmod q$ and $d'<q$. Remove the class by
Section 1 on $[1,N]$, with arguments $y+Nd,y+Nd'$. For equal
indices we get a common draw in the limit. Otherwise the shift
is at least $N$ in absolute value, so the large shift comparison
gives independent draws. The common draw weight is therefore
$$
         \frac{q}{q'}\,1_{\{C(P)\equiv C(P')\bmod q\}} .
$$
Taking $P=u0,P'=u1$ and averaging over the fair length-$i$
prefix $u$ proves (1) for fixed $i$.

The all-zero prefix contributes at every $i$, and the empty
prefix gives $\eta_0=1/3$. To count compatible prefixes read
backwards from $z=-1/2$. At each step one may use $2z$ for
a zero, or $(2z-1)/3$ for a one only if $z\equiv2\pmod3$.
Indeed a zero preserves the required precision, whereas a one
uses up one factor of three in the offset congruence. When
both children are available, the even child $2z$ is $1\bmod3$
and has no odd child. Thus each two positions allow at most
three choices, and a leftover position allows at most two.
Dividing the count by $3\cdot2^i$ gives the bound on $\eta_i$.

## 3. Replacing the high ternary digits

Now take $i\to\infty$. Write $r=r(u)$, $Q=3^r$, $C=C(u)$,
$s=\lfloor i^{1/4}\rfloor$ and $B=3^s$. Discard the event
$r\notin[i/3,2i/3]$ of probability $o(1)$. We may retain
$r,C_0=[C]_B$ and replace $[C]_Q$ by a uniform lift of
$C_0$ modulo $Q$, with error $o(1)$ in the joint law.

To see this, take $r$ independent gaps with probabilities
$\Pr(g=e)=2^{-e}$ for $e\ge1$, and put $h_j=g_1+\cdots+g_j$.
Read the ones of $u$ from the right, at distances $h_j$
counting the last position as one. Then
$$
 C=\sum_{j=1}^r 3^{j-1}2^{-h_j}.
$$
Weight the gap law by $1_{\{h_r\le i\}}2^{h_r-i}$. This gives
mass $2^{-i}$ to each word of count $r$, including its initial
zeros. Use L13756 (a1), (E2), with $j=H=r$, low precision $s$
and exponent $11$. It replaces the digits above $s$ through
$r$ at $\ell^1$ cost $O(s^{-11})$ jointly with $h_r$.
The weight is at most one and depends only on this retained
coordinate. Summing the errors of the weighted measures over
$r$ costs $O(i s^{-11})=o(1)$. This argument never divides
the error by the mass of an individual count.

For the cut just after the flip take $m=n-i-1$, $N=2^m$ and
$y=X(v)$ in (5). The two sites are
$$
 z=y+Nd,\quad z'=y+Nd',\qquad 0\le d<Q,\quad 0\le d'<3Q .
$$
Since $z\equiv C/2\pmod Q$ and $z'\equiv3z+1/2\pmod{3Q}$,
$$
 H=\left[\frac{4y+1}{2N}\right]_{3Q},\qquad
 d'=[3d+H]_{3Q}.
 \tag{6}
$$
In the replacement law, given $r,C_0,y$, the index $d$ is
uniform over its $Q/B$ possible values with
$y+Nd\equiv C_0/2\pmod B$. The second index is then determined
by (6). The suffix remains uniform and independent of the
prefix data.

## 4. Early positions

Suppose $i<n/4$. Then $3Q\le N^{9/10}$ eventually by
$r\le2i/3$. Fix $r,C_0$. For each pair $d,d'$ in range, (6)
fixes one class of $y\bmod3Q$ since
$$
              N(d'-3d)\equiv 2y+1/2\pmod{3Q}.
$$
The condition on $d$ modulo $B$ is then equivalent to
$$
              N(d'-d)\equiv C_0+1/2\pmod B .
 \tag{7}
$$
Each compatible pair has probability
$(B/Q)(1/(3Q)+O(1/N))$, by counting $y$ in that class.
There are $3Q^2/B$ such pairs, so taking them uniformly
costs $O(3Q/N)=o(1)$ in total variation.

For each pair remove the restriction on $y$ by Section 1
with slope one on both arguments and length $N$. The error
is uniform in the two translates. We may now take $y$
uniform independently of the pair. To sample the pair,
choose $d\bmod B$ uniformly, determine $d'\bmod B$ by (7)
and draw the remaining parts independently in their ranges.
Both low classes are marginally uniform.

Given $y$ and the two low classes, $z,z'$ are independent
uniform draws in individual classes modulo $NB$ in $[1,NQ]$
and $[1,3NQ]$. Each site class is marginally uniform since
$1\le y\le N$ and the low class of its index is uniform.
For any fixed vector value $a$ apply (3) to the mark
$1_{\{F=a\}}$ on each interval. The ratio of modulus to
length is at most $B/Q\to0$. Thus each conditional probability
tends in mean square to $\mu(\{a\})$. By conditional independence
and Cauchy-Schwarz the joint point masses tend to the products.
The marginal limits put arbitrarily high mass on finite sets,
so the joint convergence is in total variation. All arguments
hold along every sequence of the retained $r,C_0$ in range.

## 5. Late positions

Suppose $i\ge n/4$. The two indices in (6) are correlated even
after fixing the suffix. First fix only $r,C_0$. Modulo one,
$$
 \frac{H}{3Q}\equiv
 \frac{4y+1}{6NQ}+\frac{[-(4y+1)(3Q)^{-1}]_{2N}}{2N}.
 \tag{8}
$$
Indeed $2NH=4y+1+3Qj$ for an integer $j$ determined modulo
$2N$. The first term is $O(1/Q)$. For $N\ge2$ the numerator
of the second runs uniformly through one odd class modulo four
in $[0,2N)$. The grid has spacing $2/N$ and minimum distance
at least $1/(2N)$ from zero modulo one. If it meets an arc of
radius $\rho$ about zero, $1/N\le2\rho$, so the fraction there
is $O(\rho)$. For $N=1$ the grid point is $1/2$. Hence for
fixed $0<\delta<1/4$,
$$
         \Pr\{H/(3Q)\notin[\delta,1-\delta]\}
                           =O(\delta)+o(1)
$$
uniformly even for a bounded suffix.

Outside this exception fix $y$. Put $P=3^{J_m(y)}$,
$v_*=T^m y$ and $D=PQ$. By (5), $1\le v_*\le P$. After the
common suffix, the sites at date $n$ are
$$
 \begin{aligned}
 t&=v_*+Pd,\\
 t'&=v_*+Pd'=3t+I_b,\\
 I_b&=P(H-3Qb)-2v_*,\qquad
 b=\left\lfloor(3d+H)/(3Q)\right\rfloor\in\{0,1\}.
 \end{aligned}
 \tag{9}
$$
The two ranges for $d$ split $[0,Q)$ at $Q-H/3$, so both
have length at least $\delta Q$. In each take the integer
interval from the smallest to the largest eligible $t$.
Both forms in (9) are positive throughout by monotonicity.
Its length is at least $\delta D-O(PB)$, and
$3\delta D-2P\le |I_b|\le3D+2P$.

On each such interval $t$ is uniform in one class modulo
$PB$. Since $\log_3 P\le m\le3i$ and $r\ge i/3$,
$$
 \frac{\log_3(PB)}{\log_3 D}
 \le\frac{3i+s}{3i+i/3}\le\frac{19}{20}
$$
eventually. Hence $PB$ is at most the interval length to
the power $49/50$ for large $i$ at fixed $\delta$. Remove
the class by Section 1 with slopes one and three.

For unrestricted $t$ set $h=\lfloor I_b/3\rfloor$ and
$w=t+h$, so $t'=3w+a$ for some $a\in\{0,1,2\}$.
Positivity gives $w\ge0$. Discard at most one value with
$w=0$. By (4) we can use $F(w)$ in place of $F(t')$ with
probability of error $o(1)$, since $w=O(D)$ and the interval
has length comparable to $D$. Now $|h|$ is comparable to $D$
with constants depending on $\delta$. The large shift estimate
gives the product law on both intervals. Average and then send
$\delta$ to zero.

Sections 4 and 5 prove the product limit for every $i\to\infty$.
Here $\eta_i\to0$. If (1) failed we could keep the error
bounded away from zero along a sequence of lengths. A further
subsequence would have constant indices or indices tending to
infinity, contradicting Section 2 or the product limit.
Testing disagreement gives (2). Both the basin of one and its
complement are invariant, so L14133 gives $0<p<1$ for this mark
if the complement is nonempty. Use $1-\eta_i\ge2/3$.

## 6. Choosing the position from the word

Fix $k\ge1$ and two distinct terminal words of length $k$.
With a common fair prefix of length $i=n-k$, the two marks
have limiting law $\mu\otimes\mu$. To prove this, move the
marks to date $i$ and use Section 3 on the prefix alone.
Put $K=2^k$ and write $c$ for the representative of the prefix
offset modulo $Q$ in $[1,Q]$. Given $r,C_0$ in the replacement
law, $c$ is uniform in its class modulo $B$ there.

Each cut site is $c+Qj$ for $0\le j<K$ by (5).
Its terminal word determines it modulo $K$, so after fixing
$c\bmod K$ the indices $j,j'$ are fixed and distinct. Writing
$c=K\ell+a$ for the fixed residue $a$, the remaining condition
on $\ell$ is a single class modulo $B$ on an interval of length
$Q/K+O(1)$. Remove it by Section 1 with both slopes $K$,
fixed, since $B=Q^{o(1)}$. To remove the fixed residue modulo
$K$, add a common uniform shift in $\{0,\ldots,K-1\}$ to $c$.
This changes the pair of marks with probability $o(1)$ by the
bounded shift estimate on each interval of size $O_k(Q)$.
Indeed the original sample has order $Q/K$ points. The shifted
$c$ is within $O(K/Q)$ in total variation of uniform on $[1,Q]$
by counting the two end pieces. Now apply the large shift
estimate at separation $Q|j-j'|$. This proves the pair limit.

Let $f$ indicate ever visiting five. Both five and 85 are odd
and prime to three, so L13782 with ternary precision zero
gives positive lower density for visits to each. Odd return
visits are shortcut visits. The two sets are disjoint since
five goes to eight and 85 goes to 128, both then halving to
one. Thus the mean $p$ of $f$ satisfies $0<p<1$.

Condition a fair word on its last $k$ letters. Flipping one
of those letters gives $k$ distinct terminal words sharing
the same fair prefix. Each has limiting mark mean $p$ and
each distinct pair has limiting product law, by the preceding
argument. The fraction of the $k$ neighbors visiting five
therefore has limiting mean $p$ and variance $p(1-p)/k$,
also after averaging over the finitely many terminal words.
By Chebyshev's inequality the upper limit of the probability
that only one mark value appears is at most
$p(1-p)/(k\min(p,1-p)^2)$. For every fixed $k$ these neighbors
are eventually among the last $\lfloor\sqrt n\rfloor$ flips.
Send $k$ to infinity. Both choices are then available with
probability tending to one.
