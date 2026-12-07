---
name: theory/g2_divergence/L13597_tame_depth_phase_transition/_proof
desc: |
  Self-contained proof of L13597: inductive trapping for tame-depth
  B = 1 (yielding ACT_C and reach-1 on positive T-orbits) and explicit
  recursive construction of the B = 2 countermodel word w* separating
  CT and H2_1 from ACT_C.
tags: []
sources: []
created: 2026-12-07T09:15:13Z
updated: 2026-12-07T09:33:28Z
---

# theory/g2_divergence/L13597_tame_depth_phase_transition/_proof

[[theory/g2_divergence/L13597_tame_depth_phase_transition/_index|..]]

***

Write $H(t) := O(t)\log_2 3 - t$, so $t \in T_{0,W}(w) \iff H(t) \le W$,
and $B_t := 3 a_t - 2 t$.

## Proof of clause (a) (sharp $B = 1$ trapping)

Define a strictly increasing sequence $t_1 = s_0 < s_1 < s_2 < \cdots$
in $T_{0,W}(w) \cap [t_0, \infty)$ inductively. By hypothesis,
$s_0 = t_1 \in T_{0,W}(w)$ and $s_0 \ge t_0$. Given
$s_k \in T_{0,W}(w)$ with $s_k \ge t_0$:

- If $w_{s_k} = 0$, put $s_{k+1} := s_k + 1$. Then
  $H(s_{k+1}) = H(s_k) - 1 < H(s_k) \le W$, so
  $s_{k+1} \in T_{0,W}(w)$ and $a_{s_k} = 0 \le 1$.

- If $w_{s_k} = 1$, then $s_k \in T_{0,W}(w) \cap [t_0, \infty)$ forces
  $a_{s_k} \le 1$, hence $a_{s_k} = 1$, so $w_{s_k + 1} = 0$ (giving
  $a_{s_k + 1} = 0 \le 1$). Put $s_{k+1} := s_k + 2$. Then
  $$H(s_{k+1}) = H(s_k) + \log_2 3 - 2 < H(s_k) \le W$$
  (since $3 < 4$), so $s_{k+1} \in T_{0,W}(w)$.

Because $s_{k+1} - s_k \in \{1, 2\}$ and whenever $s_{k+1} = s_k + 2$
the skipped index $s_k + 1$ has $w_{s_k + 1} = 0$ and $a_{s_k + 1} = 0$,
every $t \ge t_1$ satisfies $a_t \le 1$, and every index $t \ge t_1$
with $w_t = 1$ lies in $\{s_k : k \ge 0\} \subseteq T_{0,W}(w)$.

Now suppose $w$ has infinitely many $1$'s. Given any $K \ge 0$, pick
$r \ge \max(K, t_1 + 1)$ with $w_r = 1$. Since $r - 1 \ge t_1$ has
$a_{r-1} \le 1$, we must have $w_{r-1} = 0$, so $r$ is an anchor with
$a_r = 1$. Because $a_j \le 1$ for all $j \ge r$,
$B_j \le 3 - 2j \to -\infty$, so $B_j$ attains its maximum over
$j \ge r$ at some $u \ge r$. Every $j > r$ with $w_j = 0$ has
$B_j = -2j < 3 - 2r = B_r \le B_u$, so $w_u = 1$ and $a_u = 1$; since
$u - 1 \ge r - 1 \ge t_1$ has $a_{u-1} \le 1$, $w_{u-1} = 0$, so $u$ is
a pd anchor. Moreover, for every $s \ge 0$ after exit $e(u) = u + 1$,
$B_{e(u)+s} \le B_u = 3 - 2u$ gives $3 a_{e(u)+s} - 2s \le 5$, so
$Q_u \le 5$. Because $w_u = 1$ and $u \ge t_1$, we also have
$u \in T_{0,W}(w)$. As $K \ge 0$ is arbitrary,
$C^{(i)}_1(w) \cap T_{0,W}(w)$ is infinite for $i = 1, 2, 3$, giving
$\mathrm{ACT}_{C^{(i)}}(w)$ with $V = 1$ and the same width $W$.

Finally, if $w$ is the parity word of a positive integer shortcut
$T$-orbit $x_t = T^t(n)$, then $a_t \le 1$ for all $t \ge t_1$ means
that every even $x_t$ satisfies $x_{t+1} = x_t / 2 < x_t$, while every
odd $x_t > 1$ has $x_{t+1} = (3 x_t + 1)/2$ even and therefore
$x_{t+2} = (3 x_t + 1)/4 < x_t$. By descent on $\mathbb{Z}_{\ge 1}$,
$x_t$ hits $1$ in finitely many steps (in particular $\mathrm{EP}(n)$
holds without `L683`).

