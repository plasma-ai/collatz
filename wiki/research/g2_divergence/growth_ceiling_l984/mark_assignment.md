---
name: research/g2_divergence/growth_ceiling_l984/mark_assignment
title: Assigning marks to binary digits, a matching form of the linear floor, and why it is closed
desc: |
  A closed route to the linear floor of the even steps. Each height of
  a band of even counts puts a mark on one binary prefix of n, and the
  route asked for an assignment of the marks to the binary digits of n
  with bounded load. The assignment at density delta is equivalent to
  the floor at that density; at every clock it lies between the floor
  at 1/50 and that floor with a statement (P) on the marks below the
  top digit; and (P) is false, by an integer of 60 bits with ten marks
  on nine digits. The page derives the equivalences, checks the two
  counterexamples by program, and reports the rest as read. It proves
  nothing about an orbit.
tags: []
sources: []
created: 2026-12-03T08:40:04Z
updated: 2026-12-04T05:14:11Z
---

# Assigning marks to binary digits, a matching form of the linear floor, and why it is closed

[[research/g2_divergence/growth_ceiling_l984/_index|..]]

***

**This page records a route that is closed. It proves nothing about
an orbit.** The route tried to prove the linear floor by counting: an
integer with few even steps would carry more marks than it has binary
digits to hold them. What it comes to is the floor itself under
another name, together with a statement about the marks that carries
no floor and is false as it was posed.

Throughout $T$ is the shortcut map, $E_t(x)$ counts the even terms
among $x,T(x),\dots,T^{t-1}(x)$, and $b(n)$ is the bit length. As on
the card of
[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|L13553]],
LF$(c)$ says that there is $B$ with $E_t(n)\ge ct-B(1+b(n))$ for
every $n\ge1$ and $t\ge0$, and $c^*$ is the supremum of the $c\ge0$
for which LF$(c)$ holds; the linear floor is $c^*>0$, and it is open.

## The route

**Rows.** Fix $n\ge2$ with $b=b(n)$ bits and a clock $t\ge1$. The
rows are the binary prefixes $x_i=\lfloor n/2^i\rfloor$,
$0\le i\le b-1$; so $x_{b-1}=1$. Row $i$ is the orbit of $x_i$, with
its term $T^{q-i}(x_i)$ at the column $q\ge i$. Put
$\psi_i=E_t(x_i)$.

**Bands and heights.** A band is a pair of integers
$lo<hi\le\lfloor t/2\rfloor$ with $\psi_0\le lo$. A height is an
integer $h$ with $lo<h\le hi$. The full band has $lo=\psi_0$ and
$hi=\lfloor t/2\rfloor$.

**The row of a height.** $i(h)$ is the largest $i$ with $\psi_i<h$.

**The mark of a height.** Let $i$ be a row with $x_i$ odd and
$m=x_{i+1}$, so that $T(x_i)=3m+2$. For $0\le j\le t-1$ put

$$
H_i(j)=E_j(3m+2)+E_{t-1-j}\bigl(T^j(m)\bigr):
$$

the even terms met by following row $i$ for $j$ steps after its
first and then row $i+1$ from its term $j$ to its term $t-2$. The
height $h$ with $i(h)=i$ has a **mark** at the column $p=i+1+j$,
where $j$ is the last index with $H_i(j)=h$ and $H_i(j+1)=h-1$, if
there is one.

**Neighbourhoods.** The neighbourhood $D$ of a mark at the column $p$
of row $i$ is the set of columns $q$ with $i<q\le\min(p,b-1)$ at
which row $i$ is odd. They are positions of binary digits of $n$. The
**uncut** neighbourhood is the same without the bound $b-1$. A mark is
**below the top** when $p\le b-1$; then the two agree.

**Hall's inequality with capacity $M$**, for $(n,t)$ and a band: for
every set $S$ of columns, the marks with $D\subseteq S$ number at
most $M|S|$. For $M=1$ it says that the marks can be assigned to
digits of their neighbourhoods, one mark to a digit.

