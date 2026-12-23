---
name: theory/g2_divergence/L14337_sparse_arrivals_at_ternary_pairs/_proof
desc: |
  Encode the least site for an explicit cap. For the entropy
  bound weight all occurrences by reciprocal size, locate them
  using the two slopes and count forward words. An elementary
  descent within each valuation class proves the meeting test.
tags: []
sources: []
created: 2026-12-23T00:44:04Z
updated: 2026-12-23T00:46:00Z
---

# theory/g2_divergence/L14337_sparse_arrivals_at_ternary_pairs/_proof

***

For [[theory/g2_divergence/L14337_sparse_arrivals_at_ternary_pairs/_index|L14337]],
Sections 1 and 2 give the explicit bound. Sections 3 to 5 give
a separate count using parity words. Section 6 is elementary
and independent of both counts.

## 1. Segment corrections and slope separation

There is no allowed arrival at $K=0$. Take $K\ge1$. Write
$J_d(x)$ for the number of odd departures in $d$ steps from $x$.
On a segment from $x$ to $y=T^d x$ multiplication gives
$$
 y=x\,3^{J_d(x)}2^{-d}\exp(E),\qquad
 E=\sum_{\substack{0\le a<d\\T^a x\ {\rm odd}}}
      \ln\left(1+\frac1{3T^a x}\right)
 \le\frac13\sum_{0\le a<d}\frac1{T^a x}.                     \tag{3}
$$
This includes segments of length zero and counts occurrences
with multiplicity.

Put $\theta=\log_2 3$. For nonzero integers $r$ let
$\|r\theta\|$ denote distance to the nearest integer.
Multiplying the effective measure of
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
by $|r|$ gives
$$
 \|r\theta\|>\frac1{360|r|^{13.3}}.                            \tag{4}
$$
For (2) we use just $\|r\theta\|\gg |r|^{-s}$.
Alternatively take $s=7.616$ assuming
[[../library/rhin_1987_pade_effective_measures/proposition|the asymptotic display (8) on page 160]].
For $a$ nearest to $r\theta$, apply it to $r\ln 3-a\ln 2$
at height $\max(|r|,|a|)\asymp|r|$. Divide by $\ln 2$ and
absorb the finitely many exceptions into the implied constant
by irrationality. This gives no numerical cutoff.

## 2. Encoding one minimum for (1)

Fix one witness per target. Order its two starting sites $x,y$
by their landings $z,z+A$, respectively. Write $y-x=\sigma 3^n$
with $\sigma=\pm1$. Denote their durations by $i,j$ in this
order and the corresponding odd counts by $a,b$. A step changes
size by a factor in $[1/2,2]$. It changes the ternary band index
by at most one, so $|n-m|\le K$.

Pick one occurrence of the smallest site $v$ on either path
including both ends. Let $d,l$ be the remaining duration and odd count on
its path. Record $n-m$, the six integers $i,j,a,b,d,l$ from
$[0,K]$, the sign, the landing side of $v$, and whether $v>K$.
We show that with these data fixed the possible $v$ have
diameter at most $72KQ+2K$, where $Q=1440(2K+1)^{15}$.
This suffices since $T^d v$ and its side determine $z$.

For $v\le K$ the claim is immediate. Otherwise (3) on every
segment of the witness gives
$$
 0\le\exp(E)-1\le\frac{K}{3v-K}\le K/v,
$$
using $\exp(t)\le(1-t)^{-1}$ for $0\le t<1$. Set
$$
 R=2^d3^{-l},\quad C=RA,\quad Z=Rz,\quad
 U=2^i3^{m-n-a},\quad V=2^j3^{m-n-b}.
$$
The number $Z$ or $Z+C$ on the selected side differs from $v$
by at most $K$, so $C\le2v$. Applying (3) on each full path
shows that $UZ$ differs from $Cx/3^n$ by at most
$C(x/3^n)K/v\le6K$, and $V(Z+C)$ differs from $Cy/3^n$
by at most $6K$. Thus
$$
 C\le Z\le 2C,\qquad |f(Z)|\le12K,\qquad
 f(Z)=UZ-V(Z+C)+\sigma C.                                    \tag{5}
$$

At least one duration is positive. For its slope
$X=2^t3^{-r}$ with $t>0$, $r\le2K$, we have
$|X-\sigma|\ge |X-1|\ge1/Q$. This is immediate if
$r\le0$ or $X<1/2$. Otherwise
$$
 2|X-1|\ge|\ln X|
   =|t-r\theta|\ln2>\frac1{720r^{13.3}}
$$
by (4) and $\ln 2>1/2$.

For another possible value $W$ of $Z$, use
$$
 \begin{aligned}
 f(Z)(W+C)-f(W)(Z+C)&=(U-\sigma)C(Z-W),\\
 f(Z)W-f(W)Z&=(V-\sigma)C(Z-W).
 \end{aligned}
$$
Both left sides have magnitude at most $72KC$ by (5).
The separated slope therefore gives $|Z-W|\le72KQ$, even
when $U=V$. The selected side is fixed, so the asserted
diameter follows. There are at most $72KQ+2K+1$ possible
integer minima per record, and at most $8(2K+1)(K+1)^6$
records. This proves (1).

