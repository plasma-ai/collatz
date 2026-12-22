---
name: theory/models_computation/source_elimination/L14111_largest_ancestor_at_first_contact/_proof
desc: |
  Project inverse words to a negative dyadic rational.
  Count all longer alternatives after the last prescribed trit.
tags: []
sources: []
created: 2026-12-19T04:50:01Z
updated: 2026-12-19T04:53:17Z
---

# theory/models_computation/source_elimination/L14111_largest_ancestor_at_first_contact/_proof

[[theory/models_computation/source_elimination/L14111_largest_ancestor_at_first_contact/_index|..]]

***

## 1. Two exclusions at one terminal

Take a large integer $B$, $Y=2^B$, $H=\lfloor B/2\rfloor$.
Take integers $u\to\infty$ with $B\ge1000u$.
Put $k=4u$, $M=k+1$. Sample odd $y\in[Y,2Y)$ with
$3^M\mid P+1$ for $P=2^u y$. This is one progression
of step $2\cdot3^M$. Write
$$
 w=(P-2)/3,\quad x_*+1=2^k(P+1)/3^M,\quad
 L=2^{u/10}(x_*+1),\quad r_0=\lceil9u/10\rceil .
$$
From $x_*$ there are $k$ odd steps to $w$ since
$x_*+1=2^k(w+1)/3^k$. From $w$ the word $010^{u-2}$ reaches
$y$, with one denoting an odd departure.

Call an arrival at $y$ special if it ends in at least $u-2$
halvings. We show that for a fraction $1-o(1)$ of the sample

1. every arrival from below $L$ is special,
2. every arrival from below $y$ ending in at least $r_0$
   halvings is special.

In the two tests let $(F,r)$ be respectively $(L,0)$ and
$(y,r_0)$. Restart a violation at the last site below $F$.
In test one the remaining length exceeds $u$ since
$y/L\asymp 2^{(4\log_2 3-5.1)u}$ and
$T^i(x)+1\le(3/2)^i(x+1)$. In test two the final $r_0$
halvings survive the restart, and
$(3/2)^{u-r_0}(y+1)<2^{r_0}y$ gives the same length bound.
Thus the violation persists. All sites after restart through
arrival are at least $F\ge2^{-3u}Y$.

For lengths over $H$ use the counting argument of
[[theory/g2_divergence/L13878_first_contact_after_a_rise/_index|L13878]].
Call $v\le2Y$ exceptional if $T^H v\ge2^{-3u}Y$.
Writing $J$ for its odd count, we have
$T^H v\le3^J(2^{-H}v+1)$ by expanding the word.
Thus $J>.61H$ since $(1-.61\log_2 3)H>3u+2$.
Each parity word is one class modulo $2^H$ by lifting
one bit at a time. Binary entropy at $.61$ is below $.97$,
so there are $O(Y2^{-.03H})$ exceptional sites.

Choose one long violation per affected $y$. Each restart
is exceptional. For each restart follow the longest chosen
path from it. Assigned targets at least $H$ steps before its
end are themselves exceptional. The final $H$ positions cost
at most $H$ more targets per restart, even with repeats.
The fraction lost is $O((H+1)3^M2^{-.03H})=o(1)$.

## 2. The last prescribed trit

Consider shorter violations, of length at most $H$. The restart
is at least $F/2$, so the multiplicative correction from the
odd steps is at most $\exp(O(H/F))=1+o(1)$. Thus the pure
multiplier, three to the odd count divided by two to the
duration, must exceed $D$, respectively
$$
             W/2^{1+u/10}\quad\text{or}\quad 1/2,
              \qquad W=3^M/2^{k+u}.
$$
Indeed $y/L=2^{-u/10}WP/(P+1)$.

Read inverse steps from $y$. Apply the same affine choices to
$-2^{-u}$, with magnitude $A$ changing by $2A$ or
$(2A+1)/3$. After $h$ steps with $j$ odd inversions the actual
ancestor plus $A$ equals $2^{h-u}(P+1)/3^j$. Thus $A$ is a
positive integer whenever $h\ge u$ and $j\le M$.

At $h=u$, let $b$ count odd inversions. The first $r$ inverse
steps were doublings. Thus
$$
     A=(1+C)/3^b,\qquad 0\le C\le 2^{u-r-b}(3^b-2^b),
$$
where $C$ is the forward additive numerator of the remaining
$u-r$ steps. Its maximum places all ones last, since the
$i$th one at position $p_i$ counted from position zero
contributes $2^{p_i}3^{b-i}$ for $1\le i\le b$.
In particular $A\le2^{u-r-b}$. Equality $A=1$ gives either
the all-even suffix or $010^{u-2}$. Indeed if $b>0$ then
$C=3^b-1$ is even, forcing the first bit zero. Hence
$C\ge2(3^b-2^b)$, impossible for $b\ge2$, and for $b=1$
the one is at position one. Both suffixes are special.

