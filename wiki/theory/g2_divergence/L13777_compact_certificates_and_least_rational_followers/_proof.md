---
name: theory/g2_divergence/L13777_compact_certificates_and_least_rational_followers/_proof
desc: |
  Proof of L13777. Window restriction gives the two Fourier estimates.
  A basis through the least compact entrance compares its gain with the
  least exterior height. Comparing shortest vectors on consecutive prefixes
  gives a rational path, and its small prime factors give a low-frequency
  test. These comparisons prove the two directions of the equivalence.
tags: []
sources: []
created: 2026-12-11T16:32:52Z
updated: 2026-12-11T16:32:52Z
---

# theory/g2_divergence/L13777_compact_certificates_and_least_rational_followers/_proof

[[theory/g2_divergence/L13777_compact_certificates_and_least_rational_followers/_index|..]]

***

This proves [[theory/g2_divergence/L13777_compact_certificates_and_least_rational_followers/_index|L13777]].
All lattices below are given by their congruences. Their two determinants,
$8^k$ at the entrance and $9^k$ at the end of a block, play different roles.

## 1. Restriction to a window

For a word $v$ of length $k$ put
$A(v)=\sum_{i<k}9^{k-1-i}8^i v_i$. Iterating the recurrence with multiplier
$q$ gives

$$
8^kY_k=9^kY_0-qA(v).
$$

The right side is divisible by $8^k$ exactly when $Y_0\equiv q a_v\bmod
8^k$, where $a_v$ is the representative of $9^{-k}A(v)$ in $[0,8^k)$.
This last congruence ensures integrality at *every* step. Indeed,
$A(uv)=9^{|v|}A(u)+8^{|u|}A(v)$, so reduction at a prefix $u$ gives
$8^{|u|}\mid 9^{|u|}Y_0-qA(u)$. In particular $a_v$ is the least
nonnegative integer follower.

Split a $2h$-digit window into two halves $v^-,v^+$. The integer center
satisfies

$$
8^h C\equiv-A(v^-)\pmod{9^h},\qquad
9^h C\equiv A(v^+)\pmod{8^h}.
$$

These congruences determine one class modulo $Q=72^h$. On the orbit of
$a_{v^-v^+}$ the center is nonnegative and at most
$\lambda^h a_{v^-v^+}<\lambda^h8^{2h}=Q$, since
$0\le S(M)\le\lambda M$ for $M\ge0$. Thus it is the representative $C$.
For $h=0$ this says $C=0$, $Q=1$. Every nonnegative integer follower of
the tape restricts to this class, whence

$$
C_j\le M_{h+j}\le M_0\lambda^{h+j}. \tag{1}
$$

There is no sign hypothesis on a homogeneous integral path in the congruences
themselves. Applying the two congruences to its numerators gives
$Y_{h+j}\equiv qC_j\bmod Q$. The order inequality in (1) uses
nonnegative integer states. For instance, $-64$ follows the window $00$
with center $-72$, whereas that window has $C=0$.

## 2. The two height tests

Write $e(x)=\exp(2\pi i x)$. For an integer $K\ge1$ use

$$
F_K(x)=\left|\frac1K\sum_{v=0}^{K-1}e(vx)\right|^2
      =\frac1K\sum_{|r|<K}(1-|r|/K)e(rx).
$$

The coefficients in the last average sum to one. If $|vx|\le1/(16n)$ for
$0\le v<K$, then $\Re e(vx)\ge1-1/(8n^2)$ by
$1-\cos u\le u^2/2$ and $\pi<4$. Thus $F_K(x)\ge1-1/(4n^2)$.
For $m=\lceil d/2\rceil$, the first $m+1$ of the $n=d+1$ sites have
proportion at least $1/2+1/(2n)$. If they satisfy this phase bound, the
mean of $F_K$ over all sites is at least $1/2+1/(4n)$, by nonnegativity
at the other sites. If the phases are $C_j/Q$ and $K-1\le R$, the same
mean is at most $1/2+(1+B)/(2K)$, by the displayed expansion. Frequency
zero and each of the $B$ exceptional frequencies have weight at most $1/K$.
Consequently $1+B\ge K/(2n)$.