## 3. Counting weighted occurrences

For (2) assume $K\le A$ since otherwise $N(A,K)\le A$ suffices.
Again select a single witness for each target. For this witness
sum $S=\sum_v 1/v$ over all site occurrences on both paths,
endpoints included. Give an occurrence at $v$ weight $1/(vS)$.
The total weight of the witness is one.

First discard occurrences with $vS>8K$. There are at most
$2K+2\le4K$ occurrences per witness, so at least half its
weight remains. Across all witnesses a site $v$, remaining
duration $d$ and landing side identify at most one occurrence.
Indeed $T^d v$ and the side fix the target, hence its selected
witness. The side then fixes the path and $d$ the position.
This works even on a path with repetitions. Thus witnesses
with $S>1$ cost $O(K^2)$ targets by counting $v\le8K$,
$0\le d\le K$ and the two sides.

For the rest, $S\le1$ and all corrections in (3) satisfy
$0\le E\le S/3$. Group the retained occurrences by powers of
two $t$ with $t\le vS<2t$. Here $1\le t\le8K$. An occurrence
costs at most $1/t$ in weight. We locate possible $v$ at fixed
$t$, landing side, remaining duration $d$ and remaining odd
count $j$.

## 4. Intervals from the two slopes

Choose a small fixed $c>0$ below. For $S\ge cK^{-s}$ take a
single class with $D=K^{-s}$. Then $v\le2t/(cD)$, so one
interval of length $O(t/D)$ suffices.

For $S<cK^{-s}$ put the paths in **source** order, starting
at $3^n w,3^n(w+1)$ with $1\le w<2$. Their endpoints divided
by $A$ are
$$
 Pw\exp(E_1),\qquad Q'(w+1)\exp(E_2)