Consequently $A>1$. While $j\le M$ it stays above one.
An odd inverse requires $A\equiv1\bmod3$, hence $A\ge4$,
and multiplies it by at most $3/4$. For $h\ge u$, $j\le M$,
$$
 1<A\le2^{h-j-r}(3/4)^{j-b}\le 2^h3^{-j}E_r,\qquad
 E_r=2^{-r}(3/2)^{u-r}(9/8)^{M-u+r}.
$$
In both tests $E_r/D$ decays exponentially. Indeed
$E_0/W=(3/8)(27/32)^u$, and
$E_{r_0}\ll(2^{-.9}(3/2)^{.1}(9/8)^{3.9})^u$ with base
below one. Thus the full path must pass the $M$th odd inverse.

Stop there. Set $R=2^h/3^M$. For each $h$ and integer
$1<A\le RE_r$ there is just one possible site
$$
                   2^{h-u}(P+1)/3^M-A .
$$
It advances by $2^{h+1}$ through the sample. We can count
on the entire progression, ignoring how the site was reached.

The remaining inverse word must cross multiplier $DR>1$.
Stop at first crossing as in
[[theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences/_index|L14035]].
Each word of length $l$ with $i$ odd steps requires one
residue of the site modulo $3^i$ by the affine formula.
This costs a fraction at most $2\cdot3^{-i}$ since
$3^H=o(Y/3^M)$. At crossing
$$
                  3^{-i}\le (DR)^{-2}3^i/4^l .
$$
The last factor is the word probability with odd bias $3/4$.
The stopping words are prefix free, so their probabilities
sum to at most one. Sum over $A$ and the doubling sequence of
$R>1/E_r$ to get $O((E_r/D)^2)=o(1)$. This proves both
exclusions with no visitor deadline.

## 3. Selecting the first contact

Fix $C>\max(1000,4\log_2(3)/\eta)$, put
$B=\lfloor\log_2 X\rfloor-1$, and take the largest
$u=2\cdot3^{d-1}\le B/C$. Then $u>B/(3C)$. For each
successful $y$, $3^d\mid y+1$ since $2^u\equiv1\bmod3^d$.
So $d$ odd inversions give a nonspecial arrival.

Take the least original $n$ with a nonspecial arrival. Then
$$
            L\le n\le(2/3)^d(y+1)-1<y .
$$
It is odd since removing an initial halving would give a
smaller nonspecial start. The final halving run has length
$r<r_0$ by test two. Immediately after the preceding odd step
we have $z=2^r y$ at a date $t\ge d$ by the growth bound.
Any smaller visitor at any earlier date could follow the
original through this odd step to give a nonspecial arrival
at $y$, contrary to minimality.

But $x_*$ visits $z$. Every smaller visitor to $z$ must give
a special arrival upon appending $r$ halvings. Thus it ends
with at least $u-2-r$ halvings and takes more steps than that
since $z>n$. Take $\delta=1/(40C)$. Then $u-2-r\ge c$ for
large $X$, and $x_*<2^{-u/10}n<n/X^\delta$.
This is first contact and $d=\log_3\log_2 X+O_\eta(1)$.
Distinct $y$ give distinct originals since $n$ determines
its first contact site and the odd part of that site is $y$.
There are $\gg Y/3^M\gg X^{1-4\log_2(3)/C}$ such targets.

## 4. Retaining the largest

Write $Z_i=2^i z$. It is the unique largest ancestor at
depth $i$ since every inverse other than doubling is strictly
smaller. Suppose $Z_c$ survives, hence all $Z_i$ survive.
At depth $i$ select the residue classes whose members $v$
satisfy $2^{c-i}v\equiv Z_c\bmod 2^a3^b$.

At most $s$ generated states lie in the selected classes,
and all survive. This holds at $c$ since the largest survives.
Induct backwards. Each retained selected state doubles into
a distinct generated selected state at the next depth, so
at most $s$ were retained. A deletion in a selected class
would either delete $Z_i$ or retain $s$ states besides $Z_i$.
Both are impossible. This also works with no trimming before $c$.

Through depth $c-a$ selection just means $v\equiv Z_i\bmod3^b$.
Set $b'=\max(1,b)$, $D'=2\cdot3^{b'}$. In any full block of
$D'$ steps from a selected unit $v$ prime to three, choose
$0\le l<D'$ with $q=2^l v$ satisfying $4q+1\equiv0\bmod3^{b'+1}$.
This uses the order of two, from $v_3(4^m-1)=1+v_3(m)$.
After these doublings both $2q$ and $(2q-1)/3$ are legal,
prime to three and congruent modulo $3^{b'}$. Pad to the
block length by doubling. Every chosen state stays selected.
The outputs are distinct by forward determinism. Starting
at $z$, each full block thus doubles the population, proving
the width bound.