**The assignment statement** $(A_\delta)$, for $0<\delta\le\tfrac14$:
there are $M$ and $D_0$ such that Hall's inequality with capacity $M$
holds in the band $(\lfloor\delta t\rfloor,\lfloor2\delta t\rfloor]$
for every $n$ and every $t>D_0\,b(n)$ with
$E_t(n)\le\lfloor\delta t\rfloor$. The route worked at
$\delta=\tfrac1{100}$.

**H$(\delta)$:** there is $D$ with $E_t(n)>\lfloor\delta t\rfloor$
for every $n\ge1$ and $t>D\,b(n)$.

## What the statement is

Everything in this section is derived here.

**1. Every height has a row, and a row misses at most one height.**
For a height $h$ the row $i=i(h)$ exists, $i\le b-2$, and $x_i$ is
odd. For $\psi_0\le lo<h$; $\psi_{b-1}=E_t(1)=\lfloor t/2\rfloor\ge h$;
and if $x_i=2x_{i+1}$ then
$\psi_i=1+E_{t-1}(x_{i+1})\ge\psi_{i+1}\ge h$. Next,
$H_i(t-1)=\psi_i<h$, $H_i(0)=E_{t-1}(x_{i+1})\ge\psi_{i+1}-1\ge h-1$,
and $H_i(j+1)-H_i(j)$ is 1 when $T^j(3m+2)$ is even and $T^j(m)$ is
odd, $-1$ when $T^j(3m+2)$ is odd and $T^j(m)$ is even, and 0
otherwise. So $H_i$ moves by steps of at most 1 from at least $h-1$
to below $h$, and the mark exists as soon as $H_i$ takes the value
$h$. That can fail only for $h=H_i(0)+1$. So the marks of a band
number at least

$$
(hi-lo)-(b-1).                                                      \tag{1}
$$

A mark's own column is odd on its row, because $H_i$ falls at $j$
only if $T^j(3m+2)=T^{j+1}(x_i)$ is odd; so the column of a mark is
in its uncut neighbourhood. Two marks of one row have different
columns.

**2. The assignment at density $\delta$ is H$(\delta)$.** If
H$(\delta)$ holds, $(A_\delta)$ holds with $D_0=D$: no pair $(n,t)$
is left. Conversely let $(A_\delta)$ hold with $M$ and $D_0$, and let
$t>D_0b$ and $E_t(n)\le\lfloor\delta t\rfloor$. Take $S$ to be all
the columns $1,\dots,b-1$. By (1),
$\delta t-b\le\lfloor2\delta t\rfloor-\lfloor\delta t\rfloor-(b-1)\le M(b-1)$,
so $t<(M+1)\,b/\delta$. Hence H$(\delta)$ holds with
$D=\max(D_0,(M+1)/\delta)$; for $n=1$,
$E_t(1)=\lfloor t/2\rfloor>\lfloor t/4\rfloor$ as soon as $t\ge2$.

**3. One threshold.** H$(\delta)$ with $D$ gives LF$(\delta)$ with
$B=\delta D$. LF$(c)$ with $c>\delta$ and $B$ gives H$(\delta)$ with
$D=2B/(c-\delta)$. So H$(\delta)$ holds for every $\delta<c^*$ and
fails for every $\delta>c^*$, and

$$
(A_\delta)\text{ holds for some }\delta>0\iff c^*>0 .
$$

At the route's own density, $(A_{1/100})$ says that $c^*>\tfrac1{100}$,
or that $c^*=\tfrac1{100}$ and H$(\tfrac1{100})$ holds. The route
needed "the floor with some constant gives H$(\tfrac1{100})$". That
is not a consequence of the floor. It is the statement that $c^*$ is
not in $(0,\tfrac1{100})$.

