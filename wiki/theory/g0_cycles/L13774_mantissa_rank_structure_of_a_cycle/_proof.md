---
name: theory/g0_cycles/L13774_mantissa_rank_structure_of_a_cycle/_proof
desc: |
  Proof of L13774: the corrections are dyadic cells, a lemma on bijections of
  the integers that commute with a translation gives the lift and the bound
  and parity of the number of nests, one nest gives the exchange of adjacent
  ranks after half a period, and the limits are two explicit lists of 17
  integers and the disjoint arcs at record pairs.
tags: []
sources: []
created: 2026-12-11T00:15:05Z
updated: 2026-12-11T00:15:05Z
---

# theory/g0_cycles/L13774_mantissa_rank_structure_of_a_cycle/_proof

[[theory/g0_cycles/L13774_mantissa_rank_structure_of_a_cycle/_index|..]]

***

Proof of [the claim L13774](_index.md), in its notation. The proof uses no
other claim and no theorem from outside. The finite facts of clause (C1)
are checked by [evidence/main.py](evidence/main.py).

## Conventions

A **unit** is a positive rational whose numerator and denominator are odd.
Two units with the same mantissa are equal: their quotient is a power of
$2$ and a unit, so it is $1$. In particular distinct odd integers have
distinct mantissas, and the numbering of a list by increasing mantissa is
well defined.

For a list, the **lifted cell** of an integer index $i$ is

$$
J_i=[\,3U_i,\ 3U_i+C_i),\qquad J_{i+K}=2J_i ,
$$

so that $J_i=2^{r_i}I_i$ for $0\le i<K$. The index $i$ stands for the state
$x_{[i]}$, where $[i]$ is the residue of $i$ modulo $K$, and
$U_i=x_{[i]}C_i$ for every $i$. The sequence $U_i$ is strictly increasing
over the integers, and $U_i\in[2^k,2^{k+1})$ exactly when
$kK\le i<(k+1)K$.

Let $U'_0<\dots<U'_{K-1}$ be the mantissas of the $K$ successors, extended
by $U'_{k+K}=2U'_k$. They are distinct because the successors are distinct
odd integers.

## 1. The cells

**Lemma 1.** Let $x>1$ be odd with $F(x)>1$, and $b=m(3x)$. Then
$2^b<3x<3x+1<2^{b+1}$.

*Proof.* $3x$ is odd and greater than $1$, so it is not a power of $2$ and
$2^b<3x<2^{b+1}$. Hence $3x+1\le2^{b+1}$, and equality would give
$F(x)=1$. $\square$

Take a list and a rank $i$, and write $x=x_i$, $b=m(3x)$. Since
$3U_i=3x\,C_i$ lies in $[3,6)$, $r_i=b-m(x)$ is $1$ or $2$, and by Lemma 1

$$
J_i=C_i\,[\,3x,\ 3x+1)\subset(2^{r_i},\,2^{r_i+1}),\qquad
I_i=[\,3x\,2^{-b},\ (3x+1)\,2^{-b})\subset(1,2).
$$

So $I_i$ is the dyadic cell $[k2^{-s},(k+1)2^{-s})$ with $k=3x$ and $s=b$. Its left end is the
mantissa of $3x_i$. Its right end is $(3x+1)2^{-b}$, a power of $2$ times
$F(x)$ that lies in $(1,2)$: it is the mantissa of $F(x_i)$. The left ends
of the $K$ cells are distinct, because the $3x_i$ are distinct odd
integers, and so are the right ends, because the $F(x_i)$ are.

Two dyadic cells are disjoint or one contains the other: the cell of the
finer grid lies in one cell of the coarser grid. If $I_j\subset I_i$ with
$i\ne j$, the two left ends differ and the two right ends differ. This is
the first part of (A).

**The cover.** Each lifted cell lies strictly inside one octave
$(2^k,2^{k+1})$, each rank has exactly one lifted cell in each octave, and
in the octave of $2^k$ the lifted cells are the $2^kI_i$. So for every
integer $i$, the number of $j\ne i$ with $J_j\subset J_i$ is $d_{[i]}$, and
the number with $J_j\supset J_i$ is $h_{[i]}$.

