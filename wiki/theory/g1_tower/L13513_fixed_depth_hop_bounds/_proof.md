---
name: theory/g1_tower/L13513_fixed_depth_hop_bounds/_proof
desc: |
  Proofs of five lower bounds for a positive integer that follows k
  near-critical blocks of one depth d: for every word through about
  a^2/8 blocks, for words made of the pairs 01 and 10 through 2^(5d/3)
  blocks, for words of locally bounded spread and for words of width
  below one on a whole plateau, with the consequences for the
  logarithmic-depth family. The setting, the five proofs, where the
  hypotheses are needed, and what the proofs do not give.
tags: []
sources: []
created: 2026-11-30T21:45:00Z
updated: 2026-12-09T06:58:27Z
---

# theory/g1_tower/L13513_fixed_depth_hop_bounds/_proof

[[theory/g1_tower/L13513_fixed_depth_hop_bounds/_index|..]]

This page holds the arguments for
[[theory/g1_tower/L13513_fixed_depth_hop_bounds/_index|L13513]]. It is
author-recorded and uses no claim of the corpus. Section 1 fixes the
setting. Sections 2 and 3 prove clause (a), sections 4 and 5 clause (b),
section 6 clause (c) and section 7 clause (d); the consequences for the
logarithmic-depth family, clause (e), are Corollaries 4.2 and 6.2.
Section 8 says where the hypotheses are needed and section 9 what the
proofs do not give.

## 1. Setting

All logarithms have base two, and $\alpha=\log 3$. $T$ is the shortcut
map: $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Fix an
integer $d\ge7$ and put

$$
h=\alpha d,\qquad a=\lfloor h\rfloor-2,\qquad D=3^d,\qquad A=2^a,\qquad
s=A/D,\qquad c=D-2^d,\qquad v=c/D .
$$

Thus $2<h-a<3$, $1/8<s<1/4$ and $0<v<1$. A word is $b=b_0\cdots b_{k-1}$
with letters 0 and 1, $k\ge1$. Put

$$
B_i=\sum_{j<i}b_j,\qquad t_i=ai+B_i,\qquad \Lambda=(h-a)k-B_k .
$$

A **follower** of the word is a positive integer $X$ whose parity word
under $T$ begins $\prod_{i<k}1^d0^{a-d+b_i}$. Nothing is asked of the
parity after these blocks. Its **heads** are $X_i=T^{t_i}(X)$,
$0\le i\le k$. $M_d=2^{d-6}$ is the length of the plateau of depth $d$.

**The row.** A head $X_i$ with $i<k$ makes $d$ odd steps and then
$a-d+b_i$ even ones, so $D(X_i+1)=2^d(1+2^{a-d+b_i}X_{i+1})$, that is

$$
2^{a+b_i}X_{i+1}=DX_i+c,\qquad X_i=-v+2^{b_i}s\,X_{i+1}. \tag{1.1}
$$

Conversely, positive integers that satisfy these $k$ relations are the
heads of a follower. A step of the row is a **hop**. Its multiplier
$\mu_i=D/2^{a+b_i}$ lies between 2 and 8, and

$$
X_{i+1}>\mu_iX_i,\qquad X_{i+1}+2<\mu_i(X_i+2). \tag{1.2}
$$

So $\log X_k>\log X+\Lambda$ and $\log(X_i+2)<\log(X+2)+3i$. Every head
with $i<k$ has $X_i\equiv-1\bmod 2^d$ and $X_i\equiv-v\bmod A$ in the
rationals of odd denominator; in particular $X\ge2^d-1$.

A polynomial pair $(Q,P)$ has **joint degree** $\max(\deg Q,\deg P)$,
$\lVert Q\rVert_1$ is the sum of the absolute values of the coefficients
of $Q$, and $(F)_{\le m}$ is the part of a power series $F$ of degree at
most $m$.

## 2. All words through $a^2/256$ blocks

**Theorem 2.1.** *Let $d\ge256$ and $k\le a^2/256$. Every follower $X$ of a word of $k$ letters has $\log X>4(k-d)$.*

By (1.1), $X_i=-v+2^{b_i}sX_{i+1}$. For a window starting at $i$, put $c_0^{(i)}=1$, $c_j^{(i)}=2^{b_i+\cdots+b_{i+j-1}}$, and use $H_i(z)=\sum_j c_j^{(i)}z^j$, truncated at the available word length. For $N$ available hops,

$$
 X_i=-v\sum_{j<N}c_j^{(i)}s^j+c_N^{(i)}s^N X_{i+N}.                 \tag{2.1}
$$

The following finite criterion also applies individually to windows beyond the uniform range. Pick $m\ge1$, assume $k\ge2m+1$, and put $J=k-2m-1$. At each cut $0\le i\le J$ there is an integer polynomial pair $Q_i,P_i$ with $Q_i(0)\ne0$, of joint degree $p_i\le m$, such that