**4. Two maps where the threshold is small.** For $k\ge2$ and
$q=2^k-1$, let $x\mapsto x/2$ at even $x$ and $(x+q)/2$ at odd $x$,
on the positive integers prime to $q$. Then
$E_t(x)\ge\lfloor(t-b(x))/k\rfloor$ for every such $x$ and $t$, and
the start $q-1$ has exactly $t/k$ even steps at $t=k,2k,\dots$: the
floor holds at the rate $\tfrac1k$ and at no larger rate. For
$x'-q\le(x-q)/2$, so after $b(x)$ steps the orbit is in $[1,q-1]$,
where the map is division by 2 modulo $q$, of period dividing $k$,
and an odd $x<q$ has $(x+q)/2>x$, so every period holds an even
term; and the orbit of $q-1$ is $2^k-1-2^j$, $j=0,k-1,k-2,\dots,1$,
with one even term. The restriction to integers prime to $q$ is
needed: $q$ itself is fixed, with no even step.

For $k\ge2$ and $q=3^k-2^{k+1}$, let $x\mapsto x/2$ at even $x$ and
$(3x-q)/2$ at odd $x$. The start $3^k-2^k$ is prime to $q$ and lies
on a cycle of length $k+1$ with one even step: with $u=x-q$ an odd
step is $u\mapsto3u/2$, and from $u=2^k$ the terms $q+3^j2^{k-j}$ are
odd for $j<k$ and $q+3^k=2(3^k-2^k)$ halves to the start. So for
this map H$(\delta)$ fails for every $\delta>\tfrac1{k+1}$, whether
or not a floor holds at a smaller rate.

In the first map with $k>100$ the floor holds and H$(\tfrac1{100})$
fails. An argument that passed from the floor to H$(\tfrac1{100})$
would have to use the constant 1 and the multiplier 3 of $T$.

**5. At every clock, the assignment on one family of integers is the
floor at the upper density of the band.** Let $x\ge1$, $t\ge1$ and
$n=(x+1)2^t-1$: the digits of $x$ followed by $t$ ones. Then
$b(n)=b(x)+t$, the first $t$ steps of $n$ are odd, so $E_t(n)=0$,
and the rows $i\ge t$ are the prefixes of $x$. Take the cut
$S=(t,b-1]$. Every mark on a row $i\ge t$ has $D\subseteq S$. A
height has its row at $i\ge t$ exactly when it is above
$R^*=\min_{r\ge t}\psi_r$, the least of $E_t$ over the prefixes of
$x$. So, as in step 1, Hall's inequality with capacity $M$ on this
cut gives

$$
hi-\max(lo,R^*)\le(M+1)\,(b(x)-1).
$$

In the band $(\lfloor t/100\rfloor,\lfloor t/50\rfloor]$ and for
$t>100(M+1)b(x)+100$ the left side with $lo$ is too large, so
$E_t(x)\ge R^*\ge\lfloor t/50\rfloor-(M+1)(b(x)-1)$. This is
LF$(\tfrac1{50})$, with $B=2(M+1)$.

So Hall's inequality with one capacity for every $n$ and every clock,
with no condition $t>D_0b(n)$, implies LF$(\tfrac1{50})$, and that
implies H$(\tfrac1{100})$ and $(A_{1/100})$. No converse is
available: H$(\tfrac1{100})$ is a statement at the density
$\tfrac1{100}$ and LF$(\tfrac1{50})$ one at $\tfrac1{50}$. On these
integers $t<b(n)$: the condition $t>D_0b(n)$ is not where the content
of the inequality is.

**6. A bound on the number of marks is a floor.** If the marks of
every $(n,t)$ with $E_t(n)\le\lfloor t/100\rfloor$, in the band
$(\lfloor t/100\rfloor,\lfloor t/50\rfloor]$, number at most $F(b(n))$
for some function $F$, then by (1)
$E_t(n)>\lfloor t/100\rfloor$ for every $t>100\,(F(b(n))+b(n))$:
every start has even steps of lower density at least $\tfrac1{100}$,
which contains
[[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984]].