## Proof of clause (b) (sharp $B = 2$ countermodel)

Put $\delta := 2\log_2 3 - 3 = 0.169925001... \in (\frac{1}{6}, \frac{1}{5})$
(exact checks: $3^{12} = 531441 > 524288 = 2^{19}$ gives $\delta > 1/6$,
and $3^{10} = 59049 < 65536 = 2^{16}$ gives $\delta < 1/5$). Construct
$w^* = W_1 W_2 W_3 \cdots$ recursively starting from $t_1 := 0$
($H(t_1) = 0$): given epoch start $t_m$ with height $H(t_m)$, set
$$W_m := 0^{K_m}\, (110)^{s_m}\, 1^{L_m}\, 0\, (10)\, (110)^{r_m},$$
with positive integer parameters
$$K_m := \max\bigl(1,\, \lceil H(t_m) \rceil + 1\bigr), \qquad s_m := 6(m + 2), \qquad L_m := K_m + 2 s_m + 3, \qquad r_m := \lceil H(p_m) \rceil + 2,$$
where the epoch landmarks are
$$z_m := t_m + K_m, \qquad u_m := z_m + 3 s_m, \qquad p_m := u_m + L_m + 1, \qquad t_{m+1} := p_m + 2 + 3 r_m.$$

Here $u_m$ starts $1^{L_m}$, $p_m$ is the `1` of the isolated `10`
block, and $t_{m+1}$ starts epoch $m + 1$. We verify by induction on
$m \ge 1$ that $H(t_{m+1}) > m$ and check all claimed properties:

1. **Tameness ($\mathrm{CT}$) and $H(z_m) \in [-2, -1]$.** Since
   $K_m \ge \lceil H(t_m) \rceil + 1 \ge H(t_m) + 1$, we have
   $H(z_m) = H(t_m) - K_m \le -1 < 0$, so $z_m \in T_{0,0}(w^*)$ for
   every $m \ge 1$ and $T_{0,0}(w^*)$ is infinite. On the lower side,
   at $m = 1$ we have $H(t_1) = 0$, $K_1 = 1$, and $H(z_1) = -1 \ge -2$;
   for $m \ge 2$, the induction hypothesis $H(t_m) > m - 1 \ge 1$ gives
   $K_m = \lceil H(t_m) \rceil + 1 < H(t_m) + 2$, whence $H(z_m) > -2$.

2. **Height separation on $[u_m, t_{m+1})$.** Across $(110)^{s_m}$,
   height increases by $\delta s_m$, so using $\delta > 1/6$ and
   $H(z_m) \ge -2$ gives
   $$H(u_m) = H(z_m) + \delta s_m > -2 + \frac{1}{6} \cdot 6(m + 2) = m.$$

   Note that $L_m = K_m + 2 s_m + 3 \ge 1 + 2 \cdot 18 + 3 = 40$, and
   each `1` adds $\log_2 3 - 1 = 0.584962500... > 0.58$, so height rises
   strictly across $1^{L_m}$ to
   $H(u_m + L_m) > m + 0.58 L_m > m + 23$. Across $0(10)(110)^{r_m}$,
   the minimum height occurs at $p_m + 2$ (after `010`, before
   $(110)^{r_m}$ whose every partial step has height at least its start
   height), where
   $$H(p_m + 2) = H(u_m + L_m) - 1 + (\log_2 3 - 2) > m + 23 - 2 = m + 21 > m.$$

   Hence $H(t) > m$ for every $t \in [u_m, t_{m+1})$, and in particular
   $H(t_{m+1}) > m$ (closing the induction on $m$). Note also that
   $H(p_m) > m \ge 1$, so $r_m = \lceil H(p_m) \rceil + 2 \ge 4$.