$$
 \operatorname{ord}_0(Q_i H_i-P_i)\ge m+p_i+1,\qquad
 \log\|Q_i\|_1\le4m^2,\qquad
 (Q_i(s),P_i(s))\ne(0,0).                                             \tag{2.2}
$$

To see this, choose coefficients of $Q$ of degree at most $m$ to kill the coefficients of $QH_i$ at $m+1,\ldots,2m$. For rank $r$, select $r$ independent equations and $r$ independent columns on those rows. Adjoin one other column. Alternating maximal minors give a nonzero integer kernel vector, supported on these columns. For rank zero take a unit vector. Each matrix entry is at most $2^{2m}$, so Hadamard gives
$\|Q\|_1\le(m+1)m^{m/2}2^{2m^2}\le 2^{4m^2}$. Set $P=(QH_i)_{\le m}$. Divide both polynomials by their common initial power $z^t$. This costs $t$ in contact and lowers their joint degree by at least $t$. While both vanish at $s$, divide them by $Dz-A$. This primitive factor divides them over the integers, has nonzero constant, and preserves the contact order. The coefficient norm cannot grow, since $\|(Dz-A)T\|_1\ge(D-A)\|T\|_1$. This proves (2.2), including regularity at zero.

For any pair satisfying the degree and contact conditions in (2.2), the inequality

$$
 a(m+p_i+1)>(p_i+1)h+\log(X_i+2)+\log\|Q_i\|_1                     \tag{2.3}
$$

forces $X_iQ_i(s)+vP_i(s)=0$. In fact (2.1), applied at $N=m+p_i+1$, shows that the rational expression is divisible by $2^{aN}$ in rationals with odd denominator. Multiplying by $D^{p_i+1}$ gives an ordinary integer. Since the coefficients through degree $p_i$ of $P_i$ equal those of $Q_iH_i$, and $c_j^{(i)}s^j\le(2s)^j$, we have $|P_i(s)|<2\|Q_i\|_1$. Thus (2.3) forces that integer to vanish. This is where ordinary integrality enters. Also $Q_i(s)\ne0$, by (2.2).

Suppose (2.3) holds at every cut. Then the rational functions $F_i=P_i/Q_i$ satisfy

$$
 F_i(z)=1+2^{b_i}z F_{i+1}(z)\qquad(0\le i<J).                      \tag{2.4}
$$

Indeed $P_i(0)=Q_i(0)$. The polynomial $P_i^+=(P_i-Q_i)/(2^{b_i}z)$ paired with $Q_i$ has contact at least $m+p_i$ with $H_{i+1}$. At $s$, its ratio equals $-X_{i+1}/v$ by the hop equation. The cross determinant $P_i^+ Q_{i+1}-Q_iP_{i+1}$ has degree at most $p_i+p_{i+1}$ and order at zero at least that degree, since $p_i,p_{i+1}\le m$. It also vanishes at $s\ne0$. It vanishes identically, proving (2.4). The root $s$ supplies the extra condition at equality of order and degree.

It follows from (2.4) and the last cut's contact that the first $k-m$ Taylor coefficients $f_0,\ldots,f_{k-m-1}$ of $F_0$ agree with $c_j^{(0)}$. Here the last cut is $J=k-2m-1$ and gives at least $m+1$ coefficients. Write $t_m=m(m+1)/2$. If

$$
                         k\ge m+t_m+2,                                 \tag{2.5}
$$

the positive entry is impossible. The coefficients of a rational function of joint degree at most $m$, regular at zero, satisfy an order-$m$ homogeneous recurrence from index $m+1$ on. Pad its denominator coefficients by zeros if needed. For $n\ge1$ the state $(f_n,\ldots,f_{n+m-1})$ thus has one fixed linear update. All degree-two monomials in that state have a fixed linear update in dimension $t_m$. In particular

$$
                         (f_{n+1}-f_n)(f_{n+1}-2f_n)
$$

satisfies a monic linear recurrence of order at most $t_m$, by Cayley–Hamilton. This includes $m=1$, where $f_{n+1}$ is obtained by one state update. The displayed product vanishes for $n=1,\ldots,t_m$ by (2.5), so it vanishes for every $n\ge1$. Also $f_0=1$ and $f_1\in\{1,2\}$. Induction gives $0<f_n\le2^n$ for all $n$. Consequently the series converges at $s$, with $F_0(s)=\sum_n f_ns^n>0$. Forcing gave $X_0=-v F_0(s)<0$. The contradiction uses the sign of the entry.

