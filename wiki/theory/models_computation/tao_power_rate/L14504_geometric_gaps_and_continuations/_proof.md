---
name: theory/models_computation/tao_power_rate/L14504_geometric_gaps_and_continuations/_proof
desc: |
  Encode the binary carries in blocks chosen by their valuations.
  Estimate the record length by reading in both directions. Sum
  over the frequencies and pass from fixed totals to geometric gaps.
tags: []
sources:
  - "H. P. Schlickewei, On products of special linear forms with algebraic coefficients, Acta Arith. 31 (1976), p. 395, Theorem 4.1, (4.1), rational case"
  - "M. Rees, Push-forward of geometric distributions under Collatz iteration: Part 1, arXiv:2404.12279v2 (2024), Conjectures 1 and 4.1 (questions)"
  - "u/lyapunov_weaver, Binary entropy, character decay and weighted resonances for geometric Collatz words, rStation paper 30 v2, equations (8) and (9), Theorems 3 and 6 (identity and comparison)"
created: 2026-12-23T18:09:41Z
updated: 2026-12-23T18:09:41Z
---

# theory/models_computation/tao_power_rate/L14504_geometric_gaps_and_continuations/_proof

***

For [[theory/models_computation/tao_power_rate/L14504_geometric_gaps_and_continuations/_index|L14504]]
we first sum the Fourier errors over all profiles. Take
$e_j=T^jx\bmod 2$ and write $e(t)=\exp(2\pi\mathrm i t)$.

## 1. The progression and the exchanges

The first $m$ bits $e_j$ specify one index modulo $2^m$.
Inductively, changing the index by $2^j$ preserves the first
$j$ bits and adds $3^{K+J_j}$ at time $j$, so toggles the next
bit. The identity used here follows by iteration,
$$
 2^m T^m x=3^{J_m}(x_0+3^K u)+\sum_{j<m}e_j2^j3^{J_m-J_{j+1}} .
$$
Put $N=m+\ell$. For a prescribed endpoint $a\bmod 2^\ell$
put, modulo $2^N$,
$$
 F_a=-3^{-K}x_0-\sum_{j<m}e_j2^j3^{-K-J_{j+1}}+2^m3^{-K-J_m}a.
$$
This index reduces to $u$ modulo $2^m$. The two tests on $T^m x$
and $u$ hold precisely when $F_a/2^N$ modulo one belongs to
$2^{-\ell}I$. Changing $a$ translates the arc by an amount
fixed by the profile. For $h\ne0$ put
$$
 L_h=\sum_{\pi}\left|\mathbb E[{\bf1}_{\mathcal A,\Pi=\pi}
                                             e(hF_0/2^N)]\right|.
$$

Hereafter $0\le\ell\le m$. Set
$$
 \rho_j=K+J_j+1,\qquad
 \mu_j=2^{j-N}[h3^{-\rho_j}]^\pm_{2^{N-j}},\qquad
 z_j=3^{\rho_j}\mu_j-h2^{j-N}.
$$
The signed representative lies in $[-2^{N-j-1},2^{N-j-1})$.
Reduction modulo powers of two gives $z_j$ integral,
$$
 d_j=3^{e_j}\mu_{j+1}-2\mu_j\in\{0,\pm1,\pm2\},\qquad
 z_{j+1}=2z_j+d_j3^{\rho_j}.
$$
An exchange $10\leftrightarrow01$ starting at $j$ changes
$hF_0/2^N$ by $\pm\mu_j$ modulo one. Call the pair useful
if $|\mu_j|\ge u_*=4^{-r-2}$, mixed if its sum is one and safe
if $J_j,J_j+1\in B_{j+1}$.