**The lift.** For $0\le i<K$ the right end of $J_i$ is
$2^{r_i}U(F(x_i))=2^{r_i}U'_{\pi(i)}=U'_{P(i)}$. By the two periodicities
the right end of $J_i$ is $U'_{P(i)}$ for every integer $i$. So $P$ is a
bijection of the integers with $P(i+K)=P(i)+K$, and

$$
P(i)<P(j)\iff\text{the right end of }J_i\text{ is less than that of }J_j,
\tag{1.1}
$$

while the left ends $3U_i$ increase with $i$.

## 2. Two lemmas on periodic bijections

Fix $K\ge1$. A **periodic bijection** is a bijection $Q$ of the integers
with $Q(i+K)=Q(i)+K$. Its displacement $Q(i)-i$ has period $K$, so it is
bounded; its **mean** is $c(Q)=\frac1K\sum_{0\le i<K}(Q(i)-i)$, and the sum
may be taken over any set of representatives modulo $K$. An **inversion**
of $Q$ is a pair $i<j$ with $Q(i)>Q(j)$. Put

$$
b_Q(i)=\#\{j>i:\ Q(j)<Q(i)\},\qquad a_Q(i)=\#\{j<i:\ Q(j)>Q(i)\}.
$$

Both are finite and have period $K$. Translation by $K$ acts on the
inversions; each orbit has one inversion $(i,j)$ with $0\le i<K$ and one
with $0\le j<K$, so the number of orbits is

$$
N(Q)=\sum_{0\le i<K}b_Q(i)=\sum_{0\le i<K}a_Q(i). \tag{2.1}
$$

**Lemma 2.** For a periodic bijection $Q$ and every integer $i$,
$Q(i)=i+c(Q)+b_Q(i)-a_Q(i)$.

*Proof.* For sets $X,Y$ of integers that contain every integer below some
bound and none above another, put
$\delta(X,Y)=|X\setminus Y|-|Y\setminus X|=\sum_n(1_X(n)-1_Y(n))$, a finite
sum. Then $\delta(X,Z)=\delta(X,Y)+\delta(Y,Z)$, and
$\delta((-\infty,s),(-\infty,t))=s-t$. Put
$X_s=Q^{-1}((-\infty,s))$; it is a set of this kind because the
displacement is bounded. Passing from $s$ to $s+1$ adds one element to
$X_s$ and one to $(-\infty,s)$, so $\varphi=\delta(X_s,(-\infty,s))$ does
not depend on $s$. Now

$$
X_{Q(i)}\setminus(-\infty,i)=\{j>i:\ Q(j)<Q(i)\},\qquad
(-\infty,i)\setminus X_{Q(i)}=\{j<i:\ Q(j)>Q(i)\},
$$

so
$b_Q(i)-a_Q(i)=\delta(X_{Q(i)},(-\infty,i))=\varphi+Q(i)-i$. Summing over
$0\le i<K$ and using (2.1) gives $\varphi=-c(Q)$. $\square$

**Lemma 3.** Let $K\ge2$ and let $Q$ be a periodic bijection whose mean
$c$ is an integer. Then the permutation of the residues modulo $K$ that
$Q$ induces is the translation by $c$ composed with $N(Q)$ transpositions
of two neighboring residues. If $N(Q)=1$, there is $p$ with $Q(p)=p+1+c$,
$Q(p+1)=p+c$, and $Q(i)=i+c$ for $i$ not congruent to $p$ or $p+1$.

