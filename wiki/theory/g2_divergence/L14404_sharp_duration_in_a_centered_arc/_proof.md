---
name: theory/g2_divergence/L14404_sharp_duration_in_a_centered_arc/_proof
desc: |
  Decode signs of the rounding errors into periodic pieces.
  One common lag gives a positive integer chain with only
  boundedly many nonzero defects, including all joins.
tags: []
sources: []
created: 2026-12-23T02:48:57Z
updated: 2026-12-23T02:50:13Z
---

# theory/g2_divergence/L14404_sharp_duration_in_a_centered_arc/_proof

***

Use the notation of
[[theory/g2_divergence/L14404_sharp_duration_in_a_centered_arc/_index|L14404]].
We first control the rounding errors on each interval without
exceptions. We then apply L13511(a) once to the whole segment.

## 1. The comparison sequence

For $0<s<1$ put
$$
 w_j=(-1)^{t_j},\qquad
 U_j(s)=\sum_{r\ge0} w_{j+r}s^r,\qquad T_j(s)=(1-s)U_j(s).
$$
Expansion by binary digits gives
$$
 P(s)=U_0(s)=\prod_{h\ge0}(1-s^{2^h}),\qquad
 m=T_0(s)=(1-s)P(s)=1-2sH .
$$
The product is positive since $\sum_h s^{2^h}<\infty$.
Also $P(s)\le1-s<1/(1+s)$, so $H>1/(1+s)$.
We have $H<1$ since the bits defining its weighted average
include zeros. At $s=8/9$ the formula gives
$H/9=(9-P(8/9))/144$.

For every $j\ge0$,
$$
                  w_j T_j(s)\ge m .                            \tag{3}
$$
Indeed $w_{2r}=w_r$ and $w_{2r+1}=-w_r$, so pairing terms gives
$$
 U_{2r}(s)=(1-s)U_r(s^2),\qquad
 U_{2r+1}(s)=-w_r+s(1-s)U_{r+1}(s^2).
$$
The last term has magnitude at most $s/(1+s)$.
Thus $w_{2r+1}U_{2r+1}(s)\ge1/(1+s)>P(s)$.
At a positive even index the bound $w_jU_j(s)\ge P(s)$
reduces to the one at half the index and argument $s^2$,
since $P(s)=(1-s)P(s^2)$. This proves (3).

## 2. Good intervals

By reflection take $\eta\ge1$. For $0\le i<N$ write
$\eta\rho^i=M_i+\theta_i$, with $M_i$ a nearest integer and
$|\theta_i|\le1/2$. Ties may be broken either way. For
$0\le i<N-1$ the integers
$$
 d_i=qM_{i+1}-pM_i=p\theta_i-q\theta_{i+1}
 \quad\text{satisfy}\quad |d_i|\le(p+q)/2 .                    \tag{4}
$$
Call $i$ good when $A_i=p|\theta_i|\le a$. On a consecutive
interval of good indices put $e_i=1$ for $\theta_i<0$ and
$e_i=0$ otherwise. At each internal transition,
$$
                      d_i=e_{i+1}-e_i .
$$
In fact $|p\theta_i|<1$ and $|q\theta_{i+1}|<1$.
Two errors of the same weak sign force $d_i=0$, in which
case either both errors vanish or they have the same strict
sign. Opposite strict signs give $0<|d_i|<2$ with the sign of
$\theta_i$, proving the identity.

Define $v_i=1-2e_i$ and $F_i=v_i-2q\theta_i$. By (4),
$$
 F_i-sF_{i+1}=(1-s)v_i,\qquad
 v_iF_i=1-2sA_i\ge m+2s(H-a) .                               \tag{5}
$$
The first relation holds at internal transitions and the
second at every good index, including the last.

Normalize a suffix of the bit word by complementing it if it
starts with one. Every normalized suffix is lexicographically
at most the equally long prefix of $t=01101001\ldots$.
Otherwise, for some suffix starting at $i$ and first difference
$k$, we have $v_i v_{i+j}=w_j$ for $j<k$, but
$v_i v_{i+k}=-1$ and $w_k=1$. Iterate (5) and
$T_j-sT_{j+1}=(1-s)w_j$ through the $k$ matching letters.
By (3) and (5),
$$
 v_iF_i-m=s^k(v_iF_{i+k}-T_k)<0,
$$
contrary to (5).

Choose a fixed $L=2^b$, $b\ge1$, large enough that
$4s^L<2s(H-a)$ and $\rho^L>2$.
No normalized suffix can match the first $L$ letters
of $t$. For such a match iterate just $L-1$ times, obtaining
$$
 |v_iF_i-m|=s^{L-1}|v_iF_{i+L-1}-T_{L-1}|\le4s^L .