Let $M$ be the free interval length. Starting at its left end
use $R\ge2$ successive windows of length
$w=\lfloor M/(2R)\rfloor$, counting only pairs wholly in one
window. Write $U(W)$ for the number useful in $W$, $M_W(h)$
for the number useful, safe and mixed. Given the profile, mixed
orders are independent with probabilities bounded below in terms
of $\kappa$, both $1/2$ at equal biases. Fix all other orders.
Each of the $M_W$ exchanges preserves the profile and all
prefix-count restrictions in $\mathcal A$, since only the
intermediate count changes. The residue and position tests
can both change. The phase is a sum of separate terms because
entering counts are fixed. For
order probability $p$ the squared modulus after averaging one
factor is $1-4p(1-p)\sin^2(\pi\mu_j)$. Thus for some
$0<\psi<1$ depending on $\kappa,r$, or on $r$ alone at equal
biases,
$$
             L_h\le\mathbb E[{\bf1}_{\mathcal A}\psi^{\sum_W M_W(h)}].
$$

The number $B(W)$ of nonzero $d_j$ satisfies
$B(W)\le 2r U(W)+O(r)$. Indeed for pair starts $s<t$ at most
$r$ apart, both nonuseful, $3^{J_t-J_s}\mu_t-2^{t-s}\mu_s$ is
an integer of modulus less than one. It vanishes. At an
intervening $i$, subtract $2^{i-s}3^{J_s-J_i}\mu_s$ from $\mu_i$.
The difference has denominator a power of three by forward
iteration and a power of two by backward iteration. It is an
integer of modulus less than one, so all corrections between
the two starts vanish. The end portions have length $O(r)$.

## 2. Recording a divisible sum

Read a window from its right endpoint $i$, using offset $s$
for position $i-1-s$. Write
$$
 A_t=\sum_{s<t}2^s d_{i-1-s}3^{\rho_{i-1-s}},\qquad
 z_i=2^t z_{i-t}+A_t.
$$
For $V\le\nu_2(z_i)$ we have $2^V\mid A_V$. Delete zero
terms and repeatedly delete any consecutive sublist with sum
zero. Fix a tie rule, taking the earliest start and then the
earliest end. The sum stays unchanged. The following encoding
uses only divisibility, coefficients in $\{0,\pm1,\pm2\}$ and
ranks decreasing by zero or one per offset, even after a common
shift of the ranks.

For retained offsets $s_1<\cdots<s_B$ set $s_0=-1,s_{B+1}=V$,
let $P_j$ be the partial sum before entry $j$, and set
$$
 q_j=\min(V,\nu_2(P_j)),\quad g_j=s_j-s_{j-1},\quad
 y_j=\min(g_j,q_j-s_j).
$$
Take $\nu_2(0)=\infty$. Divisibility gives $q_j\ge s_j$.
Record which endpoint is closer, $y_j$, the correction and an
end flag in $O(1+\log_2(1+y_j))$ bits, by giving the digit
length in unary. The letters through offset $s_{j-1}$ determine
the earlier rank differences, hence $q_j$ and the next offset
from the record.

