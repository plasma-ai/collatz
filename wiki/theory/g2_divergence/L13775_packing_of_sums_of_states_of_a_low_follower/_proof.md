---
name: theory/g2_divergence/L13775_packing_of_sums_of_states_of_a_low_follower/_proof
desc: |
  Proof of L13775. Divisibility propagates an equality below the first
  carry. Growth bounds the possible largest index, and a bound on the
  highest differing index controls the number of lost sums. Unit intervals
  for sums of powers of 9/8 give the ceiling for the specified pair tests.
tags: []
sources: []
created: 2026-12-11T16:29:32Z
updated: 2026-12-11T16:29:32Z
---

# theory/g2_divergence/L13775_packing_of_sums_of_states_of_a_low_follower/_proof

***

This proof of
[[theory/g2_divergence/L13775_packing_of_sums_of_states_of_a_low_follower/_index|L13775]]
uses the integer recurrence and elementary counting. A representation is an
index multiset, with multiplicity vector $\mu=(\mu_0,\ldots,\mu_d)$ of mass
$K=\sum_j\mu_j$. For a second representation $\nu$ of the same mass, write
$c=\mu-\nu$. After common copies are removed, each side has mass
$s=\sum_{c_j>0}c_j=\sum_{c_j<0}(-c_j)$. Put
$F(X)=\sum_{j=0}^d c_jX^j$ and $\lambda=9/8$.

## 1. Packing at block scale

Let $A=9^m$, $B=8^m$ and $\beta=A/B$, with $m\ge1$. Suppose
$B Y_{i+1}=A Y_i-a-g u_i$ for $0\le i<L$, where the states and digits are
integers, $a,g$ are fixed integers, $g$ is odd, and the $u_i$ lie in an
interval of width $R\ge1$.
Suppose also $Y_i=\sigma\alpha\beta^i+\varepsilon_i$ for $0\le i\le L$,
with $\sigma>0$, $\alpha\ge1$ and $|\varepsilon_i|\le\sigma$. Take
$1\le K\le(B-1)/R$, $d\ge1$ and $L\ge19d+24$.

For two different multisets put $H_i=\sum_j c_jY_{i+j}$, up to shift
$q=L-d$. The constant $a$ cancels because $\sum_j c_j=0$, giving

$$
B H_{i+1}=A H_i-g D_i,\qquad D_i=\sum_j c_j u_{i+j},\qquad
|D_i|\le sR\le B-1\qquad(0\le i<q).
$$

Each side of the difference $D_i$ sums $s$ digits in the same interval,
which gives the bound $sR$. If $H_i=0$, integrality and $\gcd(g,B)=1$ give $B\mid D_i$.
Thus $D_i=0$ and $H_{i+1}=0$. An equality at shift zero would imply $H_q=0$.

Let $t$ be the largest index with $c_t\ne0$. The integer $B^t F(\beta)$ is
congruent to $c_t A^t$ modulo $B$. Since $0<|c_t|\le K<B$ and
$\gcd(A,B)=1$, it is nonzero. In particular $|F(\beta)|\ge B^{-d}$.
In $H_q$ the term $\sigma\alpha\beta^q F(\beta)$ has magnitude at least
$\sigma\beta^q/B^d$, while $\left|\sum_j c_j\varepsilon_{q+j}\right|\le2K\sigma$.
Now $\lambda^{18}>8$ and $\lambda^6>2$ by integer powers. Hence
$\beta^{18d}>B^d$ and $\beta^{24}>16^m\ge2B>2K$. As $q\ge18d+24$,
the first term has greater magnitude than the error. This contradicts
$H_q=0$ and proves (a).

## 2. Integer followers and the first split

For the ordinary orbit $M_{i+1}=M_i+\lfloor M_i/8\rfloor$, the digit
$e_i=M_i\bmod8$ gives $8M_{i+1}=9M_i-e_i$. Suppose the first $L$ digits
belong to $\{0,\ldots,R\}$ with $1\le R\le7$ and $M_0\ge R+1$. Set $z_L=0$
and define $9z_i=e_i+8z_{i+1}$ backwards. Then $0\le z_i\le R$ by induction.
Subtracting the two recurrences gives

$$
M_i=\xi\lambda^i+z_i,\qquad \xi=M_0-z_0\ge1.
$$

In particular a binary follower gives (a) at $m=1$ with $\sigma=1$ and
$\alpha=\xi$. For a block of $m$ binary digits the same formula sampled at
$im$ gives $Y_i=M_{im}=\xi\beta^i+z_{im}$. Iterating the state recurrence
shows that its deposit is

$$
9^m M_{im}-8^m M_{(i+1)m}
=\sum_{r=0}^{m-1}9^{m-1-r}8^r e_{im+r}.
$$

