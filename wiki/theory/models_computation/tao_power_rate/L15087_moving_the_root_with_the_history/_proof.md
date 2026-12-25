---
name: theory/models_computation/tao_power_rate/L15087_moving_the_root_with_the_history/_proof
desc: |
  Before changing roots remove histories on which a few
  changes can create many intervals with large counts.
  The positive Fourier estimate handles the others.
tags: []
sources: []
created: 2026-12-25T03:00:54Z
updated: 2026-12-25T03:00:54Z
---

# theory/models_computation/tao_power_rate/L15087_moving_the_root_with_the_history/_proof

***

For [[theory/models_computation/tao_power_rate/L15087_moving_the_root_with_the_history/_index|L15087]]
## A count cell may have its own root

Use the grid size $B=2^{60}$ and omit the leading
fragment by fixing it when necessary. For $n$ on the
grid let $P$ be independent trials of bias $p$. Put
$\alpha=13/50$, $c_0=1/40000$. Consider disjoint grid
intervals of lengths $l_i\ge L_0$ with at least
$\alpha l_i$ ones. Write $g_i$ for each preceding gap
from zero or the previous end. The coverage $C(v)$
of the count history $v$ is the maximum $S=\sum_i l_i$
over these lists satisfying
$$
 \mathcal P=\sum_i(1+\ln(1+l_i)+\ln(1+g_i))
                         \le c_0 S/16.
$$
The empty list is allowed. Let $U_n=\beta\ln^2(n+2)$
for a fixed small $\beta>0$.

Let $Y$ be the offset of L15083. For a fixed digit
$r<n$, use the positive sum bound in
[[../library/bobcik_2026_uniform_exact_depth_limits/histories|the history estimates]].
At $D=3^{r+1}$ and $e_D(x)=\exp(2\pi i x/D)$,
$$
 \sum_{\substack{v:C(v)<U_n\\ M_{n-B}\le r<M_n}}P(v)
 \sum_{\xi\in(\mathbb Z/D)^\times}
   |\mathbb E_P(e_D(\xi Y)\mid v)|\ll E(n).
$$
For $H_a=3^a{\bf1}_{y\equiv Y\bmod3^a}$, the difference
$H_{r+1}-H_r$ sums the primitive characters of $y-Y$.
The tree mass relative to $P$ is $H_{M_n}$. For its
difference from a fresh last block sum the display
over $r<n$. The factors from $y$ have modulus one.
Thus for the histories with $C(v)<U_n$ the summed
error of a fresh block in L15075 stays $O(E(n))$
even at a different root per history.

## Histories to omit before translating

For every root and grid length $s$,
$A_s^y(M_s\ge\alpha s)\ll e^{-c_0s/2}$.
Split by count $a$ and end $u$ of the last block with
a one. On the prefix the whole interval is high and
allowed for $s$ large. The separated interval input on
this interval has empty gaps. It bounds the integral
of $|H_a-H_{a-1}|$ on this event under $P$ by
$O(e^{-c_0u})$. On legal prefixes $H_a=3|H_a-H_{a-1}|/2$.
Sum over $u,a$ with the remaining factor $q^{s-u}$.
To lower the threshold by $e\ge0$ prepend
$B\lceil e/((1-\alpha)B)\rceil$ ones, say $k$,
starting at $(3/2)^k(y+1)-1$. This gives a high word
from another root at cost $q^{-k}$ in the bound.

Consider histories that might reach $U_n$ in coverage
after changing up to $T$ bits and adding up to $D'$
more on the grid. Pad with $D'$ zeros instead. Some
list with $S\ge U_n$ satisfying the price inequality
has total deficit below the thresholds, rounded up
individually, at most $T+D'+k$ for $k$ intervals.
Use this count event as the exceptional set. Multiply
the high interval bounds successively from the actual
endpoint in each gap, whose mass is bounded by L15076.
Including $q^{-D'}$ and at most $2^{T+D'+2k}$ allocations
of the deficits gives per list
$$
 C_1\exp(C_2(T+D'+k)-c_0S/2)
      \le C_1\exp(-3c_0S/8)
$$
for $L_0$ large and $T+D'\le\lambda\ln^2(n+2)$ with
$\lambda$ sufficiently small. The high interval estimate
used its own fixed scales. Use $k\le S/L_0$,
$4\mathcal P\le c_0S/4$ and the sum of $e^{-4\mathcal P}$
over all lists at most two. The exceptional mass is $O(E(n))$.

## Application to the closed intervals

Run the proof of L15083 with one marked block per
requested bit and $T=\lfloor\tau\ln^2m\rfloor$.
There are at most $\eta\ln^2m$ waits with bounded
conditional exponential moments. Their tails still give
the budget bound if $\eta/\tau$ is small enough.
At a boundary $s$ take $n=s-(s\bmod B)$ and $D'$ the
grid rounding up of $T+b+1$. Remove the exceptional
prefixes at the original root after fixing the initial
fragment. Summing over the possible next step lengths
costs a polynomial by the uniform mass bound.

Use only the concatenation of the earlier ordered
words to group histories. Given the marked positions,
the stopping rule parses this string uniquely. Within
a group the canonical count history determines the
original one and the root translation. Both a change
of up to $T$ letters and any required grid extension
fit the coverage restriction. The fresh block estimate
above applies for each new root. For a terminal residue
of precision $d\le T+b+1$, use L15075 with the shift
to minus one for a lift to the next grid precision.
Each subsequent history on this extension identifies
its original prefix. Summing the errors and dividing
by the probability of the all-ones extension costs
$O(4^{d+B}E(s))$ even when the lift depends on the
history. Average over the lifts. The combined factor
$(T+B+1)2^{T+1}4^{T+b+1+B}$ fits $E(s)$ for small
$\tau,\eta$. L15083 now gives the conditional estimates.
For adaptive single bits, restrict to each possible
list of choices. At most $2^{\eta\ln^2m+1}$ such lists
occur. Sum as in L15083 and decrease $\eta$.

## Local observation bound

Before conditioning, the global comparison retains the
hidden grid counts. It holds for every root since masses
agree up to $O(E(m))$ by L15076 and independent trials
give the budget tail. At each comparison boundary $s$,
take an unmarked run of complete blocks of length
$g\gg s^\delta/\ln^2s$ in $(s-2R,s-R]$. Fix the prefix
before it. Use this run as hidden prefix to compare
twice, first up to $s$, then up to the end of the next
block or the terminal tail with residue. Both fit the
global bound since $\ln g\ge(\delta/2)\ln s$. The run
retains all counts needed at the cut. Appending a fresh
step to the first reference gives the second. Summing
over prefixes costs a bounded mass, so the error on
this step is $O(E(g))=O(E(s))$. Telescope, condition
and project as in L15083.