$$
for slopes $P,Q'$ each of the form $3^r2^{-i}$, with
$i$ the duration of that path and $r=n-m$ plus its odd
count. Both slopes lie in $[1/6,3]$ by (3) and the endpoint
band. In particular $|r|\ll K$. Define
$$
 D=\max(|P-1|,|Q'-1|).
$$
A unit slope forces its duration to vanish. Both cannot be
one, so $D\gg K^{-s}$ by Section 1 applied to the logarithm
of a nonunit slope. When $r=0$ a nonunit slope is at most
$1/2$.

Let $\epsilon=\pm1$ be the difference of the second normalized
endpoint and the first. Then
$$
 (Q'-P)w+Q'=\epsilon+O(S).
$$
For $\epsilon=1$ this gives $D\le3|Q'-P|+O(S)$, and for
$\epsilon=-1$ it gives $2|Q'-P|\ge1+Q'-O(S)$. Taking $c$
small enough gives $|Q'-P|\gg D$ in both cases. Replacing
$w$ by $(\epsilon-Q')/(Q'-P)$ and dropping both corrections
predicts each normalized endpoint to within $O(S/D)$.
Write $b$ for the prediction on the specified side. Since
$A2^d3^{-j}\asymp v$ by (3), inverting the remaining segment
gives
$$
 |v-Ab2^d3^{-j}|\ll vS/D\ll t/D.                             \tag{6}
$$
One interval thus suffices for each ordered slope pair and
orientation. There is no additional choice of source level in
this count.

For each dyadic range $u\le D<2u$ there are $O(K^2u^{2/s})$
classes. For small $u$, each exponent satisfies $\|r\theta\|\ll u$
and two distinct exponents differ by $\gg u^{-1/s}$ by
Section 1. As $|r|\ll K$ and $Ku^{1/s}\gg1$ in an occupied
range, there are $O(Ku^{1/s})$ choices of $r$. Each gives
boundedly many dates by the slope bounds. For $u$ bounded
away from zero count $O(K)$ slopes directly. This proves
the class count, including the single class for larger $S$.
Consequently, summing over dyadic ranges from $D\gg K^{-s}$
to $D\le2$ gives
$$
 \sum_{\rm classes}D^{-a}\ll K^{sa}\qquad (sa>2).              \tag{7}
$$

## 5. Parity words forward from each occurrence

Let $L$ be a sufficiently large constant times
$\lceil\log_2(2K)\rceil$, rounded up. Discard an occurrence
at $v$ with $d$ steps remaining if
$$
 T^a v<v/(8L)\quad\text{for some }1\le a\le\min(L,d).
$$
Charge its weight to one such later occurrence on the same
path. Each recipient receives at most $L$ charges, each less
than $1/(8L)$ times its own original weight. Even counting
discarded recipients this costs at most $1/8$ per witness.
At least $3/8$ of the original weight survives.

Cover the positive integers of each interval from Section 4
by $2^\ell$ consecutive inputs with $2^\ell\asymp t/D$. Take
$\ell\le L$ since $t/D\ll K^{1+s}$ and $t/D\ge1/2$. For
$d\ge L$ any surviving site satisfies $T^\ell v\ge v/(8L)$.
By (3) its next $\ell$ departures have at least
$$
 \beta\ell-\log_3(8L\exp(1))
$$
odd steps. The empty word also satisfies this. Each word
of length $\ell$ occurs once in a block of $2^\ell$
consecutive inputs. Indeed adding $2^i$ preserves the first
$i$ bits and changes the site at $i$ by the odd integer
$3^{J_i}$, which proves the bijection by successive lifts.

Set $B=\beta/(1-\beta)$. Since $3^{12}>2^{19}$ and $3<4$,
$$
 1/2<\beta<12/19,\qquad 1<B<12/7<\sqrt3.
$$
The binomial probabilities $\binom{\ell}{a}B^a/(1+B)^\ell$
are $O((1+\ell)^{-1/2})$ by Stirling's bounds at the mode
$\lfloor(\ell+1)\beta\rfloor$. Summing $B^{-a}$ geometrically
over the admissible counts bounds the number of sites by
$$
 O\left(\frac{(1+B)^\ell B^{-\beta\ell+\log_3(8L\exp(1))}}
                 {\sqrt{1+\ell}}\right)
 \ll (t/D)^h\sqrt{\frac{L}{1+\ell}}.                           \tag{8}
$$
Here $(1+B)B^{-\beta}=2^h$ and $\log_3 B<1/2$.

Both exponents $s$ satisfy $sh>2$ and
$s(1-h)<1$. Taylor's theorem for binary entropy at $1/2$
gives
$$
 0<1-h\le
 \frac{(\beta-1/2)^2}{2\ln(2)\,\beta(1-\beta)}
 <\frac{25}{448}
$$
using $\beta<12/19$ and $\ln2>2/3$ by strict convexity of
$1/x$ on $[1,2]$.

Multiply (8) by $1/t$ and sum over dyadic $t$. The sum of
$t^{h-1}$ is bounded since $h<1$. For $D\le K^{-s/2}$ we
have $1+\ell\gg L$, so (7) at $a=h$ bounds this part by
$O(K^{sh})$ for fixed $d,j$ and side. For larger $D$ the
cost is at most
$$
 O\left(\sqrt L\,K^2
   \sum_{\substack{u\ {\rm dyadic}\\u\ge K^{-s/2}/2}}u^{2/s-h}\right)
 \ll \sqrt L\,K^{1+sh/2}\ll K^{sh}.
$$
There are $O(K)$ durations. For each, $j$ takes at most
$O(\min(K,1+\log_2 A))$ values. Indeed the two endpoints
give $S\ge2/(3A)$, so $1\le v\le12KA\le12A^2$ and
$3^j2^{-d}v\asymp A$.

For $d<L$ use all $O(t/D)$ possible integers instead of (8).
Weighting by $1/t$ and summing over $t$ gives $O(L/D)$ per
class and $d,j$. There are $O(L^2)$ such duration and count
pairs. By (7) at $a=1$ the total is $O(L^3K^s)$, absorbed
by $O(K^{1+sh})$ since $s(1-h)<1$. This also absorbs the
$O(K^2)$ targets from Section 3. The surviving weight per
remaining target is at least $3/8$, proving (2).

## 6. The meeting test with no incoming pair

Fix $e\ge1$. For $m>e$ and $v_3(z)=e$, both sites of the
pair are multiples of three. The only immediate predecessor
of such a site is its double, because the odd rule lands at
two modulo three. Thus every positive-date ancestor is even
and strictly larger. Two positive dates would give an even
source gap. With a zero date the unchanged site fixes its
partner uniquely. Indeed the bands $[3^n,3^{n+1})$ partition
the positive integers, and the partner is obtained by adding
or subtracting $3^n$ according to the half containing the site.
The other site would then have to return to itself at a positive
date, which is impossible.

Meeting at possibly different times defines an equivalence
relation since paths share their tails after meeting. Every
component contains an odd $u$ by halving. On odd integers
$F(u)=4u+1$ preserves the component since $T(F(u))=4T(u)$.
For $0\le i<j$,
$$
 F^j(u)-F^i(u)=4^i(3u+1)\frac{4^{j-i}-1}{3},\qquad
 v_3(F^j(u)-F^i(u))=v_3(j-i).
$$
Indeed for $a\equiv1\bmod3$ the factor $a^2+a+1$ is three
modulo nine. Cubing therefore increases $v_3(a-1)$ by one,
while raising to a positive exponent prime to three leaves
it unchanged by the geometric sum. Thus the first $3^{e+1}$
iterates starting at index zero give every residue modulo
$3^{e+1}$ once. In particular each component has an odd
representative of valuation $e$.

Assume all pairs in the test meet. For an odd representative
$w\ne3^e$ the quotient $w/3^e$ is odd, prime to three and at
least five. Thus $w$ belongs to a band of level $m>e$ and
$w>3^m$. Its partner is even, has the same valuation, and
is strictly less than $2w$ in either half of the band.
The pair satisfies the test. Hence the odd part of the partner
is a smaller odd representative in the same component with
valuation $e$. Descent ends at $3^e$. Every component therefore
contains $3^e$, including the component of one. Meeting the
path from one implies reaching one since that path alternates
between one and two. The converse follows by meeting at one.
