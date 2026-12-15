---
name: theory/g2_divergence/L13884_joint_images_of_affine_inputs/_proof
desc: |
  Transfer the count at future minima to intervals at arbitrary
  origins by cancelling the translate in signed differences.
  One coordinate then bounds the parameter range for all the others.
tags: []
sources: []
created: 2026-12-15T06:16:09Z
updated: 2026-12-15T06:16:09Z
---

# theory/g2_divergence/L13884_joint_images_of_affine_inputs/_proof

[[theory/g2_divergence/L13884_joint_images_of_affine_inputs/_index|..]]

***

Use the notation of the [[theory/g2_divergence/L13884_joint_images_of_affine_inputs/_index|statement]].

## One interval at an arbitrary origin

Write $P_u(x)=(J_u(x),T^u x)$. Equality of $P_u$ persists at every later common date. Let $I_C(m)$ maximize the number of distinct $P_{Cm}$ over intervals of $2^m$ consecutive positive integers. The maximum exists since the counts are integers between $1$ and $2^m$. Put
$$
 \alpha_C=\limsup_{m\to\infty}m^{-1}\log I_C(m),\qquad
 \alpha=\lim_{C\to\infty}\alpha_C .
$$
The limit over positive integers exists by persistence. Suppose $\alpha>\gamma$. Take $C_j\to\infty$ and $m=m_j\to\infty$ realizing $2^{(\alpha+o(1))m}$ distinct pairs at $C_jm$ in one interval for each $j$. Keep one start for each pair.

For each start write $L_u=3^{J_u}2^{-u}$ and $W_u=T^ux/L_u$. The recursion gives
$$
 W_{u+1}-W_u=\frac{\mathbf1_{\{T^ux\ {\rm odd}\}}}{3L_u}.
 \tag{1}
$$
Fix $A>0$ and $0<\eta<1$. At the first $u\le Am$ with $L_u\le 2^{-\eta m}$, every earlier multiplier exceeds $L_u$. Hence $0\le T^ux-L_ux\le u/3$. Group these starts by $u,J_u$. Within a group the images have diameter at most $2^{(1-\eta)m}+Am/3$. For large $m$ they fit in $2^{m'}$ consecutive positive integers with $m'=\lceil(1-\eta/2)m\rceil$.

Choose a fixed $C'$ with $(1-\eta/2)\alpha_{C'}<\alpha$. Each group has at most $I_{C'}(m')$ members. Indeed $C_jm-u\ge C'm'$ eventually, and equality of the pairs from the new starts at $C'm'$ would give equal final pairs because $J_u$ is fixed. The $O_A(m^2)$ groups together have strictly smaller exponential rate.

Delete them. The linear interpolants through $(u/m,m^{-1}\log L_u)$ start at zero and have slopes $-1$ or $\lambda-1$. On $[0,A]$ they stay above $-\eta-O(1/m)$. Cover them by finitely many uniform balls of radius $\eta$ and retain a largest part. Taking integer $A\to\infty$ and $\eta\downarrow0$ sufficiently slowly costs $o(m)$ bits in total. Indeed for each fixed choice the deletion removes a vanishing fraction and the covering number is independent of $m$. By compactness on successive bounded intervals a subsequence has a common limit $F$ with
$$
 F(0)=0,\qquad F\ge0,\qquad
 -v\le F(t+v)-F(t)\le(\lambda-1)v\quad(t,v\ge0).
$$
Uniformly on the retained family for $u/m$ in each compact interval,
$$
 m^{-1}\log L_u=F(u/m)+o(1),\qquad W_u=x+O(2^{o(m)}).
 \tag{2}
$$
The second estimate sums (1).

### Transfer of the future minima count

Use [[theory/g2_divergence/L13799_occupation_at_future_minima/_proof|the proof of L13799, §§1 and 3 to 6]]. The equation numbers in this subsection other than (1) and (2) refer to that proof. We give the hypotheses for that count explicitly since an image estimate starting at one alone would not suffice.

* The observation schedule in §3 uses only the displayed conditions on $F$. For fixed large $K$ take $b=K^{-2}$, $\epsilon=b^3$, $s_1=0$ and $s_{i+1}\ge s_i+b$ with $F(s_{i+1})\le\inf_{t\ge s_i+b}F(t)+\epsilon$. Put $g_i=\inf_{t\ge s_i}F(t)$. In particular $F(t)\ge g_{i+1}-\epsilon$ throughout the gap after each window. With $\rho=13/24$ and $\omega=11/24$, take the first positive multiple $n$ of $24K$ satisfying $\rho nb\ge1+\omega g_{n+1}+K^{-1/2}$. Fix all times through $s_{n+1}$ before increasing $m$. With $D=g_{n+1}$, the schedule gives $\rho nb=1+\omega D+O(K^{-1/2})$ and $nb=O(1)$.
* At $r_i=\lfloor ms_i\rfloor$ fix counts $a_i=J_{r_i}$ through $i=n+1$ and, for $i\le n$, counts $k_i$ in the next $B=\lfloor bm\rfloor$ steps. This costs $o(m)$ bits. The residue of $T^{r_i}x$ modulo $2^B$ determines these $B$ parities. With $a_i$ fixed, (1) determines the normalized increment over the window from the same residue. Thus the rounded increment in §4 costs no extra symbols. Equations (1) and (2) give exactly the source proof's (5), so its error estimate (8) applies also across the gaps.
* In §5 the coordinates $X_i$ are signed combinations of $W_{r_i}$, either a difference or a difference of differences. The coefficients sum to zero. Writing $x=q+u$ with a common $q$ and $0\le u<2^m$ therefore gives $|X_i|\le2^{m+1}+O(2^{o(m)})$. This cancels the origin **before** clearing denominators. At every observed slot with vanishing symbol combination, $X_i\in 2^{r_i+B}3^{-a_i}\mathbb Z$ since the actual states have vanishing residue combination and a common multiplier. The bound on $X_j-X_i$ in the source proof's (10) uses increments only.

