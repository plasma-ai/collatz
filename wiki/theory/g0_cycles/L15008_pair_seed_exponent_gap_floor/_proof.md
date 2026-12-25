---
name: theory/g0_cycles/L15008_pair_seed_exponent_gap_floor/_proof
desc: |
  Read the cancelling exponent gap from the arc between the
  two phases. Arcs of four and eleven letters give the floor for
  sums, arcs of seven and eight letters the floor for differences.
tags: []
sources: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T08:49:58Z
---

# theory/g0_cycles/L15008_pair_seed_exponent_gap_floor/_proof

***

This proves the [card](_index.md). It uses the multiplicative
certificate and the period floor from the
[[theory/g0_cycles/L2392_dyadic_pair_conductor_obstruction/_proof|proof of L2392]].
The nonvanishing of (5) for the two words in Section 3 and for the
220 words in Section 5, the orbits in Section 5, and the counts in
Section 6 are exact finite computations in the
[evidence](evidence/_index.md).

## 1. Facts from L2392

Put $p=186793$ and $q_0=13p$. The section "Multiplicative
certificate" of the proof of L2392 shows that $p$ is prime, that 2
has order 46698 modulo $p$, and that $3\equiv2^{6228}$ modulo $p$. It
then shows the following period floor.

**(F)** Let a positive rational cycle of $U$ have a reduced
denominator that divides $q_0$ and is divisible by $p$. Then its
period is at least 15, and at period 15 its exponent sum is 24.

The only hypotheses are positivity and the two conditions on the
denominator. No bound on the size of a phase enters: the proof uses
$y_i\ge1/q_0$, which holds for every positive rational with
denominator dividing $q_0$.

Since 2 has even order 46698, the element $2^{23349}$ has order two
in the field of $p$ elements, so
$$
 -1\equiv2^{23349}\pmod p.                                      \tag{1}
$$

## 2. When a pair seed loses the prime

First, $U$ keeps denominators. Let $x=n/q$ be positive in lowest
terms with $q$ odd and prime to 3. Then $U(x)=(3n+q)/(2^eq)$ with
$e=v_2(3n+q)$, and $\gcd(3n+q,q)=\gcd(3n,q)=1$. So $U(x)$ has reduced
denominator $q$. Here $q$ divides $q_0$, which is prime to 6. In
particular all phases of a source have one reduced denominator $q$.
Write $x_i=n_i/q$. Each $n_i$ is a unit modulo $p$, because $p$
divides $q$. As $q_0=13p$, the prime $p$ divides $q$ exactly once.

By (F) the exponent sum of a source is 24. Take $i\ne j$ and let the
arc from $i$ forward to $j$ have $r$ letters and exponent sum $s$.
Then $1\le r\le14$. Each letter is at least one on the arc and on its
complement, so
$$
 r\le s,\qquad 15-r\le24-s,\qquad\text{that is}\qquad
 r\le s\le r+9.                                                 \tag{2}
$$
The rows $2^{e_i}n_{i+1}=3n_i+q$ reduce modulo $p$ to
$2^{e_i}n_{i+1}\equiv3n_i$. Along the arc this gives
$2^sn_j\equiv3^rn_i$, hence
$$
 n_j/n_i\equiv2^{6228r-s}\pmod p.                              \tag{3}
$$

The seed $2^ux_i\pm2^vx_j$ equals $(2^un_i\pm2^vn_j)/q$. For the
difference it is not zero. Indeed $x_i\ne x_j$ settles $u=v$. For
$u\ne v$ remove the smaller power of two. One of $n_i,n_j$ then has
an even coefficient and the other has coefficient one up to sign.
Both $n_i,n_j$ are odd, since $n_i/q$ is a value of $U$. So the
remaining numerator is odd. Removing factors two and taking the
absolute value change no divisibility by $p$. Since $p$ divides $q$
exactly once, the seed loses $p$ exactly when $p$ divides
$2^un_i\pm2^vn_j$. By (1) and (3), and since 2 has order 46698, this
means
$$
\begin{aligned}
 \text{sum:}\quad & u-v\equiv6228r+23349-s,\\
 \text{difference:}\quad & u-v\equiv6228r-s
\end{aligned}
 \pmod{46698}.                                                  \tag{4}
$$

## 3. The least gaps

Let $A_r$ and $B_r$ be the representatives of $6228r+23349$ and
$6228r$ of least absolute value modulo 46698.

