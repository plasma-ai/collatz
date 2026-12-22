---
name: theory/g2_divergence/L14053_moving_levels_of_first_crossings/_proof
desc: |
  Bound signed tails at a different cutoff on each fiber.
  Truncate the positive transition by first entrance time.
tags: []
sources: []
created: 2026-12-17T11:44:13Z
updated: 2026-12-17T11:44:13Z
---

# theory/g2_divergence/L14053_moving_levels_of_first_crossings/_proof

[[theory/g2_divergence/L14053_moving_levels_of_first_crossings/_index|..]]

***

## The exact transition

The one-step factor of $W_n$ is one at even inputs and $1+1/(3x)$ at odd inputs $x$. In particular the product is nondecreasing. Write $e_i=T^i x\bmod 2$. The affine formula gives
$$
 x(W_{n+1}(x)-1)=\sum_{i=0}^n e_i2^i3^{-1-J_i(x)}
 \le 2^n/3 .                                                  \tag{3}
$$
Indeed if the earlier terms vanish this is immediate. Otherwise their sum is at most $2^{n-1}/3$ by induction and the final term is at most $2^n/9$. Thus $x>2^n$ gives $W_{n+1}<4/3$. The input cutoff in the crossing formula is automatic.

If $T^n x$ is off all cycles, the departures through date $n$ are distinct and avoid one. By [[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]], $W_{n+1}<29/20$. Every crossing under consideration therefore has $T^n x$ already on a cycle.

Fix $C$ with $P=P_C$ and $\lambda=\lambda_C$. Its lap factor $R=2^{P\lambda}$ is greater than one by the odd factors. For each $x$ entering $C$ let $\tau$ be its first entrance date. Extend $W_i(x)$ from $i\ge\tau$ to all integers by $\widetilde W_{i+P}=R\widetilde W_i$. This is well defined and nondecreasing. The pre-entry states are distinct and avoid one, so $W_\tau<29/20$. For $n<\tau$ both actual and extended products at $n+1$ are at most $W_\tau$. Neither can give a crossing.

For each residue $b$ set $d_x(b)=\log_2\widetilde W_b-b\lambda$, independent of the representative. Put
$$
 F_{C,b}(s)=\sum_{x\to C}\frac1x
 [d_x(b)\le s<\lambda+d_x(b+1)] .                           \tag{4}
$$
Taking $b=n\bmod P$, $s=\log_2 w-n\lambda$ shows the equality in (2), with the exact ties indicated. In the variable $2^{s+b\lambda}$ each interval has rational endpoints $\widetilde W_b,\widetilde W_{b+1}$.

Take $r\in[0,P)$ representing $b-\tau$. Then
$$
 \lambda+d_x(b+1)=\log_2 W_{\tau+r+1}(x)-(\tau+r)\lambda
 < \log_2(29/15)-\tau\lambda.
$$
Indeed the departures through the first $r+1$ sites of the lap and the pre-entry segment are distinct. Their odd inputs other than one give product below $29/20$ by L13889, and the possible departure from one costs $4/3$. Here the distinct odd product bound applies up to the first visit to one since no further odd departure is possible without repetition. On $s\ge-A$ this bounds $\tau$ for every contributing term. Each point has at most two parents, so only finitely many terms occur there. This proves the local description and the upper cutoff.

## A signed expression

For a fixed $C,n,w$ let $D_i(y)=[y\to C][W_i(y)>w]$ with the level held fixed at both dates. Write
$$
 h(y)=\frac{3[y\equiv2\bmod3]}{2y-1}-\frac1{2y}.
$$
By (3) we can sum over all positive starts. The even inputs at date $n+1$ contribute half the previous sum. Substituting $y=Tx$ on the odd inputs gives
$$
 B_n(C,w)=\sum_y h(y)D_n(y)
 +\sum_{x\ {\rm odd}}\frac{D_{n+1}(x)-D_n(Tx)}x .             \tag{5}
$$
The two tails beyond $Y$ in (5), summed in absolute value over cycles **after** summing the sources within each cycle, are $O_A((\log(2Y))^{-A})$ for each fixed $A>0$. This holds uniformly for separate choices $n_C,w_C$ in each coordinate. It suffices to work on finitely many cycles and multiply each coordinate by an arbitrary sign.

## A different cutoff on each fiber

On a source octave $[X,2X)$ put $m=\lfloor(\log_2 X)/2\rfloor$. We can restrict to sufficiently large dyadic $X$ and allow subintervals of the octave. For $n_C<m$ all the relevant tests vanish by (3). On the other components the pair $(T^m y,J_m(y))$ determines the cycle if any, hence the selected date $n_C$ and the later pair $(z,j)=(T^{n_C}y,J_{n_C}(y))$. On this earlier fiber the test in the first sum is a prefix
$$
 y<q,\qquad q=\frac{2^{n_C}z}{3^j w_C}.