These are all the size and divisibility inputs to the separation argument. In particular clearing $3^{\max a_i}$ costs at most $2^{O_{F,K}(m)}$ in height. The coordinate forms at two and three, successive differences and last coordinate at infinity, and the negative margin in (11) are unchanged. The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]] applies in fixed dimension. In the elimination (12) the next surviving denominator exponent before merging groups is at least $a_{i+1}$ when deleting $i$. Thus the increase in the logarithmic bound is at most
$$
 r_i+B-\lambda a_{i+1}+mg_{i+1}+o(m)\le o(m)
$$
by (2) and the spacing of the times. No absolute state size enters elimination, propagation of zero coordinates or the completion count (13).

Consequently the graph in §6 still has one edge per retained start. Vanishing at the first observed time identifies the start since $r_1=0$. Apply the same projection count with the order twelve correlation estimate in §1 from [[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|L13630(b,c)]]. Its input $\lambda k_i/m=b+F(s_i+b)-F(s_i)+o(1)$ follows from (2). Including the cost of the fixed slots, §6 gives
$$
 \alpha\le nb(f-a)-aD+O(K^{-1}+n\epsilon)
 \le \gamma+(\omega\gamma-a)D+O(K^{-1/2}).
$$
Since $\omega\gamma<a$ and $D\ge0$, letting $K$ increase gives a contradiction. Thus for each $s_0>\gamma$ some integer $C$ has $\alpha_C<s_0$. For large $m$, uniformly over origins and $h\ge Cm$, the pair count is at most $2^{s_0m}$.

## From one coordinate to many

Fix an integer $1\le B\le\min_i h_i$. Let $M$ be the largest number of ordinary pairs $P_B$ on any one coordinate range. Put $H=eB(B+1)/2$. We show the number of joint records is at most
$$
 H^r+r(B+1)M\big(H+(B+1)(B+3)\big)^{r-1}. \tag{3}
$$
Constant coordinates can be omitted since the bound increases with $r$ for fixed $M$. If all are constant there is one record. Henceforth every $v_i$ is nonzero.

For any coordinate entering its marked set at $u<B$, record the first such $u$, site and odd count to entry. These give at most $H$ choices and determine the entire requested record. All other coordinates follow $T$ through time $B$, even if they first enter at $B$. Call them intact. If none are intact the cost is at most $H^r$.

For each intact coordinate set
$$
 D_{i,u}=u-\lambda J_u(x_i),\qquad L_i^*=\max_{0\le u\le B}D_{i,u}.
$$
Choose an intact $j$ minimizing $L_i^*-\log|v_i|$. Fix $j$, $d=\lfloor L_j^*\rfloor$ and $P_B(x_j)$ at cost at most $r(B+1)M$. This determines its record. By (1),
$$
 2^{D_{i,u}}T^ux_i=x_i+\tfrac13
          \sum_{w<u,\ T^wx_i\ {\rm odd}}2^{D_{i,w}} .
$$
For $j$ at $B$ the left side is fixed. The sum including its factor lies between zero and $(2B/3)2^d$. Allowing for the floor, the parameter diameter is at most $(1+(2B/3)2^d)/|v_j|$.

For any other intact $i$ let $p=\max(0,d+\log|v_i/v_j|)$. By minimality of $j$ the first $u$ with $D_{i,u}\ge p$ occurs by $B$. If $p=0$ then $u=0$. Otherwise $p\le D_{i,u}<p+1$ because upward steps have size one. Thus $u$ fixes the count since $\lambda>1$. The initial integers have diameter at most $1+(1+2B/3)2^p$ by the parameter bound. All earlier deficits are below $p$, so at fixed $u$ the stopped states have diameter at most
$$
 2^{-p}\big(1+(1+2B/3)2^p+(B/3)2^p\big)\le B+2.
$$
The stopped pair determines the record because no marked site occurred earlier. This costs at most $(B+1)(B+3)$ choices per intact coordinate. Allowing entry records as well proves (3).

Choose $\gamma<s_0<s$ and $B=Cm$ from the one-interval result. Each range fits in $2^m+1$ consecutive positive integers, so $M\le2\cdot2^{s_0m}$. The logarithm of (3) is at most $s_0m+2r\log m+O_{s_0,e}(r+\log m)$. Taking $c=(s-s_0)/4$ suffices.