Apply this with
$K=1+\lfloor 8^{2h}/(16nM_0\lambda^m)\rfloor$. Equation (1) controls
the first $m+1$ sites. Also $K-1\le R$ since $6h\le3d/20$,
$M_0\ge1$, and $\ell=\log_2\lambda>1/6$ by $9^6>2\cdot8^6$.
It follows that

$$
M_0(1+B)\ge\frac{8^{2h}}{32n^2\lambda^m}. \tag{2}
$$

The exponent on the right is $(3/20-\ell/2)d-O(\log d)$. The minimizer
in the definition of $\psi$ is $x_*=(3/50)/\ln(9/8)$ by differentiation.
It lies in $(1/2,1)$ since $3/50<\ln(9/8)<3/25$ (integrate $1/(1+x)$,
or use the first three terms of its logarithm series). Hence
$\psi>\ell/2$, and (2) gives the stated $3/20-\psi$ exponent. It is
positive already by evaluating the minimum at $x=1/2$ and using
$\ell<17/100$, which follows from $9^{100}<2^{17}8^{100}$.

For the single-frequency test put $m'=\lceil3n/4\rceil\le d$. If
$16nr M_0\lambda^{h+m'}\le Q$, the first $m'+1$ phases at $r$ have real
part at least $1-1/(8n^2)$. Giving the others real part $-1$ still leaves
a mean greater than $1/2$ because $m'+1\ge3n/4+1$. Thus $|U(r)|\le1/2$
implies

$$
M_0>\frac{8^{2h}}{16nr\lambda^{m'}}. \tag{3}
$$

Both proofs express a restriction on window followers. For example if
$B\le B_0$ with $B_0$ integral and $2n(1+B_0)\le R$, set
$K=1+2n(1+B_0)$. If every $j\le m$ had
$C_j\le Q/(32n^2(1+B_0))$, the kernel estimate would give
$1+B\ge K/(2n)>1+B_0$. Likewise a small coefficient at $r$ requires
some $j\le m'$ with $C_j>Q/(16nr)$. The height then follows by (1).

In (2) insert $B\le\lfloor2^{d/16}\rfloor$, and in (3) take $r=1$ or
$r=H$. Within each interval $40s\le d<40s+40$ the numerator $8^{2h}$ is
constant and the denominators are nondecreasing. For $d<40$ none of the
three bounds exceeds 8. Exact integer comparisons at $d=40s$ up to
$14{,}040$ give the first crossings $14{,}040$, $760$ and $7{,}880$,
respectively. The [evidence](evidence/_index.md) gives the comparisons.
The logarithmic losses leave the two height exponents in (a), both above
$1/400$ by $\ell<17/100$.

We will also need (2) for the height $s=\max(q,|Y_0|)$ of a rational path
on a binary tape. Iteration gives $|Y_i|\le(|Y_0|+q)\lambda^i\le
2s\lambda^i$, since $0\le A(v)\le9^{|v|}-8^{|v|}$. Apply $F_K$ to the
phases $q C_j/Q$, which agree modulo one with $Y_{h+j}/Q$, taking
$K=1+\lfloor8^{2h}/(32ns\lambda^m)\rfloor$. The frequency indexed by $v$
in this expansion is $vq$ in the original band. These frequencies are
distinct and $(K-1)q\le R$ since $q\le s$. The same proof yields

$$
s(1+B)\ge\frac{8^{2h}}{64 n^2\lambda^m}. \tag{4}
$$

## 3. The least compact entrance (Theorem R)

The entrance lattice $\Lambda=\{(q,Y):Y\equiv q a_w\bmod D\}$ has basis
$(1,a_w),(0,D)$. Thus the determinant of any two vectors is a multiple of
$D$. The minimum $\nu$ over exterior vectors with $q>0$ is at most $D$.
For $a_w\ge2$ use $(1,a_w)$, and for $a_w=0,1$ use $(1,a_w-D)$.
Allowing a vertical vector leaves the same minimum since its height is at
least $D$.

For $-2G\le P\le G$ and an exterior minimizer $(q,Y)$ the determinant is
nonzero, so

$$
D\le |GY-qP|\le 3G\nu. \tag{5}
$$

For the other direction choose $v=(G_*,P)$ of least positive compact
multiplier. It is primitive **in the lattice** since division by an integer
in that lattice would preserve its slope. In lattice basis coordinates its
two coefficients are therefore coprime. Bézout gives a vector $u$ completing
it to a lattice basis. If $G_*=1$ we already have $\nu\le D/G_*$. Otherwise
replace $u$ by $u+jv$ so that its first coordinate is in $[0,G_*)$. This
coordinate is positive because the first coordinates of a basis generate
$\mathbb Z$. The vectors $u$ and $v-u$ now have positive first coordinates
less than $G_*$. Both are outside the compact cone. Their sum lies inside,
so one slope is below $-2$ and one is above 1. Write them as $(g,-s)$ and
$(f,t)$ with $s>2g$, $t>f$. They form a basis too, and hence

$$
D=gt+fs\ge (g+f)\min(s,t)\ge G_*\nu .
$$

Together these estimates give $\nu\le D/G_*\le3\nu$, that is
$D/(3\nu)\le G_*\le D/\nu$, with no restriction on the size of $\nu$.

For an integer follower $M_0\ge2$, $GM_0-P$ is positive and divisible by
$D$. Thus it certifies $M_0\ge (D+P)/G$. To compare this actual bound with
$\nu$, its maximum is at least $\nu-2$ by the preceding paragraph and at
least 2 by taking $(G,P)=(D,D)$. In particular it is at least $\nu/3$.
For the upper bound use the sign of (5). When $Y>q$,
$(D+P)/G\le Y-(q-1)P/G\le |Y|+2(q-1)\le3\nu$.
When $Y<-2q$, it is at most $-Y+(q+1)P/G\le |Y|+q+1\le3\nu$.
The maximum exists since $G>D$ gives a value below 2.

## 4. Failure of bounded interval certificates gives a rational prefix

For (c) take a binary tape, and suppose every interval certificate has
gain below $T$. On a prefix of length $m$ set $A_m=A(w_{[0,m)})$,
$D_m=9^m$, and $r_m\equiv-8^{-m}A_m\bmod D_m$. The terminal lattice is

$$
\Lambda_m'=\{(g,N):N\equiv r_m g\bmod D_m\}.
$$

The corresponding entrance numerator is $P_m=(8^m N+A_m g)/D_m$.
It is integral, and the prefix identity in Section 1 gives each intermediate
numerator as an integer. If $0\le N\le g$, the backward step
$P_i=(8P_{i+1}+g e_i)/9$ preserves $[0,g]$. Thus an odd
$0<g\le K=8^m/T$ in this terminal cone gives a certificate of gain at
least $T$.

Let $v$ be a shortest nonzero Euclidean vector of $\Lambda_m'$.
Then $\|v\|^2\le2D_m$. Indeed, place $jr_m\bmod D_m$ for
$0\le j\le3^m$ in $3^m$ intervals of width $3^m$ and take a difference
in an occupied pair. The primitive vector $v$ extends to a basis $v,v'$.
Subtract a multiple of $v$ to leave the parallel component of $v'$ of
length at most $\|v\|/2$. Its perpendicular component has length
$D_m/\|v\|$. Rounding coordinates in the basis $2v,2v'$ shows that every
point of the plane is within $\|v\|+\|v'\|\le4D_m/\|v\|$ of
$(1,r_m)+2\Lambda_m'$. All points in this coset have odd first coordinate.
The ball of radius $K/8$ about $(K/2,K/4)$ lies in $0<g\le K$,
$0\le N\le g$. Since it contains no coset point, we obtain

$$
\|v\|\le32T\lambda^m. \tag{6}
$$

For $2t\le m\le L$ this is less than $D_m$. Orient $v=(g_m,N_m)$ with
$g_m>0$, which is possible since a vertical vector has length at least
$D_m$. The entrance vector $(g_m,P_m)$ satisfies
$|P_m|\le64T\lambda^m$ since $A_m/D_m\le1$. Entrance vectors for $m$
and $m+1$ both belong to the entrance lattice for $m$ digits. Their
determinant is divisible by $8^m$ and has magnitude at most
$4096\lambda T^2\lambda^{2m}<8^m$. The strict inequality follows from
$8/\lambda^2>4$, $m\ge2t$ and $T\le2^{t-7}$. Thus all these vectors have
the same entrance ratio, say $u/q$ in lowest terms, $q>0$.
At $m=2t$, (6) gives $\max(|u|,q)\le64T\lambda^{2t}\le2^{2t}$.

At $m=L$ the entrance vector is a positive integral multiple of $(q,u)$
with multiplier at most $32T\lambda^L$. Cancel its possible factors of 2
in the length-$L$ congruence. It follows that

$$
8^J\mid 9^Lu-qA_L,\qquad
J=L-\left\lceil\frac{\log_2(32T)+\ell L}{3}\right\rceil .
$$

For large $d$, $J>0$. The reduced denominator $q$ is odd, since otherwise
the congruence forces $u$ even. Reducing the deposit to each prefix shows
that $u/q$ has integral numerators over $q$ through time $J$. Write
$q=3^\eta q'$ and set $b=\lceil\eta/2\rceil\le t+1$. The factor
$3^\eta$ divides the numerator from time $b$ on, by the prefix formula
and coprimality with 8. Write the ensuing states as $z_i/q'$.
Now $\gcd(q',6)=1$ and $\gcd(z_i,q')=1$, by reducing the same formula
modulo $q'$. From $t\le d/10000$, $d\le L$, and $\ell<17/100$ we have

$$
J-(t+1)>47L/50+1
$$

for all sufficiently large $d$, uniformly in $t$ and $L$.

## 5. A surviving denominator produces a small coefficient

Suppose $q'>1$ and choose a prime $p\mid q'$. Every window starting at
$b\le j\le\lfloor43d/50\rfloor$ is contained in the recovered path through
$J$. These starts are consecutive and have proportion $\alpha\ge17/20$ of
all $n$ sites for large $d$. At $i=h+j$ the window congruences give
$q'C_j\equiv z_i\bmod Q$. In turns, the projected phase has the form

$$
x_j=\frac{q'}p\frac{C_j}{Q}
    =\frac{v_j}{p}+\frac{z_i}{pQ}\pmod 1,\qquad
v_j\equiv-z_i Q^{-1}\pmod p .
$$

The $v_j$ run in order around a nonzero orbit of multiplication by
$9/8\bmod p$, of order $s$. At any integer frequency $|k|\le pd$ we may
replace those $\alpha n$ points by their grid points $v_j/p$ with error
$o(1)$ in the mean, uniformly in $p$. Indeed
$|z_i|\le2^{2t+1}\lambda^{177d/200}$,
$Q>2^{154d/1000-7}$ (use $72^{25}>2^{154}$), and $d|z_i|/Q=o(1)$.
Every nonzero test frequency $k$ corresponds to an original frequency
$|k|q'/p\le d2^{2t}\le H$ eventually.

Here is a test that allows the remaining $1-\alpha$ of the points to lie
anywhere. Choose $l_1,l_2$ independently uniformly in $\{0,\ldots,d-1\}$
and $v$ uniformly in $\{1,\ldots,p-1\}$. The integer $k=p(l_1-l_2)+v$
is nonzero and $|k|<pd$. Its mean character at $x$ is

$$
K(x)=F_d(px)\frac1{p-1}\sum_{v=1}^{p-1}e(vx).
$$

For any point $y$ average $\Re K(y-v_j/p)$ over the good grid points.
At a grid point $y$ the second factor is 1 at a match and $-1/(p-1)$
elsewhere. The largest matching fraction is at most $1/s+1/(\alpha n)$
by consecutive cycling, so the average is at most
$A_s+O(1/n)$, where $A_s=(p/s-1)/(p-1)\ge0$.
Within $d^{-1/2}/p$ of the grid the second factor changes by at most
$2\pi/\sqrt d$. The first factor is common to all grid translates and
lies in $[0,1]$. Farther away, the geometric sum and
$|\sin\pi x|\ge2\|x\|$ give $F_d(py)\le1/(4d)$, with $\|x\|$ distance
to the nearest integer. Thus the average bound $A_s+o(1)$ is uniform
for every $y$.

Expand the mean over $k$ of the squared modulus of the empirical transform.
Every pair with a good coordinate contributes, after averaging that
coordinate, at most $A_s+o(1)$ to the real part. Bound the remaining pairs
by one. Restoring the original phases changes the result by $o(1)$, so
the full mean square is at most

$$
A_s+(1-A_s)(1-\alpha)^2+o(1). \tag{7}
$$

For $s\ge5$, $A_s\le1/5$. At $s\le4$ the possible primes come from
$9^s-8^s=1,17,7\cdot31,5\cdot17\cdot29$. For $p=5,7,29$ the orders
are respectively $4,3,4$ and $A_s\le9/40$. Since
$9/40+(1-9/40)(3/20)^2<1/4$, (7) supplies a coefficient of modulus
at most $1/2$ in all these cases.

For $p=17,31$ a single character suffices. Normalize the initial orbit
element to 1 by multiplying the frequency by its inverse modulo $p$ and
taking a nonzero residue. At $17$ the orbit is $\{1,-1\}$.
Frequency 4 puts the phases at $\pm4/17$, within $1/68$ turn of the
antipodal pair $\pm1/4$. At $31$ the orbit is $\{1,5,25\}$.
Frequency 2 gives $2/31,10/31,19/31$. Their total distance in turns
from $10/31-1/3,10/31,10/31+1/3$ is $11/93$. The comparison polygons
each have mean zero. Since $2\pi<8$, the uniform orbit means have
modulus at most $8/68$ and $88/279$, both below $1/3$. Incomplete cycles
cost $O(1/n)$ for these fixed orders. The full mean has modulus at most
$\alpha/3+1-\alpha+o(1)<1/2$. This finishes the low-frequency test.

Under the hypothesis of (c) there is no such frequency, so $q'=1$.
The state at $b$ is an integer. If it is 0 or 1 then its digits fix it
at that value through $J$. Backward iteration now puts the entire prefix
path in $[0,1]$. Its odd denominator $q\le2^{2t}$ gives gain
$8^J/q>T$, contrary to hypothesis. Otherwise the integer is at least 2
or its reflection in $1/2$ is at least 2. Reflection $x\mapsto1-x$
sends $e_i$ to $1-e_i$ in the recurrence. The positive entrance is at
most $1+(|u|+q)\lambda^b\le2^{3t+3}$, and $J-b>47L/50$ digits remain.
This proves (c).

## 6. Equivalence of the universal statements

Let $d$ now be maximal as in (d), so $L\le21d/20+2$.
If $B\le2^{d/16}$, (4) gives $\nu\ge2^{d/400}$ eventually. A full-tape
entrance gain of $2^{cL}$ gives $\nu\ge2^{cL}/3$ by Theorem R.
For an interval certificate $(a,k,G,P)$ and any exterior path $(q,Y)$,
the entrance $Y/q$ is either above 1 or below $-2$ and remains on the
same side at time $a$ under binary digits. Thus $GY_a-qP$ is nonzero
and divisible by $8^k$. For $s=\max(q,|Y|)$ we have
$|Y_a|\le2s\lambda^a$ and $0\le P\le G$. It follows that

$$
\frac{8^k}{G\lambda^a}
\le \frac{|Y_a|+q}{\lambda^a}\le3s.
$$

For an integer follower $M_0\ge2$ the states do not decrease, so
$M_a\ge2>P/G$. Then $GM_a-P$ is a positive multiple of $8^k$, and
$8^k/(G\lambda^a)\le M_a/\lambda^a\le M_0$. This is the lower bound
stated in (c).

Hence the dichotomy with either certificate gives the rational lower
bound with a positive exponent, reducing it to absorb constants.

Conversely assume $\nu(v)\ge2^{\gamma |v|}$ for all sufficiently long
binary tapes $v$. Theorem R immediately gives a full-tape entrance gain
at least $2^{\gamma L}$. For an interval certificate choose
$0<c<\min(10^{-5},\gamma/10)$, put $T=2^{cL}$ and suppose every interval
misses $T$. Then $t=\lceil\log_2(128T)\rceil\le d/10000$ eventually.
Section 4 already gives the path $u/q$ on $J$ digits with $q$ odd and
$\max(q,|u|)\le2^{2t}$. This conclusion uses no frequency hypothesis.
If the path stays in $[0,1]$ throughout, its gain is $8^J/q>T$.
Otherwise let $a$ be the first state outside $[0,1]$. If $a>0$, the
first $a-1$ steps stay in the interval and $a\le1+\log_8(qT)\le t+1$
(for $a=1$ the bound is immediate). At exit the state lies in
$[-1/8,9/8]$ when $a>0$. If negative, reflect it and the remaining digits.
This gives an entrance above 1 on a binary subword of length
$J-a>47L/50$. Its path height is at most $2^{2t+1}$, also when $a=0$.
This contradicts the assumed lower bound. The converse therefore holds for
interval certificates as well. It uses growth on *all* binary tapes,
including the complemented subword.

The exponential statement is unchanged if the rational starts tested
are required to be reduced with odd denominator. To see the direction
requiring proof, write an exterior lattice vector as $k(q,u)$ with
$\gcd(q,u)=1$, of original height $s$. Then $k\le s$ and
$8^L\mid k(9^Lu-qA_L)$. The reduced pair follows at least
$L-\lceil(\log_2 s)/3\rceil$ initial digits by the prefix formula.
If this length is positive, $q$ is odd. Thus a sequence of exterior
vectors of height $2^{o(L)}$ gives reduced odd starts of height $2^{o(L)}$
on prefixes of length $L-o(L)$. Such a sequence is exactly what failure
of a uniform positive exponent would supply. The reverse implication uses
each reduced path as a lattice vector.

The two certificate conventions need not have comparable gains on the
same full tape. On $0^{L-1}1$ a path bounded in $[0,G]$ throughout has
$8^{L-1}\mid P_0$ and $P_0>0$, hence $G\ge8^{L-1}$. Its full-length
gain is at most 8. Its zero prefix has gain $8^{L-1}$. At the entrance
alone $(8,0)$ is already a compact full-tape vector. This explains why the
interval in (c) and the uniform quantifier in (d) matter.

## 7. The octal control and the role of the alphabet

Every evaluation $Y_i$ is linear in $(q,Y_0)$ on the follower lattice.
The window congruences are its restrictions, an integral path is a vector
in it, and the determinant tests compare two directions. Omitting the
actual values of the digits from the size estimates costs only the digit
range. In Sections 4 and 5, for digits in $[0,b_0]$, $1\le b_0\le7$,
one has $A_m/D_m\le b_0$, a backward-invariant interval $[0,b_0]$,
and reflection $x\mapsto b_0-x$. In the interval comparison the upper
exterior boundary is then $b_0$, above which the orbit stays exterior.
An integer in $[0,b_0]$ that can
follow the digits is fixed, since its digit must equal that integer.
The box used for (6) is still available. The bounds for entrance
numerators acquire at most a fixed factor, and the orbit modulo a prime
of the surviving denominator still has ratio $9/8$. All four clauses use
linear data in this sense. The counting, taking absolute values, and
minimizing over lattice directions do not use a binary carry.

In particular let $O_a=S^a(8)$. A compact path on $k$ octal digits at
time $a$ has $0\le P\le7G<GO_a$ and
$8^k\mid GO_a-P$. Hence

$$
\frac{8^k+P}{G\lambda^a}\le\frac{O_a}{\lambda^a}\le8 .
$$

Even the explicit bounds in Section 2 force many large coefficients and
no small one through $H$ on this orbit for large $d$. A cone certificate
with *negative* entrance must retain its $P/G$ correction to be a
certified height. On the two digits $01$ of the orbit of 8 the cone
vector $(7,-8)$ has $64/7>8$ before correction and $(64-8)/7=8$ after it.
Thus a positive integer can itself account for all the linear data.