## The split, and the statement (P)

This section is read from the working texts and not derived here;
"Standing" says what a second session derived again.

- **(P).** Every family $F$ of marks below the top, of every $(n,t)$
  and every band, has $|F|\le|S(F)|$, where $S(F)$ is the union of
  its neighbourhoods.
- **The split.** Suppose H$(\tfrac1{50})$ holds with the constant
  $D$, and (P) holds. Then Hall's inequality holds with capacity
  $1+2\max(1,0.08D)$ in the band
  $(\lfloor t/100\rfloor,\lfloor t/50\rfloor]$ for every $(n,t)$ with
  $E_t(n)\le\lfloor t/100\rfloor$, at every clock. The marks above
  the top are paid by floors for the prefixes of $n$, and only the
  marks below the top need (P). The text states the same with any
  capacity $M_1$ for the marks below the top in the place of 1.
- **(P) has no cutoff.** For $n'=n+2^{b+t}$ the marks of $(n',t)$ are
  those of $(n,t)$, all below the top, with the uncut neighbourhoods
  of $n$. So (P) for all integers is Hall's inequality with capacity
  1 for all marks and uncut neighbourhoods.
- **What the texts prove of (P):** one row; rows that are consecutive
  integers; and, with capacity 2, families whose skipped rows gain
  nothing later, in a sense that the text makes exact.
- **The search that found no failure:** every $n<2^{20}$ at the
  clocks $b,b+\lfloor b/4\rfloor,\dots,4b$ in the full band,
  6,199,454 pairs with marks, and 8,677 pairs from structured
  integers of 96 and 300 bits.
- **Narrower rules of payment fail (data, not rerun).** An earlier
  outside work on the same assignment tried five rules that pay a
  mark from fewer digits than its neighbourhood, among them its own
  column and its four most recent digits; each fails on an explicit
  integer of 270 to 3199 bits on which the neighbourhoods themselves
  take one mark to a digit. On its table of 13,588,193 pairs
  $(n,t)$, in the band of the route at $\delta=\tfrac1{100}$, the
  largest ratio of a family of marks to the union of its
  neighbourhoods is $13/41$, and a second reader of that work found
  $18/55$ at one integer of 2108 bits.

## (P) is false

**Checked here by program.** Take

$$
n=762345303179641433,\qquad t=53 .
$$

It has 60 bits, $\psi_0=16$, and the full band is $(16,26]$. Each of
the ten heights has a mark:

| Height | Row | Column of the mark | Neighbourhood |
|---|---:|---:|---|
| $17\le h\le23$ | 0 | $30-h$ | $\{2,3\}\cup\{7,\dots,30-h\}$ |
| 24 | 6 | 8 | $\{8\}$ |
| 25 | 9 | 13 | $\{11,13\}$ |
| 26 | 9 | 11 | $\{11\}$ |

Every column is at most 13, so the marks are below the top and the
neighbourhoods are uncut. Their union is $\{2,3,7,8,\dots,13\}$: ten
marks on nine digits. A largest assignment with one mark to a digit
places nine.

**Two rows are enough.** The integer $N$ of 601 bits with the
hexadecimal numeral

    186032a3398aba3de0d4c8f947f7c73d000262919363e2dfdb34e809e7c2c340
    f5ae305be11b429c3a7c409f755d486046b5cfbc68dc62f09ab4cedfe8c00228
    c0a5455555555555555553b

at the clock 532, in the full band $(160,266]$, has the 13 heights
170 to 182 on row 0 and the 48 heights 203 to 250 on row 5 with
neighbourhoods inside $\{1,3,4\}\cup\{7,\dots,60\}$, and that set is
their union: 61 marks on 57 digits.

**Capacity $r$ is enough for $r$ rows, so two rows need exactly
two.** By step 1 a mark's column is in its neighbourhood and the
marks of one row have different columns. Give each mark below the top
its own column: a family on $r$ rows loads no digit more than $r$
times.