$$
The cycle sign is constant there. For the odd error use $y=Tx=(3x+1)/2$. The two indicators are $[y-1/2<q]$ and $[y<q]$. Thus at most one integer $y$ per earlier fiber contributes to the error. Here $x$ in the octave gives $y$ in a comparable range.

Except for $O(X^{1-\delta})$ integers $y$ in these ranges, $J_m(y)\le .55m$ for some absolute saving $\delta>0$ in the exceptional count. This follows by covering by full periods of $2^m$ starts and applying the binomial tail bound to the parity words. On the remaining inputs the affine formula gives
$$
 T^m y\ll X3^{.55m}2^{-m}+(3/2)^m\ll X^{.94}.
$$
Hence these inputs give $O(X^{.95})$ earlier pairs including the count. This proves a power saving on the octave in the odd error.

For the first sum replace $h(y)$ by $(3[y\equiv2\bmod3]-1)/(2y)$ at a total cost $O(1/X)$. In each fiber decompose its allowed interval into full dyadic intervals down to length $2^{\lfloor .03\log_2 X\rfloor}$ and at most two shorter remainders. For a full interval $I$ use the mark that assigns the cycle sign to every fiber whose decomposition includes $I$ and zero to the others. This mark is constant on the earlier fibers. Use all inputs here, without the restriction on $J_m$.

The centered residue is a sum of two nontrivial characters modulo three with fixed coefficients. On any prefix of $I$ of length $D\ge\sqrt{|I|}$ apply L13897 (3) at the common date $m\ge .4\log_2 D$ for large $X$. Shorter sums cost $O(\sqrt{|I|})$. Partial summation against $1/(2y)$ bounds the contribution of $I$ by $O_B(|I|(\log X)^{-B}/X)$ for each $B>0$. At each scale distinct full intervals are disjoint. Sum over $O(\log X)$ scales. The remainders cost $O(X^{-.02}+X^{-\delta})$ by the earlier pair count and a trivial estimate on exceptional inputs. Summing octaves with $B>A+2$ proves both asserted tail estimates.

## All phases and offsets

Put $\delta_x=\log_2(1+1/(3x))$ for odd $x$ and form the finite functions
$$
 H^Y_{C,b}(s)=\sum_{\substack{y\le Y\\ y\to C}} h(y)[s<d_y(b)]
 +\sum_{\substack{x\le Y,\ x\ {\rm odd}\\ x\to C}}
 \frac{[d_{Tx}(b)\le s<d_{Tx}(b)+\delta_x]}x .               \tag{6}
$$
On any finite selection of cycles fix phases and real offsets separately. In each coordinate take $n_C$ sufficiently large in its prescribed residue that $w_C=2^{n_C\lambda_C+s_C}\ge29/20$ and all the finite terms have reached their cycle by the chosen dates. The truncated right side of (5) is (6) because $W_{n+1}(x)=2^{\delta_x}W_n(Tx)$ on odd starts. Its left side equals (4). Optimizing in the chosen phases and offsets, then exhausting the cycles, gives
$$
 \sum_C\sup_{b,s}|F_{C,b}(s)-H^Y_{C,b}(s)|
 \ll_A(\log(2Y))^{-A}.                                      \tag{7}
$$
Only finitely many cycles occur in (6), proving summability in (2).

At $s\to-\infty$ the second sum in (6) vanishes and the first tends to the truncated sum of $h$ on the basin. For a fixed $C$ put $H(u)=\sum_{x\le u,\ x\to C}1/x$ and $v=(2Y-1)/3$. Substituting the odd parent and using invariance of the basin under $T$ gives
$$
 \sum_{y\le Y,\ y\to C} h(y)
 =\tfrac12\big(H(v)-H(v/2)\big)+\tfrac12\big(H(v)-H(Y)\big)
 \to \tfrac12p_C\big(\ln2+\ln(2/3)\big)=cp_C.
$$
Both differences concern intervals of fixed limiting ratio. Partial summation using the natural density from L13778 suffices. Taking $Y$ to infinity in (7) gives the limit at the negative end. The two end limits, the finite number of phases on each cycle and summability in (2) now give (1) by dominated convergence.

For the two levels on either side of a fixed slope the two indicators in (1) cancel eventually at each other fixed slope. Their difference is one at the selected slope. The ordinary slope is unique because at an odd departure the multiplier $3+1/x$ is at most four, with equality only at one. Multiplying over a lap gives $2^{P_C}\le 4^{P_Cr_C}$ and equality requires the ordinary cycle.

Even without ties, bounded offsets cannot replace diverging separation in (1). At large even dates the start one crosses $w=(4/3)^{(n+1)/2}$, since $W_n(1)=(4/3)^{n/2}$. Its contribution is one whereas the indicator on the ordinary cycle is zero.