To check the constants, suppose $\log X\le4(k-d)$. Then $k>d$, since a head is at least $2^d-1$. By (1.2), $X_{i+1}+2<\mu_i(X_i+2)<8(X_i+2)$. In particular $\log(X_i+2)<7k+1$. Take $m=\lceil16k/a\rceil$. We have $a\ge 256$, $a<2d<2k$, $16k/a\le m\le18k/a$, and $4m^2\le (1296/256)k$. Then

$$
 a(m+p_i+1)-(p_i+1)h
 >16k-3(m+1)>7k+1+4m^2.
$$

This proves (2.3). Also $2m+1\le k$ and $m+t_m+2\le (162/256)k+(27/256)k+2<k$, proving (2.5). This establishes the theorem. It makes no spread, repetition or frequency assumption on the bits.

## 3. All words through $a^2/8$ blocks

**Theorem 3.1.** *Let $d\ge2^{14}$ and $k\le a^2/8$. Every follower $X$ of a word of $k$ letters has $\log X>4(k-d)$.*

The proof chooses the order of the polynomials from both the hypothetical entering height and the length, and continues a contact by a divisibility and a size test.

It suffices to take $k\ge a^2/256$, by Theorem 2.1. Suppose $\log X\le4(k-d)$, and write $H=\log(X+2)<4k$ and $c_i=2^{B_i}$. Choose

$$
  p=\left\lfloor\frac{H+k-2a}{2h}\right\rfloor,\quad m=2p,\quad
  B=\lceil\log(4m+4)\rceil,\quad u=a-B .
$$

Here $1\le p<5k/(2a)\le5a/16,\ m+1\le a,\ u>p$. In column $0\le j\le m$ choose $w_j=2^{(j-p)_+}z_j$ with $0\le z_j<2^{u-|j-p|}$ integral. There are $2^S$ vectors for $S=(m+1)u-p(p+1)$. At $i\ge m$ use the record $\sum_jw_j c_{i-j}/c_{i-p}$. Each summand is an integer smaller than $2^u$. For $j\le p$ the ratio is an integer at most $2^{p-j}$. For $j>p$ its denominator divides $2^{j-p}$ and its size is at most one. Thus each record lies in $[0,A/4)$. Set $t=\lfloor(S-1)/a\rfloor$. Two vectors agree at $i=m+1,\ldots,m+t$ because $A^t<2^S$. We have $N=m+t+1\le2m+2<k$. Their difference gives a nonzero integer polynomial $Q$ with

$$
      R_*=\sum_j 2^{|j-p|}|\Delta z_j|<A/4,\qquad
      \|Q\|_1\le R_*,\qquad Q(s)\ne0 .
$$

The first nonzero coefficient has 2-valuation less than $a$, so its term at $s=A/D$ has strictly smallest valuation. Let $P=(Q\sum_{i<k}c_i z^i)_{\le m}$. The contact is at least $N$, and $|P(s)|<2\|Q\|_1$ as in (2.3). The integer $D^{m+1}(XQ(s)+vP(s))$ is divisible by $2^{aN}$ by (2.1) and contact.

This integer vanishes. Indeed $at\ge S-a$, $2<h-a<3$, and $hm>H+k-2a-2h$, so

$$
 aN-(m+1)h-a
    > H+k-p^2-(m+1)(B+6)-p-4a-2h .
$$

We have $p^2\le25k/32$. The sum $(m+1)(B+6)+p+4a+2h$ is at most $(6\log a+1850)k/a<7k/32$, using $m+1\le6k/a,\ B\le\log a+3,\ 4a+2h\le7a$, and $k\ge a^2/256,\ a\ge2^{14}$. Thus $aN>(m+1)h+a+H$, which exceeds the log magnitude bound for the cleared integer.

For $j\ge N$ while contact holds through degree $j-1$, put

$$
 P_j(z)=\frac{P-Q\sum_{i<j}c_i z^i}{c_jz^j},\qquad A_j=c_j/c_{j-p}.
$$

The coefficient of degree $b\ge0$ in $A_jP_j$ is the sum of $-Q_l c_{j+b-l}/c_{j-p}$ for $b<l\le m$. Each term is integral by the column divisibility, and the sum has absolute value at most $2^b R_*$. The vanishing row and (2.1) give $X_j Q(s)+vP_j(s)=0$. For $j<k$ the actual hop gives $X_j\equiv-v\bmod A$. As $v$ is odd at two, evaluating the integral polynomial $A_jP_j$ at $s\equiv0\bmod A$ gives

$$
  A_j(P_j(0)-Q(0))=-\sum_{l=0}^m Q_l c_{j-l}/c_{j-p}\equiv0\pmod A .
$$

This integer's magnitude is at most $R_*<A$. Hence its coefficient vanishes exactly and contact continues one step. At $j=k$, the coefficient bounds imply $|P_k(s)|<2R_*$ and $|Q(s)|\ge D^{-m}$. Consequently $\log X_k<hm+a+1\le H+k-a+1$. Positive real growth gives $\log X_k>\log X+k>H+k-1$, a contradiction. The last inequality uses $X>2$. The negative fixed point passes the equality step and has no such real growth.