Thus (a) applies whenever these deposits have the form $a+g u_i$ in its
hypotheses. Here $L$ block transitions use $mL$ ordinary digits, and $z$ is
constructed over those $mL$ digits.

Return to unit scale and put $k=\lfloor7/R\rfloor+1$. Write
$H_i=\sum_j c_j M_{i+j}$ and $D_i=\sum_j c_j e_{i+j}$. For $q=L-d$,

$$
8H_{i+1}=9H_i-D_i,\qquad |D_i|\le Rs\quad(0\le i<q),
\qquad |H_i-\xi\lambda^iF(\lambda)|\le Rs\quad(0\le i\le q).
$$

For a nonzero row of reduced mass $s\le k\le8$, use its *lowest* occupied
index $\ell$ to prove $F(\lambda)\ne0$, even when the highest coefficient
has magnitude eight. Write $F=X^\ell G$ and let $b=\deg G$.
The integer $8^bG(9/8)$ is $8^b c_\ell$ modulo $9$, nonzero since
$0<|c_\ell|\le8$. Thus $8^dF(\lambda)$ is a nonzero integer. When
$L\ge19d+24$, the geometric term at $q$ has magnitude at least
$\lambda^{18d+24}/8^d>16$, while $Rs\le Rk\le7+R\le14$. In particular
$H_q\ne0$.

If $s<k$, an equality gives $8\mid D_i$ and $|D_i|\le7$, hence persists for
one more step. It cannot persist to $q$. This proves distinctness below $k$.
For a tied pair of mass $k$, the same argument rules out a common entry,
since removing it would leave $s<k$. Some shift $0\le i<q$ must have $H_i=0$
and $H_{i+1}\ne0$. At any such split, $D_i$ is a nonzero multiple of eight
of magnitude at most $Rk\le14$, so $D_i=\pm8$ and $H_{i+1}=\mp1$.
For $R=1$ the two digit totals are consequently $0$ and $8$. One side
has eight zeros and the other eight ones. More generally the two totals
force all digits to opposite endpoints whenever $Rk=8$.

## 3. Multiplicity at the threshold and one above it

The shifted states $U_j=M_j-R$ are positive and
$8U_{j+1}=9U_j+R-e_j\ge9U_j$. If $j$ is the largest index used in a
representation of a total $S$ by $h$ entries, then

$$
U_j\le S-hR\le hU_j .
$$

If $a$ and $b$ are the smallest and largest possible such indices, this
gives $\lambda^{b-a}U_a\le U_b\le hU_a$. Thus there are at most
$p(h)=1+\lfloor\log_\lambda h\rfloor$ possible largest indices.
At $h=k$ the representations of one sum have disjoint supports, so their
largest indices distinguish them. At $h=k+1$, remove one occurrence of the
largest index $j$. For fixed $j$ the remaining multiset determines the
original one and represents the $k$-sum $S-M_j$. The two multiplicity
bounds are therefore $p(k)$ and $p(k+1)p(k)$.

For binary digits, $\lambda^{17}<8<\lambda^{18}<9<\lambda^{19}$ gives
$p(8)=18$ and $p(9)p(8)=19\cdot18=342$. For $R=2,3,4,\ldots,7$ the
thresholds are respectively $4,3,2,\ldots,2$, with $p(4)=12$, $p(3)=10$,
and $p(2)=6$. When $R=7$, $k=2$ and strict growth of $U_j$ already gives
distinctness at mass one. All the multiplicity conclusions in this case
use only the $d$ steps between the sampled states.

## 4. Counting the multisets in ties

Fix a tie at mass $k$ or $k+1$. After cancellation, $k\le s\le k+1\le9$.
Consider the $s$ positive and $s$ negative copies of monomials in $F$.
There are no opposite signs at the same index. We first show that every
nonempty selection from these signed copies has nonzero value at $\lambda$.

Suppose a selection vanishes. It must occupy at least two indices. At its
lowest index $a$ the coefficient is divisible by nine, by the reduction
modulo nine in Section 2. Up to reversing
signs it must be $+9$. This uses the whole positive side of the row, and in
particular $s=9$. At the highest index the coefficient is divisible by eight,
by clearing denominators and reducing modulo eight. There are therefore at
least eight negative terms. Each is at an index greater than $a$ and has
magnitude at least $\lambda^{a+1}$. Since $9\lambda^a=8\lambda^{a+1}$,
the selection must consist of $9X^a-8X^{a+1}$. The remaining copy in the
row is $-X^t$ for some $t$. Its evaluation on the states would force

$$
M_t=9M_a-8M_{a+1}=e_a\le R .
$$

This contradicts $M_t\ge M_0\ge R+1$. It proves the assertion about every
selection, including the whole row.