So (P) fails at capacity 1. Whether the marks below the top satisfy
Hall's inequality with some fixed capacity is not known.

Both integers were found on 3 December 2026 in a working text written
with the outside model `gpt-6.2-astra`, and a second session of that
model reproduced them with a program of its own. The program of this
page is a third one, written from the definitions above.

**On both sides of the density $1-\log_32$ (report, not checked by
this page's program).** The same working text has a third integer, of
215 bits,

    v = 29187250736492370403732261482740607347693047067143524496872686169 .

At the clock 201 ten of its marks, at the heights 76 to 83, 89 and
90, have their neighbourhoods inside the nine digits
$\{2,3,7,8,\dots,13\}$. For $e=74$ and $e=75$ put
$v_e=(v+1)\,2^{201}-2^e$. The first $e$ terms of $v_e$ are even and
the next $201-e$ are odd, so $E_{201}(v_e)=e$. The rows of $v_e$ from
201 on are the rows of $v$, and both full bands hold the ten heights.
Since $3^{126}<2^{201}<3^{127}$, the densities $74/201$ and $75/201$
lie on the two sides of $1-\log_32$. So (P) fails at capacity 1 for
starts whose even steps are near that density, as it does for starts
with few even steps. The second session reproduced these statements
with its program, and found $10/9$ to be the largest ratio of a
family of marks to the union of its neighbourhoods on both starts.

The same text reports that two inequalities which the working texts
proposed as steps toward (P) are false: a bound for a sum over the
skipped rows by a multiple of the union, which fails on a family of
integers at the clock 6, and an estimate for two rows, which fails at
$n=2825$, $t=10$. Since (P) is false, nothing on this page rests on
either.

## Why the route is closed

- **At its own density it is the floor.** By steps 2 and 3,
  $(A_\delta)$ for some $\delta>0$ is $c^*>0$, and $(A_{1/100})$ is a
  statement about the value of $c^*$ that the floor does not give, as
  the two maps of step 4 show.
- **At every clock it is the floor at $\tfrac1{50}$ and (P).** By
  step 5 and the split, Hall's inequality at every clock lies between
  LF$(\tfrac1{50})$ and H$(\tfrac1{50})$ with (P).
- **(P) carries no floor, and it is false.** It has no cutoff at
  $b(n)$, so it does not use that $n$ is an integer of $b$ bits, and
  uncut neighbourhoods are not limited by $b$. At capacity 1 it
  fails.
- **Nothing in the route is weaker than the floor and still gives
  one.** By step 6 a bound on the number of marks by the bit length
  is already more than L984.

## Standing

- **Derived here:** the six steps of "What the statement is", and the
  remark that $r$ rows need capacity at most $r$.
- **Checked here by program:** the two integers of "(P) is false";
  step 1 on every $n<2^{11}$ at three clocks; the count of step 5 on
  the integers $(x+1)2^t-1$ with $x<2^8$; and the two maps of step 4
  for $k\le7$ and $k\le10$.
- **Read once, not derived here:** the section "The split, and the
  statement (P)".
- **The sources.** The route, the equivalences and the split are from
  working texts of 3 December 2026 by sessions of Claude models. A
  second session derived again the equivalence of step 2, the
  threshold of step 3, the two maps of step 4, the split, and step 6;
  it corrected step 5 to the form given here; and it did not check
  the statement that (P) has no cutoff, the proved cases of (P) or
  the searches. No model of another family has read those texts. The
  two integers are from the text with `gpt-6.2-astra` named above.
  None of these is a filed review.

## What would reopen the route

A rule that pays the marks above the top digit from the digits below
it and is not a floor for the prefixes of $n$. The split says that
the marks above the top are paid by such floors, and no other rule is
known. A proof that the marks below the top satisfy Hall's inequality
with a fixed capacity would not reopen it: with the split it would
give Hall's inequality from H$(\tfrac1{50})$, which is a floor
already.