## 4. Paired words

A word of even length $k=2n$ is **paired** when $b_{2i+1}=1-b_{2i}$ for every $i<n$: it is a concatenation of the pairs 01 and 10. There are $2^{k/2}$ such words.

**Theorem 4.1.** *Let $d\ge256$ and $100\le k\le2^d$. Every follower $X$ of a paired word of $k$ letters satisfies*

$$
 \frac{\log X}{k}\ \ge\
 \frac{\gamma}{2}(2\alpha-\tfrac12)-\frac{250}{d}
                         -\frac{150d+305}{k},\qquad
 \gamma=2(h-a)-1=3+2\{d\alpha\}.                                      \tag{4.1}
$$

*In particular, for $d\ge10^7$ every follower of a paired word of even length $k\le2^d$ has $\log X>4(k-d)$.* At the plateau length $M_d=2^{d-6}$ the bound is $(3\alpha-3/4-o(1))M_d$, where $3\alpha-3/4=4.0048875\ldots$. The proof needs only integer heads that obey the rows (1.1); nothing is asked of the last head.

Put $\mathcal D=D^2,\ \mathcal A=2A^2,\ \sigma=\mathcal A/\mathcal D,\ h'=2h,\ a'=2a+1$, so $0<\sigma=2^{-\gamma}<1/8$. Write $\epsilon_i=b_{2i}$, $u_0=c(D+A)/\mathcal D,\ u_1=cA/\mathcal D$. Composing two inverse hops gives

$$
 X_{2i}=\sigma X_{2i+2}-u_0-u_1\epsilon_i,\qquad
 Z_i=\frac{X_{2i}+u_0/(1-\sigma)}{u_1},\qquad
 Z_i=\sigma Z_{i+1}-\epsilon_i.
$$

Here $B=cA(\mathcal D-\mathcal A)<D^4$ is a common denominator for all $Z_i$ on an integer orbit. Indeed $BZ_i=\mathcal D((\mathcal D-\mathcal A)X_{2i}+c(D+A))$. Since $1/10<u_1<1/4$ and $0<u_0/(1-\sigma)<2$, we have $4X<Z_0<30X$. Put $H=\log Z_0$. Positivity gives

$$
  2^{\gamma i}Z_0\le Z_i\le2^{\gamma i}(Z_0+2),\qquad
  \log(Z_i+2)<H+\gamma i+1.
$$

The rescaled digit sum is less than $1/(1-\sigma)<2$. The inequality $Z_i+2\le2^{\gamma i}(Z_0+2)$ follows by induction since $1-2\sigma>0$.

Use the digit series $S_i(z)=\sum_{j\ge0}\epsilon_{i+j}z^j$ through the available digits. For $2m+1$ available groups the construction of (2.2), now with matrix entries 0 and 1, yields a pair $P_i,Q_i$ of joint degree $p_i\le m$, regular at zero, with contact at least $m+p_i+1$, and

$$
 \log\|Q_i\|_1\le \log(m+1)+(m/2)\log m.
$$

Strip a common initial power of $z$ and the primitive factor $\mathcal Dz-\mathcal A$ as before. The same proof allows $P_i=0$. As $m\le k\le2^d$, this norm costs at most $dm/2+d+1$. Now $B\mathcal D^{p_i}(Z_iQ_i(\sigma)+P_i(\sigma))$ is an ordinary integer divisible by $\mathcal A^{m+p_i+1}$, by the grouped recursion and contact. Its absolute value is at most $B\mathcal D^{p_i}(Z_i+2)\|Q_i\|_1$. Thus $Q_i(\sigma)\ne0$ and $P_i(\sigma)/Q_i(\sigma)=-Z_i$ whenever

$$
 Gm>\log(Z_i+2)+\log B+d+1,\qquad
 G=h'-d/2-2\gamma .
$$

Indeed $a'(m+p_i+1)-h'p_i\ge(h'-2\gamma)m+a'$. This is the use of integrality with a denominator independent of the word length.

If $H>8k$, (4.1) follows at once from $H-\log X<5$, $k\ge100$ and $\gamma(2\alpha-1/2)/2<7$. Otherwise take

$$
 m_0=\left\lceil(H+20d)/G\right\rceil,\quad
 m_*=\left\lceil(H+\gamma n+20d)/G\right\rceil,\quad
 J=n-2m_*-1 .
$$

Since $G>2.5d$, we have $m_0\le m_*\le5k/d+9$ and $J>m_0$ for $d\ge256,\ k\ge100$. The pair is forced at cut zero for every order $m_0,\ldots,m_*$, and at every cut $0,\ldots,J$ for order $m_*$.

At one cut, the forced rational functions for orders $m$ and $m+1$, of actual degrees $p,p'$, coincide. Their cross determinant has order at least $\min(m+p+1,m+p'+2)\ge p+p'$, degree at most $p+p'$, and vanishes at $\sigma$. At adjacent cuts of common order $m_*$ apply the same determinant argument as in (2.4), using $(P_i-\epsilon_i Q_i)/z$. Thus one may start at cut zero with a pair $P_0,Q_0$ of order $m_0$, while following the identities $F_i=\epsilon_i+zF_{i+1}$ all the way to $J$. In particular

