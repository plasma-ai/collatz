---
name: theory/g2_divergence/L14512_gain_on_unmatched_drops/_proof
desc: |
  Follow two displacements to their last occurrences.
  Apply a divisibility bound to groups of fixed size, average
  over the cuts and keep the binary charge at the last date.
tags: []
sources: []
created: 2026-12-24T01:19:00Z
updated: 2026-12-24T01:19:00Z
---

# theory/g2_divergence/L14512_gain_on_unmatched_drops/_proof

[[theory/g2_divergence/L14512_gain_on_unmatched_drops/_index|..]]

Use the notation of the [statement](_index.md). The arithmetic
input is the odd-return estimate of
[[theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements/_index|L13851]]
for a bounded list of distinct nonzero displacements.

## 1. Scores and heights

The score of a word is twice its odd count minus three times
its even count. A kept state is odd, since a first even step
would score $-3$. A skip has score at most $-2$ and every
proper prefix has score at least $-1$. Subtraction shows that
each nonempty suffix of a skip has strictly negative score.
The initial odd step of a drop adds two, so the whole drop
has score at most zero.

Above $32$, every piece of length $t>0$ with nonpositive
score has ratio of final to initial value at most
$$
                (100/33)^{3t/5}2^{-t}<1,
$$
since $3+1/x\le100/33$ and $100^3<32\cdot33^3$. Consecutive
skips strictly decrease the integer at their endpoints, so
the grouping always reaches a boundary or stops. Each drop
contracts, and each interior state exceeds its landing.
Indeed the steps left from an interior date consist of a
nonempty suffix of a skip and possibly more whole skips.

On a rise $x_{i+1}+1=3(x_i+1)/2$. Thus $H$ increases by
$\delta$, $B$ increases by $\theta$, and $U$ halves. For
boundaries $u\le v$ write $R_{[u,v)}$ for rises starting in
$[u,v)$. The minimum on $[u,v]$ occurs at a boundary, hence
also at an odd site. Starting there gives
$$
 H_v-\min_{u\le i\le v} H_i\le\delta R_{[u,v)}.                \tag{3}
$$
We also have $H_{i+1}\le H_i+\delta$ at every shortcut step.

## 2. Distinct charges

Take a completed segment $[0,N]$ above $32$. At each matched
drop source choose one witnessing pair $(c,d)$ and also place
the auxiliary pair $(1,-1)$ there. At $N$ place just $(1,-1)$.
For each entry at $i$ write
$$
 w=cx_i-d,\qquad D(i,c,d)=2^i3^{-J_i}(x_i-d/c).
$$
Its charge is $B_P(w)$. The auxiliary charge is at least
$B_i+k_i$. Every displacement $D$ is nonzero.

If entries at $s\le t$ with pairs $(c,d),(c',d')$ have equal
displacements, their residuals $w,w'$ satisfy
$$
 2^{t-s}c w'=3^{J_t-J_s}c'w,\qquad
 v_3(w')=J_t-J_s+v_3(w)+v_3(c')-v_3(c).