$$
Indeed the first term inside the absolute value differs from
$v_i v_{i+L-1}=w_{L-1}$ by at most $2sa$. The second differs
from that same sign by at most $2s$ since $|T_L|\le1$.
This contradicts (5) even if the match ends at the final
observation of the interval.

## 3. A bounded number of periods

Write $\mu(0)=01$ and $\mu(1)=10$. Then $\mu(t)=t$.
We show that a finite word satisfying the suffix order in
section 2 can be written as a constant prefix, followed by
$\mu(u)$, then at most one letter, where $u$ also satisfies
the suffix order. Any of these parts may be empty.

For a nonconstant word trim all but the last bit of the
initial run. The remaining word begins with a change.
Every adjacent equal pair is preceded by the opposite bit,
since a run of three following a change would give the
forbidden normalized prefix $0111$. Consider consecutive
starts of equal pairs, including overlapping pairs. Spacing
one is excluded by the same triple test. Spacing three gives
the normalized prefix $011011$ from the bit preceding the
first pair. Spacing at least five gives $0110101$ there.
Both exceed the corresponding prefixes of $t$. Thus the only
spacings are two and four, and all equal pairs start at one
parity of position.

Trim at most one more bit on the left so the successive
disjoint pairs start at the other parity. If there are no
equal pairs either parity works. Drop one unpaired final bit
if necessary. The extra left trim still belongs to the
initial run. Every retained pair is $01$ or $10$, so the
retained part is $\mu(u)$. An excess in a normalized suffix
of $u$ would give one in the original word because $\mu$
preserves strict order at a first difference, commutes with
complement and fixes $t$. Constant words can be taken wholly
as the prefix.

Repeat this decomposition on the decoded middle. On level
$j$, each removed constant run corresponds in the original
word to repetitions of one block $\mu^j(0)$ or $\mu^j(1)$
of length $2^j$. Each final letter removed gives one such
block. After $b$ levels any remaining letter would yield a
whole $\mu^b(0)$ or $\mu^b(1)$, a forbidden normalized match
of length $L$. Thus each good interval consists of at most
$2b$ pieces with periods dividing $L$.

Within each piece the internal first differences have the
same periodicity, allowing a truncated last copy. Keep each
difference between pieces separately. There are at most
$K+1$ good intervals and at most $2K$ transitions touching
exceptions. Keep the actual $d_i$ from (4) at those transitions
as singletons too. In all, the word of $N-1$ defects splits
into at most
$$
                     J=4b(K+1)+2K
$$
pieces. Two indices in one piece at distance a positive
multiple of $L$ have equal defects.

## 4. One chain across all the exceptions

For $N\le L$ enlarge the constant in (1). Otherwise put
$$
 X_i=M_{i+L}-M_i\qquad(0\le i<N-L).
$$
These integers are positive, since
$X_i\ge\eta\rho^i(\rho^L-1)-1>0$. On the $N-L-1$ transitions,
$$
                   qX_{i+1}-pX_i=d_{i+L}-d_i .
$$
The right side has magnitude at most $p+q$ and vanishes
whenever the two indices lie in one piece. Each piece
boundary separates at most $L$ such pairs of indices.
Consequently there are at most $L(J-1)$ nonzero defects.

Apply
[[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|L13511(a)]]
with numerator set $\{p\}$, defect bound $p+q$ and count
bound $L(J-1)$. Its coprimality and growth conditions hold
by hypothesis. We obtain
$$
 N-L-1\le(1+\epsilon)\log_q(X_0+2)+O_{p,q,a,K,\epsilon}(1).
$$
Since $X_0+2\le(\rho^L-1)\eta+3$ and $\eta\ge1$, this gives
(1). Taking $\eta=q^{N-1}$ makes all $N$ observed values
$p^i q^{N-1-i}$ integers. Hence even with no exceptions the
limiting coefficient cannot be smaller than one.

## 5. A fixed start

Fix $\eta\ne0$ and $B>1+\log_q\rho$. Choose $\epsilon>0$ so
that $(1+\epsilon)\log_q\rho<B-1$. For every sufficiently
large $n$ the start $\eta\rho^n$ has magnitude at least one.
If $[n,\lfloor Bn\rfloor)$ contains at most $K$ exceptions,
(1) implies
$$
 (B-1)n-1
 \le (1+\epsilon)(n\log_q\rho+\log_q|\eta|)
       +O_{p,q,a,K,\epsilon}(1).
$$
This fails for all sufficiently large $n$ for each fixed $K$.
Choose $n_0$ beyond that cutoff and large enough that
$n_{j+1}=\lfloor Bn_j\rfloor$ increases strictly. Since
$n_j\le B^j n_0$, at least $\lfloor\log_B(N/n_0)\rfloor$
whole intervals fit before $N\ge n_0$. Each contributes at
least $K+1$ exceptions. The lower limit in (2) is therefore
at least $(K+1)/\ln B$ for every $K$, as required.