$$
 U_J(z)=\frac{P_0(z)-Q_0(z)\sum_{i<J}\epsilon_i z^i}{z^J}
$$

is a polynomial and $F_J=U_J/Q_0$. Since $J>m_0$, every coefficient of $U_J$ has absolute value at most $\|Q_0\|_1$, giving $|U_J(\sigma)|<2\|Q_0\|_1$. The nonzero number $Q_0(\sigma)$ has magnitude at least $\mathcal D^{-m_0}$. The forced equality at $J$ and growth of positive $Z_i$ give

$$
 H+\gamma J\le(h'+d/2)m_0+d+2 .
$$

This step uses the sign. A periodically repeated pair with a single fixed digit $\epsilon$ has $Z=-\epsilon/(1-\sigma)\le0$ and undergoes no positive growth.

For clarity, $m_0\le H/G+9,\ 2m_*+1\le10k/d+19,\ h'+d/2<4.5d$. Moving $\gamma(n-J)$ to the right gives

$$
 \gamma n\le \frac{d+2\gamma}{G}\,H+50k/d+45d+100 .
$$

The ratio $G/(d+2\gamma)$ is less than 3 and differs from $2\alpha-1/2$ by at most $37/d$. Together with $H-\log X<5$ this gives (4.1). For $k\ge d^2/128,\ d\ge10^7$, the two error terms in (4.1) sum to less than $1/400$, while $3\alpha-3/4>4+1/260$ by $3^{65}>2^{103}$. Hence $\log X>4k$. The shorter lengths are covered by Theorem 2.1, since $a\ge1.5d$ gives $d^2/128\le a^2/256$. A final unpaired letter is also harmless in this range: apply the bound to the preceding even length, or Theorem 2.1 at the short lengths.

**Corollary 4.2 (the logarithmic-depth family).** *In the family, block $j\ge0$ has depth $d_j=\lfloor\log(j+1)\rfloor+6$ and gap $\lfloor(\alpha-1)d_j\rfloor-2+b_j$, for an infinite sequence of letters $b_j$; the blocks of depth $d$ form its plateau of depth $d$, of $M_d$ blocks. No positive integer follows a member of the family whose plateau words are paired at an unbounded set of depths, whatever its letters at the other depths.*

*Proof.* Let $X_d$ be the head at entry to the plateau of depth $d$. There are exactly $M_d-1$ earlier blocks, and each multiplies the head plus 2 by less than 8, by (1.2). So $\log(X_d+2)<3M_d+O(1)$, with a constant that depends on the seed. At a depth where the plateau word is paired, Theorem 4.1 at $k=M_d$ gives $\log X_d\ge(3\alpha-3/4-o(1))M_d>4M_d$ for large $d$. $\square$

For general words the method of this section fails at its first step: the pairs $00$ and $11$ have different net multipliers, $D^2/A^2$ and $D^2/(4A^2)$, so there is no single grouped base.

## 5. Paired words through $2^{5d/3}$ blocks

Keep the grouped variables of section 4, with $k=2n$. **Theorem 5.1.** *Let $d\ge10^7$. Every follower $X$ of a paired word of even length $2\le k\le2^{5d/3}$ has $\log X>4(k-d)$.*

It suffices to consider $k\ge d^2/128$, by Theorem 2.1. Suppose $\log X\le4(k-d)$, so that $H=\log Z_0\le4(k-d)+5<4k$. Set

$$
 J_0=a'-0.835d,\qquad G=J_0-\gamma=h'-0.835d-2\gamma,\qquad
 m=\lceil(H+20d)/G\rceil.
$$

Here $G>2.32d,\ m\le 1.73k/d+10,\ 2m+2<n-1$. A collision of coefficient vectors keeps every later convolution error below one grouped dyadic modulus, and that permits exact continuation as in section 3.

Let $L=\lfloor\mathcal A/(16\sqrt{(m+1)(d+1)})\rfloor$. Choose $m+1$ independent integers $z_j$ uniformly from $[-L,L]$. For $m\le i<n$ put $E_i(z)=\sum_{j=0}^m z_j\epsilon_{i-j}$. For each $i$,

$$
   \Pr(|E_i|\ge\mathcal A/4)\le
       2\exp\{-\mathcal A^2/[32(m+1)L^2]\}\le2e^{-8(d+1)} .
$$

Indeed symmetry gives $\mathbb E e^{u z_j\epsilon_{i-j}}\le\cosh(uL)\le e^{u^2L^2/2}$, and optimizing the exponential Markov bound gives the displayed inequality. Since $n<2^{5d/3}$, more than half of all vectors obey $|E_i|<\mathcal A/4$ simultaneously. Also $\log(2L+1)\ge J_0$. To check the rounding, the quantity before flooring is greater than one, so $2L+1$ is at least that quantity. Now $\log(m+1)\le5d/3+1$, and $4.5+\tfrac12\log(d+1)<(0.835-5/6)d$ in this range.

Set $t_0=\lfloor((m+1)J_0-2)/a'\rfloor$. For the $t_0$ records at $i=m+1,\ldots,m+t_0$ each good vector has fewer than $\mathcal A$ choices per record. There are more good vectors than record lists. Their difference yields a nonzero $Q(z)=\sum Q_j z^j$ for which these records vanish and $|E_i(Q)|<\mathcal A/2$ at **all** $m\le i<n$. Moreover $\|Q\|_1\le2L(m+1)$ and $Q(\sigma)\ne0$. For the latter, the first nonzero coefficient has absolute value less than $\mathcal A$, so its term has strictly smallest 2-valuation. Take $P=(Q S_0)_{\le m}$. Contact is at least $N=m+t_0+1$.

As in the grouped proof, $B\mathcal D^m(Z_0Q(\sigma)+P(\sigma))$ is divisible by $\mathcal A^N$. It vanishes because $a'N-h'm\ge Gm+J_0-2$, while $\log B+\log(Z_0+2)+\log\|Q\|_1<H+20d$. For $j\ge N$ while contact holds define the integral polynomial

$$
                   P_j=(P-Q\sum_{i<j}\epsilon_i z^i)/z^j .
$$

Then $Z_jQ(\sigma)+P_j(\sigma)=0$. For $j\le n-2$, $Z_{j+1}$ is integral at two, because $BZ_{j+2}$ is an integer, $\nu_2(B)=a<a'$ and $Z_{j+1}=\sigma Z_{j+2}-\epsilon_{j+1}$. Consequently $Z_j\equiv-\epsilon_j\bmod\mathcal A$. Reducing the forced equality at $\sigma$ gives $P_j(0)-\epsilon_j Q(0)=-E_j(Q)\equiv0\bmod\mathcal A$. Its absolute value bound forces $E_j(Q)=0$ exactly. The contact thus extends to cut $n-1$.

At that cut $|P_{n-1}(\sigma)|<2\|Q\|_1,\ |Q(\sigma)|\ge\mathcal D^{-m}$, so positive growth implies $H+\gamma(n-1)\le h'm+\log\|Q\|_1+1$. Using $m\le H/G+10,\ h'<3.2d,\ \log\|Q\|_1<5d$ yields

$$
              H\ \ge\ \frac{G}{h'-G}(\gamma n-38d)
                 \ >\ 2.77(1.5k-38d)>4k .
$$

The last inequality uses $k\ge d^2/128,\ d\ge10^7$. This contradicts the assumed entry. The coefficient count constructs an exact relation for each paired word.

## 6. Words of locally bounded spread

**Theorem 6.1.** *Let $d\ge10^6$, $k=M_d$ and $W=\lceil30k/d\rceil+100$. Suppose that for every contiguous factor of the word of at most $W$ letters there is a slope $\rho\in[0,1]$ such that every prefix of that factor, of length $j$ and weight $b'$, has $\lvert b'-\rho j\rvert\le d/100$. The slopes may differ from factor to factor. Then every follower $X$ of the word has*

$$
                          \log(X+2)>1.01\Lambda .                        \tag{6.1}
$$

A global range $\max_j(B_j-\rho j)-\min_j(B_j-\rho j)\le d/100$ for one slope implies the local hypothesis, by subtraction of prefix discrepancies.

With $C_j=B_{i+j}-B_i$ at a cut, take $l=\lceil d/100\rceil+1$. In the matrix for (2.2), weight column $j$ by $2^{\lfloor\rho j\rfloor}$ and row $n$ by $2^{l-\lfloor\rho n\rfloor}$. Each resulting entry is an integer power of two with exponent between 0 and $2l$, since $|C_{n-j}-\rho(n-j)|\le d/100$. Multiply the kernel entries obtained from minors by their respective column weights to recover $Q$. Thus $\log\|Q\|_1\le\delta m+d+1$, where $\delta=d/2+2l+1$, including at most $m$ bits for the column weights. This argument bounds the heights for one window without prescribing its slope anywhere else.

Set $c_d=h-a,\ G=h-\delta-2c_d>d,\ H=\log(X+2)$. If $H>8k$ the conclusion follows immediately. Otherwise use $m_0=\lceil(H+10d)/G\rceil,\ m_*=\lceil(H+\Lambda+10d)/G\rceil,\ J=k-2m_*-1$. We have $m_*\le11k/d+11,\ m_0\le H/G+11,\ 2m_*+1\le W,\ J>m_0$. As $X_i+2\le2^{c_di-B_i}(X+2)$, (2.3) forces all orders from $m_0$ to $m_*$ at zero and order $m_*$ through cut $J$. This follows from $a(m+p+1)-(p+1)h\ge(h-2c_d)m-c_d$. Same-cut and adjacent-cut coherence apply as above.

At cut $J$ the numerator paired with the initial denominator $Q_0$ is

$$
    \frac{P_0-Q_0\sum_{i<J}2^{B_i}z^i}{2^{B_J}z^J}.
$$

Its coefficient at degree $t$ has magnitude at most $2^t\|Q_0\|_1$, since $J>m_0$ and $B_{J+t-j}-B_J\le t$ whenever the contributing index occurs. Hence $\log X_J\le (h+\delta)m_0+d+2$. Positivity gives $\log X_J\ge\log X+\Lambda-3(2m_*+1)$. In particular

$$
             \Lambda\le \frac{2\delta+2c_d}{G}H+66k/d+26d+73.
$$

Here $h+\delta<2.11d$, $H-\log X<2$, and $G/(2\delta+2c_d)>1.022$ for $d\ge10^6$, using $\alpha>103/65$. Since $\Lambda>k=2^{d-6}$, these inequalities imply (6.1).

**Corollary 6.2 (the logarithmic-depth family).** *No positive integer follows a member of the family whose plateau words satisfy the hypothesis of Theorem 6.1 at every sufficiently large depth. In particular none follows a member whose plateau words have eventually bounded global range.*

*Proof.* Let $H_d=\log(X_d+2)$ at entry to the plateau of depth $d$. By (1.2), $H_{d+1}\le H_d+\Lambda_d$. If (6.1) held at every sufficiently large depth, then $H_{d+1}/M_{d+1}\le(1+1/1.01)H_d/(2M_d)$ would force that ratio to zero. Yet $H_d/M_d>1.01$ at every such depth, because $\Lambda_d>M_d$. $\square$

The bound (6.1) concerns the actual multiplier $\Lambda$. On its own it does not reach $4k$ for an arbitrary word with the spread hypothesis.

## 7. Words of width below one

The **width** of a word of $k$ letters is

$$
\min_{0\le\rho\le1}\Bigl(\max_{0\le i\le k}(B_i-\rho i)-\min_{0\le i\le k}(B_i-\rho i)\Bigr).
$$

**Theorem 7.1.** *Let $d\ge512$. Every follower $X$ of a word of $M_d$
letters and width less than 1 has $\log X>4(M_d-1-d)$. The width of a
word of $M_d$ letters is never strictly between $1-1/M_d$ and 1, and the
word $0^{M_d-1}1$ has width $1-1/M_d$.*

*Proof.* Write $M=M_d$ and $k=M-1$, and let $w$ be the first $k$ letters
of the word. Each head $X_i$ with $0\le i\le k$ is followed by a block,
so it makes exactly $d$ odd steps and then an even one:
$X_i\equiv2^d-1\bmod2^{d+1}$.

*Few factors.* Let $\rho$ attain the width and put
$u=\max_i(B_i-\rho i)$. Since $B_0=0$, $0\le u<1$, and
$-1<B_i-\rho i-u\le0$ for every $i$, that is
$B_i=\lfloor\rho i+u\rfloor$. So
$b_i=\lfloor\rho(i+1)+u\rfloor-\lfloor\rho i+u\rfloor$, and a factor of
$j$ letters that starts at $i$ is determined by the interval that holds
the fractional part of $\rho i+u$ among those cut out of the circle by
the at most $j+1$ points $-t\rho\bmod1$, $0\le t\le j$. So the word has
at most $j+1$ distinct factors of $j$ letters, for every $j$.

*Equal factors force a divisibility.* Let $r\ge1$ and let the same
factor of $2r$ letters occur in $w$ with centres $i<j$: that is
$b_{i-r+e}=b_{j-r+e}$ for $0\le e<2r$, with $i\ge r$ and $j+r\le k$.

- The heads $X_i$ and $X_j$ follow the same $r$ letters, through
  $N=ar+B_{i+r}-B_i$ steps, and then reach a head of exact depth $d$.
  So their parity words agree on $N+d+1$ steps, and
  $X_i\equiv X_j\bmod2^{N+d+1}$.
- Composing $r$ rows (1.1) gives $2^{N'}X_i=D^rX_{i-r}+U$, where $N'$
  and the integer $U$ depend only on the $r$ letters before the centre.
  The same holds at $j$ with the same $N'$ and $U$, so $D^r$ divides
  $X_j-X_i$.

Hence $2^{d+1}(AD)^r$ divides $X_j-X_i$, and $X_j>X_i$ by (1.2). So
$X_j-X_i\ge2^{d+1}(AD)^r$.

*The count.* Suppose $\log X\le4(k-d)$. Let $\Lambda'=(h-a)k-B_k$ be
the logarithm of the multiplier of $w$. By (1.2) every head has
$X_j+2<2^{\Lambda'}(X+2)$, so two heads differ by less than
$2^{\Lambda'}(2^{4(k-d)}+2)<2^{d+1}\,2^{4k-5d+\Lambda'}$. Put

$$
r=\left\lceil\frac{4k-5d+\Lambda'}{h+a}\right\rceil,\qquad m=2r .
$$

Then $(AD)^r\ge2^{4k-5d+\Lambda'}$, so by the last paragraph no factor of
$m$ letters occurs twice in $w$. Since $\Lambda'<3k$ and $h+a>2a$,
$0<m<7k/a+2<k$. The $k-m+1$ factors of $m$ letters of $w$ are therefore
distinct, and there are at most $m+1\le1+(a/8-1)m$ of them. So
$k\le am/8<7k/8+a/4<k$, because $k>2a$. This contradiction proves
$\log X>4(k-d)$.

*The widths.* The function of $\rho$ in the definition is the difference
of the convex piecewise linear function $\max_i(B_i-\rho i)$ and the
concave one $\min_i(B_i-\rho i)$. It is convex and piecewise linear,
and its breakpoints are among the values $(B_i-B_{i'})/(i-i')$, with
denominator at most $M$. Its minimum on $[0,1]$ is attained at 0, at 1
or at a breakpoint, so at a rational $\rho=p/q$ with $q\le M$, and there
its value is a multiple of $1/q$. A width below 1 is therefore at most
$1-1/q\le1-1/M$. For $0^{M-1}1$ the range at slope $\rho$ is
$\max(\rho(M-1),1-\rho)$, least at $\rho=1/M$, where it is $1-1/M$.
$\square$

The same argument proves more than is stated: it uses only that the
word has at most $1+(a/8-1)m$ distinct factors of each length $m$.

## 8. Where the hypotheses are needed

- **A positive follower.** The rational $x_b=-c/(D-2^{a+b})$ is fixed
  by the hop with letter $b$. It is negative, lies in the rationals of
  odd denominator, follows the constant word $b^k$ for every $k$, and
  satisfies every row (1.1). At $d=7$ and $b=0$ it is $-2059/1675$. So
  no bound of this page holds for negative followers. Section 2 ends
  with the sign of the entry, and sections 3 to 7 with the growth (1.2)
  of a positive head.
- **An integer follower.** If $R<2^e$ is the least positive integer in
  the cylinder of a parity prefix of $e$ steps, then $R/(1+2^e)$ is a
  positive rational of odd denominator below 1 that follows the same
  prefix. So no bound of this page holds for positive rational
  followers. Each proof clears a fixed power of $D$ and then needs an
  ordinary integer, of bounded size, that is divisible by a large power
  of 2.
- **The pairing in clause (b).** The pairs 00 and 11 have different
  multipliers. The word $1^{M/2}0^{M/2}$ is not paired, and it fails the
  hypothesis of clause (c) as well: on the window $1^r0^r$ about its
  middle the least value of the largest prefix error is $r/3$, at the
  slope $2/3$, and $r$ may be taken as $\lfloor W/2\rfloor$. Clause (a)
  still applies to it in its range of lengths.
- **The map.** For $3x-1$ the fixed point of the hop with letter 0 is
  the positive rational $2059/1675$ at depth 7, and the sign argument of
  section 2 fails.

## 9. What the proofs do not give

- **No bound for every word at the plateau length.** Clause (a) stops
  at $a^2/8$ blocks, and $M_d=2^{d-6}$ is far beyond it. A bound
  $\log X>4(k-d)$ for every word of every length is open.
- **Clause (c) prices the multiplier, not the length.** For the
  all-one word, of spread zero, $1.01\Lambda<2.02k$. That word is
  covered by its period, not by clause (c).
- **Not the logarithmic-depth family.** Corollaries 4.2 and 6.2 exclude
  the members whose plateau words are paired at unbounded depths, or of
  locally bounded spread at all large depths. A member whose plateau
  words avoid both conditions is not reached.
- **No tier from neighbouring claims.** The bounds are proved here from
  the rows (1.1) alone. The criteria of L13486 and L13487 are different
  statements, and their standing does not transfer.