| $r$ | $A_r$ | $B_r$ |
| ---: | ---: | ---: |
| 1 | -17121 | 6228 |
| 2 | -10893 | 12456 |
| 3 | -4665 | 18684 |
| 4 | 1563 | -21786 |
| 5 | 7791 | -15558 |
| 6 | 14019 | -9330 |
| 7 | 20247 | -3102 |
| 8 | -20223 | 3126 |
| 9 | -13995 | 9354 |
| 10 | -7767 | 15582 |
| 11 | -1539 | 21810 |
| 12 | 4689 | -18660 |
| 13 | 10917 | -12432 |
| 14 | 17145 | -6204 |

By (2) the numbers $A_r-s$ and $B_r-s$ have absolute value at most
21799, attained at $B_4-13$ and $B_{11}-11$, which is below 23349.
The entry $B_{11}=21810$ does not exceed this, since $s\ge11$ at
$r=11$. So each is again the representative of least
absolute value of its class, and every $u-v$ in the class has at
least that absolute value.

**Sums.** For $r\ne4,11$ the table and (2) give $|A_r-s|\ge4668$,
with the least values $4665+3$ at $r=3$ and $4689-21$ at $r=12$. For
$r=4$ the value is $1563-s$ with $4\le s\le13$. For $r=11$ it is
$-(1539+s)$. The complementary arc from $j$ to $i$ then has four
letters and sum $s'=24-s$, and $1539+s=1563-s'$. So with $s$ the sum
of a cyclic block of four letters, the possible gaps below 4668 are
exactly the numbers $1563-s$, and every block occurs as an arc. The
least one is $1563-S$. This proves both assertions on sums in (a).

**Differences.** For $r\ne7,8$ the table and (2) give
$|B_r-s|\ge6218$, with equality for $6228-10$ at $r=1$ and
$6204+14$ at $r=14$. For $r=7$ the value is $-(3102+s)$ with
$7\le s\le16$. For $r=8$ it is $3126-s=3102+s'$, where $s'=24-s$ is
the sum of the complementary seven letters. So the least gap is
$3102+R$.

**Ranges.** Four letters leave eleven others, each at least one, so
$S\le24-11=13$. The fifteen cyclic sums of four letters add up to
$4\cdot24=96>15\cdot6$, so $S\ge7$. Seven letters are at least seven,
so $R\ge7$. The fifteen cyclic sums of seven letters add up to
$7\cdot24=168<15\cdot12$, so $R\le11$.

**The end values occur.** Let $w=(e_0,\ldots,e_{14})$ be a word of
positive integers with sum 24. Put
$$
 N(w)=\sum_{j=0}^{14}3^{14-j}2^{e_0+\cdots+e_{j-1}}.            \tag{5}