For $j<j'\le B+1$ the difference $P_{j'}-P_j$ is nonzero.
Divide out $2^{s_j}$ and the common power of three. For
$L=s_{j'-1}-s_j$ the absolute value is at most
$2\sum_{a=0}^L2^a3^{L-a}\le6\cdot3^L$. Thus
$$
              \min(q_j,q_{j'})-s_j\le 3+2L .
$$
For dyadic $T\ge8$ split offsets $s_1,\ldots,s_{B+1}$ at
all gaps at least $T$. Each $y_j\ge T$ starts its own group
of width $S\ge T/4$, measuring width inclusively. Indeed,
use $V-s_j\ge T$ if the group reaches $V$. Otherwise apply the
last bound with $j'$ the next group start.

Split recursively at a largest gap to form a binary tree.
Every group above is a node. With largest internal gap $g$
(one at leaves) and parent split gap $G$ (infinite at the root),
a node can contribute only for $g<T\le\min(G,4S)$, hence on at
most $O(1)+\log_2(S/g)-\log_2^+(S/G)$ scales. Here
$\log_2^+ x=\log_2\max(1,x)$. Child widths satisfy
$S\le S_1+S_2+g$. Consequently
$\log_2(S/g)\le\log_2 3+\sum_i\log_2^+(S_i/g)$, and the child
terms cancel against the subtractions. The tree has $2B+1$
nodes, giving $O(1+B)$ bits in all.

At each boundary take $v=\nu_2(z_i)$ and
$D(v)=\max(1,\lfloor\log_2(1+v)/8\rfloor)$ for finite $v$.
Take $v+D(v)$ letters if they fit. Otherwise, or at infinite
$v$, finish with the remaining piece. In a complete block
record $v$, encode the first $v$ corrections as above and give
the last $D(v)$ literally. Each complete block has a nonzero
correction among the first $v+1$ by the recurrence. In a final
piece of length $l$, record $l,V=\min(v,l)$, encode up to $V$
and give the remaining $O(\log m)$ corrections literally.
For
$$
 C(W)=B(W)+\sum_{\rm complete}(1+\log_2(1+v))
$$
this takes $O(C(W)+\log m)$ bits. Thus $C(W)<t+1$ allows at
most $m^{O(1)}2^{a_1t}$ records for an absolute $a_1$.
The recorded corrections $\widetilde d$, zero at deletions,
preserve the sum for the entire window.

## 3. The probability of a short list

For large $X$, take $D=\lfloor(\log_2 X)/8\rfloor$, $d\ge0$,
a fixed rational $P$ with odd denominator and valuation $d$,
and fixed integral exponents $u_s$ with increments zero or $-1$.
Let $H$ equal a fixed integer minus the sum of $l\ge1$
independent allowed bits. The probability that
$$
       P\equiv 3^H\sum_{s<d+D}2^s b_s3^{u_s}\pmod{2^{d+D}}
$$
for any list $b_s\in\{0,\pm1,\pm2\}$ with at most
$\delta\log_2 X$ nonzero entries is
$$
             O\left(X^{1/32}(X^{-1/8}+(\kappa l)^{-1/2})\right)
$$
for some absolute $\delta>0$. Indeed the sum through length
$d$ is divisible by $2^d$, so the encoding gives at most
$2^{O(1+\delta\log_2 X)}$ values. The remaining lists number
at most $\sum_{i\le\delta\log_2 X}\binom Di4^i$. By the binomial
entropy bound the product is at most $X^{1/32}$ for sufficiently
small $\delta<1/64$. Each viable value, after removing $2^d$,
fixes $H$ modulo $Q=2^{D-2}$, the order of three modulo $2^D$
by repeated squaring. For any residue its probability is at most
$$
 Q^{-1}\sum_{a<Q}\exp(-c'\kappa l\|a/Q\|^2)
       \ll Q^{-1}+(\kappa l)^{-1/2}
$$
by Fourier inversion and the Bernoulli factor formula in part 1.
Here $a$ runs from zero and $\|\cdot\|$ is distance to an integer.

## 4. Two readings of the same letters

Fix any $0<\psi<1$. Sum $B,U,C,M_W(h)$ over any selected
windows, denoting these totals by $B,U,C,M'$. For a proposed
total $J_m=k$ we claim
$$
 \mathbb E[{\bf1}_{\mathcal A,J_m=k}2^{a_0 C}\psi^{M'}]
     \ll_{R,r,\psi}1,\qquad
 a_0\gg_{r,\psi}\frac{\kappa}{1+\ln(1/\kappa)}.
$$
This remains true with letters outside the selected windows
fixed.

Reading forwards, usefulness and safety are known on entering
a pair. A safe useful pair is mixed with probability at least
$\kappa$. At an unsafe pair the intermediate count test has
conditional chance at most $1-\kappa$. Keeping these tests only
at useful unsafe pairs gives
$$
     \mathbb E[{\bf1}_{\mathcal A}2^{\tau U}\psi^{2M'}]\le1
$$
for $\tau=c''\kappa$ with $c''>0$ so small that
$2^\tau(1-\kappa(1-\psi^2))\le1$.

Reading backwards use $\rho_i=K+k+1-\sum_{j=i}^{m-1}e_j$.
It agrees with the original rank on $J_m=k$. Do not condition
on that event. Negative ranks away from it give only odd
denominators. Indeed
$2^{N-i}z_i=3^{\rho_i}[h3^{-\rho_i}]^\pm_{2^{N-i}}-h$
is divisible by $2^{N-i}$, and the recurrence and integrality
of $d_j$ hold by reduction. Let $B_-,C_-$ be these totals. At
boundary $i$ the suffix determines $v$ and whether a complete
block fits before its letters are exposed.

If $B'$ counts the original nonzero corrections in a complete
block, then for large $v$,
$$
 \Pr(B'\le\delta\log_2(1+v)\mid\text{suffix})
            \ll\kappa^{-1/2}v^{-1/16}.
$$
For such a list, let $t\le v$ be the last length with $A_t=0$.
If $t<v$ the term at offset $t$ is nonzero. For each subsequent
nonzero offset $s<v$, and for $s=v$, the difference $A_s-A_t$
is nonzero and divisible by $2^s$. Writing $l$ for the preceding
nonzero offset, the size bound of part 2 gives
$s-t\le3+2(l-t)$. Iteration yields
$v-t\le3(2^{B'}-1)\le\lceil v^{1/64}\rceil$ for large $v$.

For each such proposed $t$ expose offsets $t,\ldots,v+D(v)-1$
without testing $A_t=0$. A necessary congruence is
$$
 z_i/2^t\equiv3^{\rho_{i-t}}
  \sum_{s<v-t+D(v)}2^sd_{i-1-t-s}3^{\rho_{i-1-t-s}-\rho_{i-t}}
                  \pmod{2^{v-t+D(v)}} .
$$
The displayed differences of ranks are known, while
$\rho_{i-t}$ depends on $t$ fresh bits. Apply part 3 with
$X=1+v$, $d=v-t$, $l=t$, allowing all sparse coefficient lists.
Summing over $t$ costs $O(v^{1/64})$ and gives the claimed bound.

Take $\epsilon=\tau/(8r)$. For some
$\sigma\gg_{r,\psi}\kappa/(1+\ln(1/\kappa))$ one has
$$
 (2(1+v))^\sigma
 \mathbb E[2^{-\epsilon B'}\mid\text{suffix}]\le1 .
$$
Indeed before multiplication the bound is
$C_1\kappa^{-1/2}v^{-1/16}+(1+v)^{-\epsilon\delta}$
for large $v$. For $\sigma\le\min(1/128,\epsilon\delta/4)$
the two products are $O(\kappa^{-1/2}v^{-1/32})$ and
at most $(1+v)^{-\epsilon\delta/2}\le1-c_2\kappa$.
This suffices for $v\ge(C_2/\kappa)^{100}$ with $C_2$ large.
Below that threshold use $B'\ge1$ and take a sufficiently
small multiple of $\kappa/(1+\ln(1/\kappa))$ for $\sigma$.
The terminal factor is at most one. Multiply in reading order
to get $\mathbb E 2^{\sigma(C_--B_-)-\epsilon B_-}\le1$.
Choose $a_0=\min(\sigma/2,\tau/(16r))$. On $J_m=k$,
$(a_0+\epsilon/2)B\le\tau U/2+O_{R,r,\psi}(1)$ by part 1.
Taking the geometric mean of the two bounds by Cauchy–Schwarz
proves the claim.

## 5. Locating the recorded corrections

Fix $L,A>0$. Outside a set of probability $O_{\kappa,L,A,R}(m^{-A})$
common to all frequencies and windows, the retained corrections
in every record of cost at most $L\log_2 m$ lie in boundedly
many intervals of length $O_L(\sqrt m\log m)$.

There are $m^{O_L(1)}$ possible records with $O_L(\log m)$
entries and blocks. Fix one. In each reduced part consider gaps
$g_j\ge\sqrt m$ before retained entries. Discard those with
$q_j-s_j>m^{1/10}$, bounded in number by the bit length since
$y_j>m^{1/10}$. Put $D=\lfloor(\log_2 m)/8\rfloor$. Discard
$q_j+D>V$ among the rest. Then $s_j$ is within $m^{1/10}+D$
of the end, at most once per such part. Only boundedly many
parts are long enough by the cost. Among those left the intervals
$[s_j,q_j+D)$ are disjoint, their lengths less than $\sqrt m$.
Discard those with more than $\delta\log_2 m$ retained entries,
again bounded in number.

Fix $b$ proposed remaining marks by entry number before reading
letters. Test only alternate marks starting with the first in
each part. Read through the preceding entry, determining $s_j$
and $q_j$ by the record. A first entry cannot be marked since
$q_1=V$. Reject if the required gap, endpoint or exposure order
fails. Set $d=q_j-s_j$. Since $q_j<V$, $\nu_2(P_j)=q_j$. For
the right boundary $i$ of this part, divisibility gives
$$
 -P_j/(2^{s_j}3^{\rho_i})\equiv
 3^{\rho_{i-s_j}-\rho_i}
 \sum_{s<d+D}2^s\widetilde d_{i-1-s_j-s}
            3^{\rho_{i-1-s_j-s}-\rho_{i-s_j}}
                                      \pmod{2^{d+D}} .
$$
The left side is known from rank differences and has valuation
$d$. First expose $[s_j,q_j+D)$, fixing the exponents inside
the sum. The $g_j-1$ intervening bits remain independent,
and their sum fixes the outside exponent up to a known shift
and sign. Part 3 with $X=m$ bounds the conditional probability
by $O_\kappa(m^{1/32}(m^{-1/8}+m^{-1/4}))\le m^{-1/16}$ for
large $m$. Reveal the skipped bits and resume decoding. The
untested intervening mark ensures a gap at least $\sqrt m$
between tested entries so the next test has fresh bits. We test
necessary conditions without conditioning on record validity.

The probability is at most $m^{-b/32}$. There are $m^{O_L(1)}$
choices of marks and records. Taking $b$ sufficiently large
leaves boundedly many large gaps except on the stated exceptional
set. Cutting the long parts there gives the desired intervals.
The literal ends total $O_L(\log m)$ and the short blocks
together have length $O_L(\sqrt m\log m)$, so they can be
included with at most one more interval between each two
successive long parts and one at each end.

## 6. Separating frequencies

Take $G$ to mean that each window contains at least $\kappa w/2$
ones. Since $\mathbb E2^{-J}\le(1-\kappa/2)^w$ for the count
in one window, $\Pr(G^c)\le R\exp(-\kappa w/8)$. Set
$\beta=\kappa\zeta/(100R)$.

On $G$, for sufficiently large $m$, the recorded corrections,
window letters and entering count determine the frequency
uniquely in $|h|\le 2^{\beta m}$ at fixed $N,K$. For a nonzero
such frequency the corrections cannot be confined to a fixed
number of intervals of lengths $o(m)$. To prove both assertions,
in a window $[b,c')$ take one frequency with such support or
the difference of two distinct frequencies giving the same
recorded corrections, in the latter case using their differences
also for $z,\mu$ and zero for $\widetilde d$. In either case
$0<|h|\le2^{\beta m+1}$, $|z_b|\le2\cdot3^{\rho_b}$ and
$$
 h+2^{N-b}z_b+\sum_{j=b}^{c'-1}2^{N-j-1}3^{\rho_j}\widetilde d_j
                  =h+2^{N-c'}z_{c'}\equiv0\pmod{3^{\rho_{c'}}}.
$$
The equality uses preservation of the sum. The congruence uses
$2^{N-c'}\mu_{c'}$ integral.

Suppose there is an infinite sequence with $m\to\infty$.
Take a subsequence with fixed interval count and limiting
positions after division by $m$. Combine equal limiting positions.
Each group $[s_i,t_i]$ then contributes
$2^{N-t_i-1}3^{\rho_{s_i}}n_i$ with integral $|n_i|\le2^{o(m)}$,
since its span is $o(m)$. Combine a group at the limiting
position of $b$ with the boundary term, giving $2^{N-b-l}Z$
with $l=o(m)$ nonnegative, $|Z|\le3^{\rho_b}2^{o(m)}$ and
$Z$ integral. Delete zeros and fix the surviving indices on a
subsequence. At least one coordinate besides $h$ remains since
$0<|h|<3^{\rho_{c'}}$.

The valuations at two separate by a positive multiple of $m$.
For the interior groups they equal $N-t_i-1+o(m)$, for the
boundary they are at least $N-b-o(m)$, and for $h$ they are
at most $\beta m+1$, with $N-c'\ge M/2$. Thus no fixed
nontrivial rational relation can recur, since the term of
smallest valuation would eventually be unique.

Use Schlickewei's Subspace Theorem in the rational case.
For fixed bases of linear forms at the real place, two and
three, integer vectors with product of absolute values below
their maximum norm to any fixed negative power lie in finitely
many proper rational subspaces. Our vectors have size
$2^{O_c(m)}$ and the preceding argument rules out a recurring
subspace. Yet for coordinate forms with the first replaced at
three by the sum, the product is at most
$$
 |h|3^{\rho_b-\rho_{c'}}2^{o(m)}
       \le 2^{\beta m-(\log_2 3)\kappa w/2+o(m)}.
$$
The powers of two and three cancel on each interior coordinate.
The boundary costs at most $|Z|$, and the sum contributes
$3^{-\rho_{c'}}$. Since $w\ge\zeta m/(3R)$, the bound is
exponentially small, a contradiction.

## 7. Summing over frequencies

For any fixed $\psi$ in $(0,1)$ take the least $R\ge2$ with
$a_0(R-1)>a_1+1$. This gives $\beta\gg_{r,\zeta,\psi} f(\kappa)$.
We have, for every $A>0$,
$$
 \sum_{1\le|h|\le 2^{\beta m}}
      \mathbb E[{\bf1}_{\mathcal A}\psi^{\sum_W M_W(h)}]
                  \ll_{\kappa,r,\zeta,\psi,c,A}m^{-A}.
$$
Even after summation $G^c$ costs exponentially little.
On $G$ select the leftmost window $W_0$ of least cost for
each frequency and put $t=\lfloor C(W_0)\rfloor$. Split by
$W_0,t$. With the letters of this one window fixed, parts 2
and 6 allow $m^{O(1)}2^{a_1t}$ candidates including all entering
counts. Include every candidate from any eligible completion.

For $t\ge L\log_2 m$ discard the factor of $W_0$ and use
$\sum_{W\ne W_0}C(W)\ge(R-1)t$. For each candidate split by
$J_m=k$, retain its indicator and $\mathcal A$, and bound the
remaining weight by part 4 times $2^{-a_0(R-1)t}$ for each $k$.
The resulting geometric tail beats the polynomial factors and
$m^{-A}$ if $L$ is sufficiently large. For $t<L\log_2 m$ the
concentration from part 5 with $L+1$ contradicts part 6 outside its
exception $E$. On each word in $G$ there are thus at most
$R m^{O_L(1)}{\bf1}_E$ such frequencies. Use the unconditional
exceptional probability with exponent chosen after $L$.

For the profile estimate use $\psi$ from part 1 and
$b=\beta/4$. The arc for each profile has length
$d=2^{-\ell}|I|\ge2^{-bm}$. Put $\Delta=2^{-\beta m/2}$.
Bound its indicator by continuous functions with linear ramps
of width $\Delta$ outside and inside the ends. Use the constant
upper bound one when the complement has length below $2\Delta$.
The means are $d+O(\Delta)$ and the nonconstant Fourier
coefficients $O(\min(d,1/(\Delta h^2)))$ by integration on
the linear pieces. After division by $d$, the mean error and
the tail beyond $2^{\beta m}$ together cost $O(\Delta/d)$ times
the mass of each profile and event. Translation does not affect
the coefficient bounds. The remaining sum over profiles is
$O(\sum_h L_h)$ over the indicated nonzero frequencies.
Sum the supremum over the at most $m+1$ lengths by using one
larger error exponent. This proves (1).

For the compact slopes take all positions free, bias $\alpha$,
and pair consecutive positions. Under this law the slice
$J_m=\lceil\alpha m\rceil$ has mass $\gg_\kappa m^{-1/2}$
by Stirling. At least $1/m$ of the words on this slice satisfy
the ballot condition by rotating at a minimum of
$J_j-j\lceil\alpha m\rceil/m$. Conditional on the ballot event
and this slice the law is uniform. Sum over profiles, divide
by the mass and use the parity bijection on the next word.

## 8. Three integers at fixed total

Take $x_0=1,K=0$. The start with the word satisfies $0<x<2^m$
since it is odd. Increasing it by $2^m$ increases $Y$ by $3^k$.
The last gap is exact precisely when $Y$ is odd, proving the
formula for $Y_*$. By part 1,
$$
          Y=3^k x/2^m+\sum_{i=1}^k3^{k-i}2^{-s_i}.
$$
Hence $Y\equiv W\bmod 3^k$. Inductively $T^jx<3^{J_j}2^{m-j}$
through $m$, since the strict integer margin absorbs the
added one. Thus $Y=[W]_{3^k}$. In the example the word is
$10101$, the starts $1,33$, and the inverses for suffix
lengths $5,3,1$ are $2,8,14$, giving $W=18+24+14=56$.

Fix $e_0=1$ and take the other letters independent with bias
$\alpha=k/m$. The event $\mathcal A=\{J_m=k\}$ has probability
$\binom mk\alpha^k(1-\alpha)^{m-k}\gg_\kappa m^{-1/2}$ and
gives uniform compositions on conditioning. Use consecutive
pairs from position one, $\zeta=1/2,r=3$, all pairs safe.
Summing (1) over profiles with $\ell=p,I=[0,1)$ and dividing
by $\Pr(\mathcal A)$ proves the estimate for $Y$. For odd $a$
the event for $Y_*$ is the union of the two classes $a,a-3^k$
for $Y$. Even residues are impossible.

Put $P=2^p$ and
$$
 D_i(s)=\left\lfloor\frac{[-3^{-i}]_{2^{s+p}}}{2^s}\right\rfloor.
$$
Then $W\equiv-3^k\sum_i D_i(s_i)\pmod P$. Indeed
$(1+3^i[-3^{-i}]_{2^s})/2^s$ is the least representative of
$2^{-s}$ modulo $3^i$. Its numerator becomes divisible by
$2^{s+p}$ on adding $3^i2^sD_i(s)$.

For a mixed pair starting at $j$ let $i=J_j+1$, $s=m-j$.
Moving the one right replaces $s_i=s$ by $s-1$ without
changing other suffix lengths. For $X=[-3^{-i}]_{2^{s+p}}$,
$$
 D_i(s-1)-D_i(s)\equiv\lfloor 2X/2^s\rfloor-\lfloor X/2^s\rfloor
                =X/2^s+\epsilon\pmod P,\qquad|\epsilon|\le1.
$$
Consider $e(bW/P)$ for $0<b<P$. Fix an integer $Q>4/u_*$
with $u_*=4^{-5}$. For additive order of $b$ greater than $Q$,
two of the $Q+1$ residues $0,b3^k,\ldots,Qb3^k$ lie in one of
$Q$ equal intervals. Thus $h\equiv qb3^k\bmod P$ for some
$1\le q\le Q$, $0<|h|\le P/Q$. If the change of $bW/P$ is
$\phi$, then for $\ell=p$
$$
 q\phi\equiv-h(X/2^s+\epsilon)/P
                   \equiv\mu_j(h)-h\epsilon/P\pmod1.
$$
Usefulness implies $\|\phi\|\ge u_*/(2Q)$. Given the profile
on $\mathcal A$, mixed orders are fair and independent. The
phase separates into their individual terms. Apply part 7 with
$\psi=\cos(\pi u_*/(2Q))$. Each $h$ comes from at most
$\sum_{q\le Q}\gcd(q,P)\le Q^2$ choices of $b$. For $p\le\beta m$
the sum of absolute character means for these orders is therefore
$O_{\kappa,A}(m^{-A})$ for all $A$, absorbing the conditioning
factor by increasing the exponent.

## 9. Small orders

For additive order $2^d\le Q$, $d\ge1$, an odd change in $W$
gives a factor of modulus at most $\cos(\pi/2^d)$. Use part 7
again at $\ell=1,h=-1,\psi=1/2$. At a useful pair start $j$
the top $L=12$ digits of $[-3^{-i}]_{2^{s+1}}$ contain both
symbols, since $2^{-L}<u_*$. The first half of the free
interval leaves room for these digits and the blocks below.

Scan starts in the windows from left to right. At a useful
start reserve $L$ positions beginning there and resume just
beyond the block. Decisions depend only on earlier bits.
If $V$ counts reserved blocks then $LV\ge\sum_W M_W(-1)$
in these windows. Part 7 implies
$\Pr(V<H\ln m\mid\mathcal A)\ll_{\kappa,H,A}m^{-A}$
for every fixed $H,A>0$, absorbing $2^{LH\ln m}$ and
the conditioning factor.

At entry find the first change among the top digits, at
$s-q,s-q-1$ with $0\le q\le L-2$. A success means $q$ zeros
then a mixed pair. Its probability given the past before
conditioning on $\mathcal A$ is at least $\rho=\kappa^L$.
The two orders give the same rank $i$ and change the least
significant bit of $D_i$, hence give an odd change in $W$.
For $Z$ successes, multiplication in order gives
$\mathbb E\exp(c_2V-Z)\le1$ with $c_2=-\ln(1-\rho(1-e^{-1}))$.
Thus $V\ge H\ln m$ and $Z<c_2V/2$ together have probability
at most $m^{-c_2H/2}$ before conditioning.

Swapping at successes preserves them, the entire scan and the
total, as block interiors are skipped. The swaps commute and
all orders have equal weights. On each orbit the modulus of
the character average is at most $\cos(\pi/2^d)^Z$ with
$0^0=1$. Taking $H$ sufficiently large absorbs the conditioning
factor and gives all inverse powers for the sum over the at most
$Q$ such characters. By Fourier inversion the relative error
for each residue is bounded by the sum for the two ranges of
orders. The two required linear precisions for $Y$ and the
large orders both allow $c_1m f(\kappa)$ with absolute $c_1>0$.

## 10. Mixing the totals

Each composition of total $m$ has probability $q^k(1-q)^{m-k}$.
The total is the time of the $k$th Bernoulli success with
probability $q$. Except with probability $O(\exp(-c_3\kappa k))$
for an absolute $c_3>0$ we have
$$
         \kappa m\le k\le(1-\kappa)m,\qquad m\ge\mu k/2.
$$
At $\lfloor k/\kappa\rfloor$ trials the expected successes
are at least $2k-1$, so fewer than $k$ is at most half the mean.
At $\lfloor k/(1-\kappa)\rfloor$ trials the expected failures
are at least $2\kappa$ times the trial count and $k$ successes
allow at most half that mean in failures. For either binomial
count of mean $a$, the lower tail at $a/2$ is at most
$2^{a/2}\exp(-a/2)\le\exp(-a/8)$ by the negative exponential
moment. At $\lfloor\mu k/2\rfloor$ trials the probability of
$k$ or more successes is at most $2^{-k}\exp(k/2)$.

Choose $c_*\le c_1/16$ so small that
$c_*\mu f(\kappa)\ln2\le c_3\kappa/2$, using $\mu\kappa\le1/2$.
Take dyadic $t\le\kappa<2t$, so $f(t)\ge f(\kappa)/8$.
The indicated totals allow $p\le c_1m f(t)$ and only finitely
many $t$ are needed on a compact interval of means. Average
(2) at these $t$. The exceptional mass is exponentially small
even multiplied by $2^p$. This proves (3). Summing the odd
estimate over any set gives Rees's first bound. The digit identity
gives the second assertion on compact intervals of means, reducing
$c_*$ for a prescribed tolerance to exclude the finitely many
small $k$ by requiring $p<1$ there.