$$
In particular
$$
 B_P(w')\ge\theta(J_t-J_s)+\theta v_3(w)-\log c
                         +{\bf1}_{t=N} k_N .                  \tag{4}
$$
Here $\theta v_3(c)\le\log c$, and the binary contribution
at $N$ is additional since $w'=x_N+1$. No parity restriction
on either denominator enters (4).

Process the matched sources in order. At the first uncovered
source $s$ take the **set** of its one or two displacements.
For each member find its last occurrence among all the entries
through $N$. Let $t$ be the latest of these dates. If $t<N$,
it starts a matched drop. Delete all edges from $s$ through
that drop inclusive and write $e_s$ for its landing. If $t=N$,
delete all edges from $s$ to $e_s=N$. This is one block.
Resume at $e_s$, which can itself start another block.

For each displacement in the set select one entry of maximum
charge among its representations at $s$ and at its own last
date. Write $C_s$ for the sum of the selected charges of the
block. This selects just one entry if the witness represents
$-1$, even when it has a different denominator. In every case
$C_s\ge\eta H_s$. Later blocks start strictly after the last
occurrences of all displacements of this set. Thus the selected
displacements are distinct across the whole construction.

Let $r_s$ count the rises in the block. We have
$r_s\le J_t-J_s$, because each rise starts odd and any edge
included from $t$ is a drop. If the displacement of the
auxiliary pair at $s$ occurs at $t$, apply (4) with $c=1$,
$d=-1$ to obtain $\theta r_s+B_s+{\bf1}_{t=N}k_N\le C_s$.
Otherwise the displacement at $t$ comes from the witness
at $s$. Its charge satisfies (4) with loss at most $\rho H_s$,
and the separate auxiliary charge covers $B_s$. In both cases
$$
 \theta r_s+B_s+{\bf1}_{t=N} k_N
           \le C_s+\rho H_s\le (1+\rho/\eta)C_s.             \tag{5}
$$
The maximum can occur before $t$ without weakening this bound.

If no block has $t=N$, append the terminal entry separately.
It has a new displacement by the last occurrence rule and
charge at least $B_N+k_N$. This includes the case of no
blocks. Let $C$ be the total selected charge including any
separate terminal entry.

## 3. The sum over groups

Fix $\epsilon>0$ and a positive integer $K$. Form a group of
at most $K$ consecutive blocks. The last group can carry the
separate terminal entry. If there are no blocks take just
the terminal entry as one group. Write $u$ for the first
block start and $v$ for the latest selected date in the group,
using $u=v=N$ for the singleton in the absence of blocks.
Set $L=H_u+v-u$.

For sufficiently small $\rho>0$ and sufficiently large $L$,
uniformly in the segment, group and choices of witnesses,
the group's charge is at most
$$
                 H_u+\delta R_{[u,v)}+\epsilon L .             \tag{6}
$$
Otherwise we could take failures with $\rho\to0$ and
$L\to\infty$. Order the selected entries by date, allowing
ties. There are at most $2K+1$. For every entry at $i$,
$H_i\le H_u+\delta(i-u)\le L$, so
$\log(c+|d|)\le1+\rho L=o(L)$, including the auxiliary pair.

Restart at the odd integer $x_u$. Every selected entry at
date $i$ has odd state $x_i$. Its index among the odd returns
is $J_i-J_u$, and the sum of their gaps is $i-u$.
Thus the new displacements are the old ones multiplied by
the common factor $3^{J_u}2^{-u}$. They remain nonzero and
distinct. The starting height and the number of odd returns
are at most $\lceil L\rceil$. Apply L13851 at this scale.
For ordered dates $i_1,\ldots,i_m$ its upper bound is
$$
 H_{i_1}+\sum_{\ell=1}^{m-1}
 \left(H_{i_{\ell+1}}-
 \min_{\substack{i_\ell\le h\le i_{\ell+1}\\x_h\ {\rm odd}}} H_h
 \right)+o(L).
$$
By (3) the first term is at most $H_u+\delta R_{[u,i_1)}$.
The other terms use disjoint intervals of departures from
$i_1$ to $v$. This contradicts failure of (6). In particular
$K$ stays fixed throughout the application of L13851.

Now require every state of the segment to exceed a cutoff
large enough that (6) always applies. Number the blocks from
one. Cut before each block of index greater than one in
one residue class modulo $K$. Each group has at most $K$
blocks. Across all $K$ choices every block after the first
starts a group once. Since $C_s\ge\eta H_s$, one choice has
sum of starting heights after the first group at most
$C/(\eta K)$. Attach any separate terminal entry to the last
group. The first group starts at height at most
$H_0+\delta R_{[0,u)}$, also when it consists only of the
terminal entry.

The intervals $[u,v)$ of the groups are disjoint and avoid
the interval before the first start. Their lengths sum to
at most $N$. Summing (6) gives
$$
 \left(1-\frac{1+\epsilon}{\eta K}\right)C
 \le (1+\epsilon)(H_0+\delta R)+\epsilon N.                   \tag{7}
$$
Given $\xi>0$, choose $\epsilon$ small, then $K$ large and
then $\rho$ small enough for (6) and for
$$
 \frac{(1+\rho/\eta)(1+2\epsilon)}{1-(1+\epsilon)/(\eta K)}
                  \le 1+\xi
$$
with positive denominator. Choose the cutoff last. Since
$H_0+\delta R\le H_0+N$, (7) implies
$$
             (1+\rho/\eta)C\le H_0+\delta R+\xi(N+H_0).       \tag{8}
$$

## 4. The terminal term

Let $E$ consist of the drops outside the deleted blocks.
All are unmatched. Summing changes in $B$ on the whole
segment and then within each block gives
$$
 \sum_{(i,j)\in E}(B_i-B_j)
   =\theta R+B_0-B_N-\sum_s(\theta r_s+B_s-B_{e_s}).
$$
If a block has $t=N$, its $B_{e_s}$ cancels the terminal
debit $-B_N$, and (5) saves $k_N$. Otherwise the separate
terminal entry covers $B_N+k_N$. Discard the remaining
nonnegative end terms. In either case the sum is at least
$$
 \theta R+B_0-(1+\rho/\eta)C+k_N
 \ge R-\log U_0+k_N-\xi(N+H_0)
$$
by (8). Each drop loses height. Their total loss is
$\delta R+H_0-H_N$, so the loss over $E$ is at most this.
Subtract $a$ times that upper bound for $a\ge0$. Taking
positive parts on $E$ can only increase the sum. We can now
include all the other unmatched drops because their positive
parts are nonnegative. This proves (1).

## 5. Rates on a fixed escape

A fixed escape eventually stays above any chosen cutoff.
The grouping has infinitely many boundaries by Section 1.
If the starting boundary is earlier, apply (1) from a fixed
later boundary $q$ after which all states exceed the cutoff,
including $x_q$.
The omitted contributions to $G_a$ are nonnegative. The
coefficient of $a$ in the discarded prefix of the lower
bound is $H_q-H_0-\delta R_{[0,q)}\le0$. The remaining
change in the bound is constant in $N$ and $a$. Thus (1)
holds on these prefixes with an additional bounded loss.

The score of the whole segment satisfies $5J_N-3N\le2R$.
For $\lambda>\theta$, sufficiently high states have
$\log(3+1/x)<\lambda$. On a wholly high segment,
$$
 0\le\log x_N\le H_0+\lambda J_N-N,\qquad
 R\ge\frac{(5-3\lambda)N-5H_0}{2\lambda}.                    \tag{9}
$$
On a fixed escape the early steps contribute a bounded error.
Letting $\lambda$ decrease to $\theta$ gives
$\liminf R/N\ge b=(5-3\theta)/(2\theta)>0$ at boundary
deadlines. For fixed $0\le a<1/\delta$, (1) now gives
$$
 \liminf G_a/R\ge 1-a\delta-\xi/b,\qquad
 \liminf G_a/N\ge (1-a\delta)b-\xi .
$$
Choosing $\xi$ for the desired strict rates and then $\rho$
proves the escape assertion. Decreasing $\rho$ only removes
matches and so preserves every lower bound on $G_a$.

## 6. Drops strictly inside the window

Take $\eta'=\min(\eta,10^{-6})$ in place of $\eta$ before
choosing $\rho$ in (1), and take $\xi=10^{-5}$. Work on
a sufficiently late tail of the escape. We may use
$\lambda=1.585$ in (9), since $3^{200}<2^{317}$.
Thus $R\ge(49N-1000H_0)/634$. With $a=1$, use
$1-\delta>0.415$, $H_N,k_N\ge0$ and $\log U_0\le H_0$ in
(1) to obtain, on every completed segment there,
$$
 G_1\ge c_*N-A_*H_0,\qquad
 c_*=\frac{0.415\cdot49}{634}-\xi,\qquad
 A_*=2+\frac{0.415\cdot1000}{634}+\xi.                        \tag{10}
$$

Start the window at any late shortcut date $i$ and put
$W=\lceil83H_i\rceil$. Use the existing grouping. Let $i+d$
be its first boundary at or after $i$. If $d>0$, the date
$i$ lies inside a drop. From there to $i+d$ the score is
negative by Section 1. Thus
$$
 \log x_{i+d}\le\log x_i-(1-3\lambda/5)d=\log x_i-0.049d.
$$
This implies $d<W$. Since $\log(1+1/x_{i+d})<0.001$
eventually and $d$ is integral, $H_{i+d}\le H_i-0.048d$.
Both conclusions also hold for $d=0$.

From $i+d$ take the segment ending at the first boundary
at or beyond $i+W$. Its length is at least $W-d$. Since
$0.048A_*>c_*>0$, (10) bounds its gain from below by
$$
 c_*(W-d)-A_*(H_i-0.048d)\ge (c_*-A_*/83)W.
$$
Discard the last edge even if it ends exactly at $i+W$.
It costs gain only for an unmatched drop. At its source $s$
the pair $(1,-1)$ is admissible in size since $\rho H_s\ge1$
eventually. Being unmatched implies $B_s<\eta'H_s$, and
the gain is at most $B_s$ since the drop contracts. Also
$$
 H_s\le H_i+\delta W\le (1/83+\delta)W<0.598W.
$$
The retained coefficient is at least
$c_*-A_*/83-0.598\cdot10^{-6}$. This exceeds $0.00008$ since
$$
 52622(c_*-A_*/83)=4.805-0.53256=4.27244
        >52622(0.00008+0.598\cdot10^{-6}).
$$
Every retained drop has both dates in the required interval.
A drop unmatched at $\eta'$ remains unmatched at $\eta$
for this $\rho$. This proves (2).