*Proof.* Replace $Q$ by $Q-c$, so that $c=0$, and induct on $N=N(Q)$. If
$N=0$ then $b_Q=a_Q=0$ by (2.1), and $Q$ is the identity by Lemma 2. Let
$N>0$. Then $Q$ is not increasing, so $Q(k)>Q(k+1)$ for some $k$. Let
$\sigma_k$ exchange $k+nK$ and $k+1+nK$ for every integer $n$; these pairs
are disjoint because $K\ge2$. The map $\sigma_k$ keeps the order of every
pair $i<j$ that is not one of the exchanged pairs: it is injective and
moves every integer by at most $1$, which settles $j-i\ge2$; and if
$j=i+1$, then $i$ moves up only when $i\equiv k$, and $j$ moves down only
when $j\equiv k+1$, and either makes the pair an exchanged one. So $(i,j)\mapsto(\sigma_k(i),\sigma_k(j))$ is a bijection
of the pairs $i<j$ other than the exchanged ones, and it carries the
inversions of $Q$ among them to those of $Q'=Q\sigma_k$. The exchanged
pairs are inversions of $Q$ and not of $Q'$, and they form one orbit. So
$N(Q')=N-1$. $Q'$ is a periodic bijection with mean $0$, because
$Q'(k)+Q'(k+1)=Q(k)+Q(k+1)$. After $N$ steps
$Q\sigma_{k_1}\cdots\sigma_{k_N}$ is the identity, so
$Q=\sigma_{k_N}\cdots\sigma_{k_1}$, and $\sigma_k$ induces the
transposition of the residues of $k$ and $k+1$. If $N=1$ then
$Q=\sigma_p$. $\square$

## 3. Clause (A)

**The lift formula.** Apply Lemma 2 to $P$. By (1.1), $j<i$ and
$P(j)>P(i)$ say that the left end of $J_j$ is to the left of that of $J_i$
and its right end to the right: $J_j\supset J_i$ with $j\ne i$.
Conversely a containment of distinct lifted cells is proper at both ends.
So $a_P(i)=h_{[i]}$, and in the same way $b_P(i)=d_{[i]}$; by (2.1),
$N(P)=N$. The mean is

$$
c(P)=\frac1K\sum_{0\le i<K}\bigl(\pi(i)-i+K\,r_i\bigr)=A_0 ,
$$

because $\pi$ permutes the ranks. Hence $P(i)=i+A_0+d_i-h_i$.

**The size of a nest.** Let $(i,j)$ be a nest, $x=x_i$, $y=x_j$,
$b=m(3x)$, $b'=m(3y)$. The cell $I_j$ is properly inside $I_i$ at both
ends, so $n=b'-b\ge1$ and

$$
3x\,2^n<3y,\qquad 3y+1<(3x+1)\,2^n .
$$

Put $v=y-2^nx$. It is positive by the first inequality and odd because $y$
is odd, and the second inequality is $3v+1<2^n$. With $v\ge1$ this gives
$2^n>4$, so $n\ge3$ and $y>8x$. If the largest state is less than $8$
times the least there is no nest.

**Cycles.** On a cycle the successors are the states, so $U'=U$, $\pi$ is
the successor permutation of the ranks, and the right end of $J_i$ gives

$$
U_{P(i)}=3U_i+C_i\qquad\text{for every integer }i. \tag{3.1}
$$

For $0\le i<K$ write $e_i=v_2(3x_i+1)$. Then
$U_{P(i)}=2^{r_i}C_{\pi(i)}x_{\pi(i)}$ and
$3U_i+C_i=(3x_i+1)C_i=2^{e_i}x_{\pi(i)}C_i$, so
$r_i=e_i+m(x_{\pi(i)})-m(x_i)$. Summing over the ranks gives $A_0=A$.

**The bound and the parity.** By Lemma 3, $\pi$ is the translation by $A$
of the residues modulo $K$ composed with $N$ transpositions. The
translation has $\gcd(K,A)$ cycles, and $\pi$ has one, because $F$ permutes
the states in one cycle. Composing a permutation with a transposition
changes its number of cycles by exactly one. So $N\ge\gcd(K,A)-1$ and
$N\equiv\gcd(K,A)-1\pmod 2$.

## 4. Clause (B)

Let $N=1$. By the bound and the parity, $\gcd(K,A)=2$. By Lemma 3 with
$c=A$ there is $p$, which may be taken in $[0,K)$, with

$$
P(p)=p+1+A,\qquad P(p+1)=p+A,\qquad P(i)=i+A\ \text{ otherwise},
$$

where "otherwise" means $i$ not congruent to $p$ or $p+1$ modulo $K$.
Since $\gcd(L,a)=1$, $K$ divides $tA$ exactly when $L$ divides $t$, and
$tA\equiv\pm1$ modulo $K$ is impossible because $K$ and $A$ are even. So
for $i=p+tA$: if $L\nmid t$, then $P(i)=i+A$ and $P(i+1)=i+1+A$; if
$L\mid t$, then $P(i)=i+1+A$ and $P(i+1)=i+A$. Among $L$ consecutive
values of $t$ exactly one is divisible by $L$, and $LA=aK$, so

$$
P^L(i)=i+1+aK,\qquad P^L(i+1)=i+aK. \tag{4.1}
$$

The residues of $tA$ for $0\le t<L$ are the even residues modulo $K$, each
once. So the residues of $p+tA$ are those of the parity of $p$, the
residues of $p+1+tA$ are the others, and the $L$ pairs partition the
ranks.

Iterating (3.1) gives, for every integer $j$ and every $n\ge0$,

$$
U_{P^n(j)}=3^nU_j+\sum_{0\le s<n}3^{n-1-s}C_{P^s(j)}. \tag{4.2}
$$

Take $n=L$ at $j=i+1$ and at $j=i$ and subtract. By (4.1) the left side is
$U_{i+aK}-U_{i+1+aK}=-2^a(U_{i+1}-U_i)$, so

$$
S=-(2^a+3^L)\,(U_{i+1}-U_i).
$$

The gap $U_{i+1}-U_i$ is a positive dyadic rational. The integer
$2^a+3^L$ is odd and prime to $3$. If the gap has numerator $g$ in lowest
terms, the numerator of $|S|$ is $(2^a+3^L)\,g$, and
$\operatorname{str}(S)=(2^a+3^L)\operatorname{str}(U_{i+1}-U_i)$, which is
not $0$.

## 5. Clause (C1)

**Every cycle is in the class.** A state is $F$ of a state, so it is the
odd part of a number $3x'+1$ and is not divisible by $3$. $\pi$ is one
cycle. $2^A=\prod_x(3+1/x)>3^K$ over the states, and $A_0=A$. The two
matching conditions hold because $F(x_i)=x_{\pi(i)}$.

**The sums on a cycle.** For every integer $i$, $P^K(i)\equiv i$ modulo
$K$, and the displacements along the $K$ steps are those of the $K$ ranks,
once each, so $P^K(i)=i+AK$. By (4.2) with $n=K$, at $j$ and at $i$,

$$
S(i,j)=(2^A-3^K)\,(U_j-U_i).
$$

For a reversing sum, (4.2) with $n=q$ gives
$2^a(U_i-U_j)=3^q(U_j-U_i)+S$, so $S=-(2^a+3^q)(U_j-U_i)$. In both cases
$U_j-U_i$ is a positive dyadic rational and the divisor is a positive
integer prime to $6$, so $\operatorname{str}$ of the sum is the divisor
times $\operatorname{str}(U_j-U_i)\ge1$. A cycle therefore has no sum whose
$\operatorname{str}$ is less than its divisor, and the forcing estimate
would exclude every cycle.

**The first list.** Its states, in the order of the claim, have the
successors

```text
199 209 433 227 119 481 251 263 137 557 145 77 647 163 173 91 371
```

and the values $m(x_i)$

```text
8 7 9 7 6 9 7 7 6 8 7 7 8 7 6 8 7
```

The states are distinct, odd and prime to $3$, and the successors are
distinct. Sorting the successors by mantissa gives $\pi(i)=i+10$ modulo
$17$, a single cycle, with $r_i=1$ for $i\le6$ and $r_i=2$ for $i\ge7$. So
$A_0=27$, $P(i)=i+27$, $N=0$, and $2^{27}-3^{17}=5077565>0$. The
successor at rank $i$ and the state at rank $\pi(i)$ have the same binary
length and the same first two binary digits, for every $i$. So the list is
in the relaxed class. Since $K=17$ is odd it has no reversing sum. Put
$f_i=2^{9-m(x_i)}$, extended by $f_{i+17}=2f_i$, and
$H_i=\sum_{0\le s<17}3^{16-s}f_{i+27s}$, extended by $H_{i+17}=2H_i$. Then
$2^9S(i,j)=H_j-H_i$. For instance $H_1=2171766556$ and $H_3=2367235004$,
with difference $195468448=2^5\cdot6108389$. The program computes the
$272$ values of $\operatorname{str}$; the least is $6108389$, at the pairs
$(1,3)$, $(4,6)$ and $(11,13)$, and it exceeds $5077565$. So the forcing
estimate fails on this list.

**The second list and the orbit segment.** The program checks the same
facts for the second list, where again $\pi(i)=i+10$ modulo $17$ and
$P(i)=i+27$, with least value $5948261$ at the pair $(14,16)$; and for the
first $17$ odd states $z_0=73254049,z_1,\dots,z_{16}$ of the orbit of
$73254049$, with $F(z_{16})=70482797$ and least value $6108389$. In the
orbit segment $16$ of the $17$ successors are states of the list.

## 6. Clause (C2)

**Record pairs.** $\alpha$ is irrational, so
$\rho(l)=\lceil l\alpha\rceil-l\alpha$ lies in $(0,1)$ for $l\ge1$, and
$(K,A)$ is a record pair exactly when $K\ge2$, $A=\lceil K\alpha\rceil$ and
$\rho(K)<\rho(l)$ for $0<l<K$. The values $\rho(l)$ have infimum $0$: for
$n\ge1$, two of the fractional parts of $0,\alpha,\dots,n\alpha$ are within
$1/n$ of each other, so some $l\ge1$ has $l\alpha$ within $1/n$ of an
integer; if $l\alpha$ is below that integer, $\rho(l)<1/n$; if it is above
by $\delta$, then with $M=\lfloor1/\delta\rfloor$ the fractional part of
$Ml\alpha$ is $M\delta\in(1-\delta,1)$ and $\rho(Ml)<\delta<1/n$. The
infimum is not attained, so the running minimum of $\rho$ decreases
infinitely often, and there are infinitely many record pairs. If
$g=\gcd(K,A)>1$ for a record pair, then $A/g-(K/g)\alpha=\rho(K)/g$ lies in
$(0,1)$, so $\rho(K/g)=\rho(K)/g<\rho(K)$, against the record. So
$\gcd(K,A)=1$. The first record pairs are found by comparing the integers
$2^{A}3^{l}$ and $2^{A_l}3^{K}$, with $A_l=\lceil l\alpha\rceil$ the binary
length of $3^l$; the program does this for $K\le700$.

**The rational cycle of a word.** Let $(K,A)$ be a record pair and
$e_0,\dots,e_{K-1}$ positive integers with sum $A$, with indices modulo
$K$. For each $t$ put

$$
B_t=\sum_{0\le s<K}3^{K-1-s}\,2^{e_t+\dots+e_{t+s-1}},\qquad
y_t=\frac{B_t}{2^A-3^K}.
$$

Then $2^{e_t}B_{t+1}=3B_t+(2^A-3^K)$, so $2^{e_t}y_{t+1}=3y_t+1$, and this
$y_0$ is that of the claim. The denominator is positive because
$A>K\alpha$, and odd. $B_t$ is odd: its term $s=0$ is $3^{K-1}$ and the
others are even. So the $y_t$ are positive units, and
$e_t=v_2(3y_t+1)$ in the $2$-adic sense. By $2^{e_t}y_{t+1}=3y_t+1$ the
denominator of $y_{t+1}$ in lowest terms divides that of $y_t$; going
round, all are equal to one odd $q$. The $y_t$ are distinct: if
$y_t=y_{t+l}$ with $0<l<K$, the exponents from $t$ on and from $t+l$ on
agree, so the word is invariant under the rotation by $l$, hence by
$g'=\gcd(l,K)<K$. It is then a block of length $g'$ repeated $n=K/g'>1$
times, and $n$ divides both $K$ and $A$, against $\gcd(K,A)=1$.

Number the $y_t$ by increasing mantissa, which is possible because they
are distinct units, and extend $U$ and $C$. The number $3U_i+C_i$ is
$(3y+1)C_i$ for the state $y$ of index $i$, a power of $2$ times the next
state, so it is $U_{P(i)}$ for exactly one index $P(i)$, and $P$ is a
periodic bijection. As in section 3, writing $P(i)=\pi(i)+Kb_i$ for
$0\le i<K$ gives $b_i=e+m(y')-m(y)$ for the state $y$ of rank $i$, its
exponent $e$ and its successor $y'$, so the mean of $P$ is $A$.

**The arcs are disjoint.** Put
$\varepsilon_t=\log_2\bigl(1+1/(3y_t)\bigr)>0$ and
$\lambda_t=\log_2y_t+e_0+\dots+e_{t-1}$ for $t\ge0$, with $y$ and $e$ read
modulo $K$. Then

$$
\lambda_{t+1}=\lambda_t+\alpha+\varepsilon_t,\qquad
\lambda_{t+K}=\lambda_t+A,\qquad
\sum_{0\le t<K}\varepsilon_t=A-K\alpha=\rho(K)<1 .
$$

On the circle of the reals modulo $1$, the point of $y_t$ is
$\lambda_t$, and the interval $[3U,\,3U+C)$ of $y_t$ and all its doubles
become the arc $\Lambda_t=[\lambda_t+\alpha,\ \lambda_t+\alpha+\varepsilon_t)$,
of length $\varepsilon_t<1$. The intervals $[3U_i,3U_i+C_i)$ over all
integers $i$ are pairwise disjoint exactly when the $K$ arcs are. If two
half-open arcs meet, the left end of one lies in the other. Suppose the
left end of $\Lambda_{t+l}$ lies in $\Lambda_t$, with $0<l<K$. Then for an
integer $n$,

$$
0\le l\alpha+\sum_{0\le v<l}\varepsilon_{t+v}-n<\varepsilon_t .
$$

The right inequality gives $n>l\alpha+\sum_{1\le v<l}\varepsilon_{t+v}\ge
l\alpha$. The left one gives
$n\le l\alpha+\sum_{0\le v<l}\varepsilon_{t+v}<l\alpha+\rho(K)$, because
the sum has $l<K$ of the $K$ positive terms of total $\rho(K)$. So
$0<n-l\alpha<\rho(K)$, hence $\rho(l)<\rho(K)$, against the record. The
arcs are pairwise disjoint.

**The lift is the translation.** The left ends $3U_i$ increase with $i$.
Two disjoint intervals are in the same order by their right ends as by
their left ends. So $U_{P(i)}$ increases with $i$, $P$ is increasing, it
has no inversion, and by Lemma 2 it is the translation by its mean $A$.

**After clearing the denominator.** The integers $z_t=qy_t$ are odd and
satisfy $2^{e_t}z_{t+1}=3z_t+q$, so they form a cycle of
$x\mapsto(3x+q)/2^{v_2(3x+q)}$. On the circle, $\log_2z_t$ is
$\lambda_t+\log_2q$, and the interval $[3U,\,3U+qC)$ of $z_t$ becomes the
arc $\Lambda_t+\log_2q$. So the picture is that of the $y_t$ turned by
$\log_2q$: the arcs are pairwise disjoint, and the lift, which is that of
the $y_t$ conjugated by a translation of the indices, is again the
translation by $A$. A cycle of $F$ whose counts are a record pair is the
case $q=1$.

## 7. Other offsets, and what the program can test

For an odd $d\ge1$, take a cycle of $x\mapsto(3x+d)/2^{v_2(3x+d)}$ with
$K\ge2$ odd positive states, numbered by mantissa, and let $P(i)$ be the
index with $U_{P(i)}=3U_i+dC_i$. As in section 6, $P$ is a periodic
bijection with mean $A$, the sum of the exponents. Lemmas 2 and 3 use
nothing else, so

$$
P(i)=i+A+b_P(i)-a_P(i),\qquad N(P)\ge\gcd(K,A)-1,\qquad
N(P)\equiv\gcd(K,A)-1\pmod 2,
$$

and if $N(P)=1$ the argument of section 4 gives the pairs, (4.1), and
$d\,S=-(2^a+3^L)(U_{i+1}-U_i)$. In the same way
$d\,S(i,j)=(2^A-3^K)(U_j-U_i)$ for the full sums. What is special to
$d=1$ is section 1: the corrections are dyadic cells, they do not cross,
the inversions of $P$ are the nests, $r_i$ is the actual clock, and no
factor $d$ weakens the two divisibilities.

No cycle of $F$ with $K\ge2$ is known. The program therefore tests the
list part of (A) on lists, and the steps above on the cycles of $3x+d$ it
finds, where it also shows that each property special to $d=1$ fails for
some $d>1$.