$$
Write $w'$ for the rotation $(e_1,\ldots,e_{14},e_0)$. Separating
the first term of $3N(w)$ gives
$3N(w)+2^{24}-3^{15}=2^{e_0}N(w')$. As $q_0=2^{24}-3^{15}$ and every
$N$ is odd, $x_0=N(w)/q_0$ runs through a positive cycle of $U$ with
exponents $w$. Its denominator divides $q_0$. If $w$ is not a
repetition of a shorter word, its primitive period is 15. So $w$
gives a source exactly when it is primitive and $p$ does not divide
$N(w)$. Conversely the closed cycle equation shows that every source
arises from its word in this way.

The word $(1^{12},2,3,7)$ has $S=1+2+3+7=13$ and $R=7$. The word
$(1,2,1,2,1,2,2,1,2,1,2,2,1,2,2)$ has $S=7$ and $R=11$. Neither is a
repetition. Modulo $p$ the values (5) are 72342 and 56572, which are
not zero. This completes (a).

## 4. Chains of seeds

Take a source and one of the seeds allowed in (b). Its gap is below
$1550\le1563-S$ for a sum or below $3109\le3102+R$ for a difference.
By (a) the seed keeps $p$. It is positive, and its reduced
denominator divides $q$ and hence $q_0$. By Section 2 every point of
its $U$-orbit has the same reduced denominator. If the orbit enters a
cycle of primitive period at most 15, then (F) applies to that cycle
and makes its period exactly 15. So the cycle is a source. Induction
over the steps of the chain proves (b). The height of the seed, the
length of the transient and the maxima of the cycles are never used.

**Height.** Let a sum seed have gap $h>0$. After the common power of
two is removed, it is $z=2^hx_a+x_b$ for two phases, with odd
numerator. As $x_a\ge1/q_0$, it follows that $z>2^h/q_0$. So a sum
seed that is at most $2^{1550}/q_0$ has gap below 1550 and keeps $p$.

## 5. Gap exactly 1550

By Section 3 a sum seed of gap 1550 that loses $p$ joins two phases
where the arc of four letters has $1563-s=1550$, so $s=13$. Let the
arc run from $x_a$ to $x_b$. By (4) with $r=4$ the exponent of $x_a$
exceeds that of $x_b$ by 1550. So the seed is
$\mathrm{oddpart}(2^{1550}x_a+x_b)$. The case $r=11$ is the same pair
with $i$ and $j$ exchanged. The other eleven letters, read from
$x_b$, have sum $24-13=11$ and are all one. Number the phases with
$x_b=x_0$. Then the word is $(1^{11},a,b,c,d)$ with $a+b+c+d=13$, and
$x_a=x_{11}$.

There are $\binom{12}{3}=220$ such words. None is a repetition: a
shorter period would divide 15 and be at most five, and eleven
consecutive ones would then make every letter one. The evidence
evaluates (5) for all 220 and finds $N(w)$ nonzero modulo $p$. So all
are sources. Conversely (4) shows that the seed loses $p$ on each.

To follow the orbits, multiply by $q_0$. The seed becomes the
positive integer $2^{1550}N_{11}+N_0$, where $N_i=q_0x_i$, and $U$
becomes $N\mapsto\mathrm{oddpart}(3N+q_0)$. The evidence follows each
of the 220 integers to its first repeated state, with exact integers
and no cap reached. A cycle of a map is determined by its maximum.
The cycles entered are the following, in the original scale.

| Primitive period | Maximum | Words |
| ---: | ---: | ---: |
| 1 | $1$ | 24 |
| 1 | $1/13$ | 103 |
| 5 | $557/13$ | 1 |
| 5 | $653/13$ | 2 |
| 5 | $665/13$ | 3 |
| 5 | $761/13$ | 12 |
| 5 | $797/13$ | 3 |
| 5 | $905/13$ | 10 |
| 5 | $1121/13$ | 9 |
| 15 | $1853/13$ | 53 |

The period-five rows add up to 40, and $24+103+40+53=220$. This is
(c). A word may appear more than once up to rotation: with $m$ ones
in a row, $m\ge11$, it has $m-10$ numberings, one for each seed.

For (d) take $(1^{12},2,3,7)$ with $x_0$ at the start of the word. It
has $m=12$, so two seeds of gap 1550 lose $p$, namely
$2^{1550}x_{11}+x_0$ and $2^{1550}x_{12}+x_1$. The arc of four
letters from $x_{13}$ to $x_2$ has sum $3+7+1+1=12$, and the one from
$x_{14}$ to $x_3$ has sum $7+1+1+1=10$. So
$2^{1551}x_{13}+x_2$ and $2^{1553}x_{14}+x_3$ lose $p$ by (4). The
evidence follows all four seeds. The first two enter the period-15
cycle with maximum $346127429/q_0=1853/13$. The third enters a cycle
of primitive period 5 with maximum $142149473/q_0=761/13$. The fourth
enters $186793/q_0=1/13$.

## 6. All sources by least gap

By Section 3 the sources are the primitive words of length 15 and sum
24 with $N(w)$ nonzero modulo $p$, up to rotation. The evidence lists
all $\binom{23}{14}=817190$ words. There are 54477 primitive ones up
to rotation, and 54476 of them are sources. The remaining word is
$(1,1,1,3,1,1,1,1,1,2,1,2,1,2,5)$, whose cycle is the period-15 cycle
of maximum $1853/13$ in Section 5. For every source the evidence
finds both least gaps from the discrete logarithms of the fifteen
numerators, without using arcs, and they agree with $1563-S$ and
$3102+R$. The least gap for sums is distributed as follows.

| Gap | 1550 | 1551 | 1552 | 1553 | 1554 | 1555 | 1556 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Sources | 165 | 1230 | 4689 | 11751 | 20384 | 15306 | 951 |

The least gap for differences is distributed as follows.

| Gap | 3109 | 3110 | 3111 | 3112 | 3113 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Sources | 6435 | 18017 | 21879 | 8127 | 18 |

These counts are not used in (a) to (d).