We now bound the largest differing index $v$ independently of $d$ and
$M_0$. At a tie, Section 2 at $i=0$ gives $|F(\lambda)|\le Rs/\xi\le Rs$.
Read the occupied indices downwards from $v$. If the group read so far ends
at $j$, put $w=v-j$. Dividing its geometric sum by $\lambda^j$ and
multiplying by $8^w$ gives a nonzero integer, so the sum has magnitude at
least $\lambda^j8^{-w}$. If $h<j$ is the next occupied index, all the unread
terms together have magnitude at most $2s\lambda^h$. Consequently

$$
\lambda^j8^{-w}\le Rs+2s\lambda^h
\le (R+2)s\lambda^h\le81\lambda^h .
$$

Since $\lambda^{38}>81$ and $\lambda^{18}>8$, the gap satisfies
$j-h<38+18w$. Including $h$ increases the width to less than $38+19w$.
At the last index $j$, the whole row gives $\lambda^j8^{-w}\le Rs\le63$,
so $v=j+w<38+19w$ there as well.

Define $W_0=0$ and $W_{r+1}=38+19W_r$. At most $2s-1\le17$ indices are
added to the first group. Including the last bound on $v$ gives
$v<J=W_{18}$ for every such tie. This argument uses only the sampled
states once the lower bound $s\ge k$ is known.

At mass $k$ every entry of any tied multiset has index at most $J$. There
are at most $\binom{J+k}{k}$ such multisets. At mass $k+1$ at least $k$
entries differ from a partner and are in that same range. Choose $k$ of
them and one further index anywhere from $0$ to $d$. This bounds the number
of tied multisets by $(d+1)\binom{J+k}{k}$. A sum with $b\ge2$
representations loses $b-1$ of the $b$ multisets counted this way. The
same bounds therefore apply to the loss of distinct sums. They are uniform
over starts and over $1\le R\le7$, since $J$ is absolute and $k\le8$.
This completes (b), (c) and (d), including the shorter hypothesis for $R=7$.

## 5. The ceiling for the pairwise comparisons

Put $n=d+1$ and $A(\mu)=\sum_{j=0}^d\mu_j\lambda^j$. On a binary follower,
Section 2 gives $|S(\mu)-S(\nu)-\xi(A(\mu)-A(\nu))|\le s$, where
$S(\mu)=\sum_j\mu_j M_j$. Since $\xi\ge1$, a difference
$|A(\mu)-A(\nu)|>s$ certifies distinct sums. The unit-scale packing result
also certifies distinctness when $1\le s\le7$.

Take any family $\mathcal C$ of mass-$K$ index multisets for which every
distinct pair satisfies $|A(\mu)-A(\nu)|>s$ or $s\le s_0$, with a fixed
nonnegative integer $s_0$. All the $A(\mu)$ lie in $[K,K\lambda^d]$.
That interval meets at most $K\lambda^d+2$ half-open unit intervals with
integer endpoints. Two different members in one interval differ by less
than one in $A$, and have $s\ge1$. They must therefore have $s\le s_0$.

Fix one member of an occupied interval. At distance $s$, choose $s$ of its
$K$ copies to remove, in at most $\binom Ks$ ways, and a multiset of $s$ new
indices, in $\binom{n+s-1}{s}$ ways. Summing from $s=0$ to $\min(K,s_0)$
and multiplying by the number of intervals gives

$$
|\mathcal C|
\le (K\lambda^d+2)(s_0+1)\,[K(n+s_0)]^{s_0}.
$$

For $K=\lceil\kappa d\rceil$ with fixed $\kappa>0$ and fixed $s_0$, this
has exponential rate at most $\log_2\lambda$. The bound counts every
member even if pairs at distances eight and nine are left undecided.
For a family with $|\mathcal C|\ge2^{cd}$ the finite inequality reads

$$
s_0\log_2[K(n+s_0)]
\ge(c-\log_2\lambda)d-\log_2[(K+2\lambda^{-d})(s_0+1)] .
$$

Finally $M_0\le M_j\le M_0\lambda^d$ for $0\le j\le d$. Thus all the
integer sums of mass $K$ take at most $1+K M_0(\lambda^d-1)$ distinct
values. For $K=o(d)$ even the total number of representations has
$\log\binom{d+K}{K}=o(d)$, since $\binom{d+K}{K}\le(e(d+K)/K)^K$
by $\log(K!)\ge\int_1^K\log x\,dx$. At linear mass, a lower bound
of $2^{cd}$ sums for $c>\log_2\lambda$ and arbitrarily large $d$ on
each infinite binary follower would contradict the interval bound for
its fixed $M_0$. The ceiling above controls the exponential rate of the
specified families. At the critical rate the polynomial factors still
matter. This proves (e).