3. **Elimination of all pd times in $[t_m, u_m)$.** Every
   $t \in [t_m, u_m)$ lies inside $0^{K_m}(110)^{s_m}$ (followed by
   $1^{L_m}$ after a `0` at $u_m - 1$), so $a_t \le 2$ and
   $u_m - t \le K_m + 3 s_m$. Since $a_{u_m} = L_m = K_m + 2 s_m + 3$,
   $$B_{u_m} - B_t = 3(L_m - a_t) - 2(u_m - t) \ge 3(K_m + 2 s_m + 1) - 2(K_m + 3 s_m) = K_m + 3 > 0.$$

   Thus $\neg\mathrm{pd}(t)$ for every $t \in [t_m, u_m)$. Combined with
   $H(t) > m$ on $[u_m, t_{m+1})$, for any fixed $W \in \mathbb{R}$,
   putting $m_0 := \lceil \max(W, 0) \rceil + 1$ guarantees that every
   $t \in T_{0,W}(w^*)$ with $t \ge t_{m_0}$ lies in $[t_m, u_m)$ for
   some $m \ge m_0$, and therefore satisfies $a_t \le 2$ and
   $\neg\mathrm{pd}(t)$. Consequently
   $T_{0,W}(w^*) \cap \{t \ge 0 : \mathrm{pd}(t)\} \subseteq [0, t_{m_0})$
   is finite for every $W \in \mathbb{R}$.

4. **Depth-$1$ pd anchors $p_m$ with exact clearance $Q_{p_m} = 4$
   ($\mathrm{H2}_1$).** Each $p_m$ is preceded by `0` and followed by
   `0`, so $p_m$ is an anchor of depth $a_{p_m} = 1$. Since
   $\log_2 3 - 2 < 0$ and $\delta < 1/5$,
   $$H(t_{m+1}) = H(p_m) + (\log_2 3 - 2) + \delta r_m < H(p_m) + \frac{1}{5} r_m.$$

   Because $H(t_{m+1}) > m \ge 1$,
   $K_{m+1} = \lceil H(t_{m+1}) \rceil + 1 < H(t_{m+1}) + 2 < H(p_m) + \frac{1}{5} r_m + 2$.
   Using $u_{m+1} - p_m = 2 + 3 r_m + K_{m+1} + 3 s_{m+1}$,
   $L_{m+1} = K_{m+1} + 2 s_{m+1} + 3$, and $r_m \ge H(p_m) + 2$,
   $$B_{u_{m+1}} - B_{p_m} = 3(L_{m+1} - 1) - 2(u_{m+1} - p_m) = K_{m+1} - 6 r_m + 2 < H(p_m) + 4 - \frac{29}{5} r_m \le -\frac{24}{5} H(p_m) - \frac{38}{5} < 0.$$

   Also $B_{p_m} = 3 - 2 p_m < 3 L_m - 2 u_m = B_{u_m}$ (as $L_m \ge 40$
   and $p_m > u_m$), so the sequence
   $B_{u_1} > B_{p_1} > B_{u_2} > B_{p_2} > \cdots$ is strictly
   decreasing.

   Now take any $t > p_m$:

   - If $t = p_m + 1$, then $a_t = 0$, so
     $B_t - B_{p_m} = -3 - 2 = -5 < 0$.

   - If $t \in [p_m + 2, t_{m+1})$, then $t$ lies in $(110)^{r_m}$, so
     $a_t \le 2$ and $t - p_m \ge 2$, giving
     $B_t - B_{p_m} \le 3(2 - 1) - 4 = -1 < 0$ (with equality at
     $t = p_m + 2$, where $a_{p_m + 2} = 2$).

   - If $t \in [t_n, t_{n+1})$ for some $n \ge m + 1$: on
     $[t_n, u_n)$ we already proved $B_t < B_{u_n} < B_{p_m}$; on
     $[u_n, u_n + L_n)$ the run law gives
     $B_t = B_{u_n} - 5(t - u_n) \le B_{u_n} < B_{p_m}$; and on
     $[u_n + L_n, t_{n+1})$ we have $a_t \le 2$ and $t - p_m \ge 2$, so
     $B_t - B_{p_m} \le -1 < 0$.

   Hence $B_t \le B_{p_m} - 1$ for every $t > p_m$. Thus
   $\mathrm{pd}(p_m)$ holds for every $m \ge 1$ with $a_{p_m} = 1$
   (establishing $\mathrm{H2}_1(w^*)$), and at exit $e(p_m) = p_m + 1$
   the clearance
   $$Q_{p_m} = \max_{t \ge p_m + 1} \bigl(B_t + 2(p_m + 1)\bigr)$$
   is bounded above by $(B_{p_m} - 1) + 2(p_m + 1) = (3 - 2 p_m - 1) + 2 p_m + 2 = 4$
   and attained at $t = p_m + 2$ ($a_{p_m+2} = 2$), giving
   $Q_{p_m} = 4 \le 5$. $\square$
