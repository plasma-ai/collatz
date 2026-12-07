---
name: theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause/_proof
desc: |
  Proof of L13602: inline distinct-carries lemma via L328, sharp
  repeated-column floor up to h_crit = 1/(1 + alpha), and complete
  repeated-block floor for r >= 5 in additive-B' form.
tags: []
sources: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-07T10:07:22Z
---

# theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause/_proof

[[theory/g2_divergence/L13602_sharp_repeated_column_and_block_cone_clause/_index|..]]

***

Use $\alpha_- := 1054/665 < \alpha < 485/306 =: \alpha_+$ and
$\delta_- := 389/665 < \delta < 179/306 =: \delta_+$.

## Proof of clause (a) (distinct positive integer carries)

1. **Positive integers and recurrence.** Every term in columns
   $i + 1, \dots, R$ has weight $\ge W_{i+1}$ with $W_{i+1} < P'$, and
   $Z + S(q^d, 2^{d'}) \in 2^{P'}\mathbb{Z}_{(2)}$. Thus
   $\Sigma_i \in 2^{W_{i+1}}\mathbb{Z}_{(2)}$, and clearing $3^{A_i}$
   gives $3^{A_i}\Sigma_i \in \mathbb{Z}_{>0}$, so
   $H_i = 3^{A_i}\Sigma_i / 2^{W_{i+1}} \in \mathbb{Z}_{\ge 1}$
   (likewise $H_0 = Z/2^{W_1} \in \mathbb{Z}_{\ge 1}$). Since column $i$
   has value $C_i 2^{W_i}/3^{A_i}$, substituting
   $\Sigma_i = \Sigma_{i-1} + C_i 2^{W_i}/3^{A_i}$ and multiplying by
   $3^{A_i}/2^{W_i}$ gives
   $$3^{A_i - A_{i-1}} H_{i-1} + C_i = 2^{W_{i+1} - W_i} H_i \qquad (1 \le i < R).$$

2. **Relative defect bound.** Because second exponents increase strictly
   across terms, every second exponent $u$ in column $i$ satisfies
   $u_{\min}(i) \le u \le u_{\min}(i + 1) - 1$. Setting
   $\Delta u_i := u_{\min}(i + 1) - u_{\min}(i) \ge 1$ gives
   $C_i \le 2^\beta \sum_{j=0}^{\Delta u_i - 1} 2^{d' j} < 2^{\beta + d' \Delta u_i}$.
   Since $W_{i+1} - W_i = (A_{i+1} - A_i) + d' \Delta u_i \ge d + d' \Delta u_i$
   and $H_i \ge 1$, putting $\varepsilon_i := C_i / (2^{W_{i+1} - W_i} H_i)$
   gives $0 < \varepsilon_i < 2^{\beta - d} \le 2^{-9d/10}$. Multiplying
   $3^{A_i - A_{i-1}} H_{i-1} / (2^{W_{i+1} - W_i} H_i) = 1 - \varepsilon_i$
   over $a' < i \le b'$ and applying Bernoulli's inequality yields
   $$\frac{3^{A_{b'} - A_{a'}} H_{a'}}{2^{W_{b'+1} - W_{a'+1}} H_{b'}} = \prod_{i=a'+1}^{b'} (1 - \varepsilon_i) =: 1 - \varepsilon_{a', b'}, \qquad 0 < \varepsilon_{a', b'} < R \cdot 2^{-9d/10}.$$

3. **Pairwise distinctness.** Suppose $H_{a'} = H_{b'}$ for some
   $0 \le a' < b' < R$. Put $k_0 := A_{b'} - A_{a'} \in [0, d^2]$ and
   $s_0 := W_{b'+1} - W_{a'+1} \ge 1$. Then
   $0 < 1 - 3^{k_0}/2^{s_0} = \varepsilon_{a', b'} < (d + 1) 2^{-9d/10}$.
   If $k_0 = 0$ (which occurs when $a' = 0$, $b' = 1$, and $l_1 = 0$),
   then $\varepsilon_{a', b'} = 1 - 2^{-s_0} \ge 1/2$, contradicting
   $(d + 1) 2^{-9d/10} < 1/2$ for $d \ge 5000$. Otherwise
   $k_0 \in [d, d^2]$, and by
   [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
   $\lambda := s_0 - \alpha k_0 > 1 / (360 k_0^{13.3})$, so
   $1 - 2^{-\lambda} \ge \min(1/2,\, \lambda/2) \ge \min(1/2,\, 1/(720 d^{26.6}))$.
   At $d = 5000$, $720(d + 1) d^{26.6} < 2^{349} \ll 2^{4500}$, and
   $\frac{d}{dd}(\frac{9 \ln 2}{10} d - 27.6 \ln d) > 0.61 > 0$ for all
   $d \ge 5000$, so $720(d + 1) d^{26.6} < 2^{9d/10}$ for all $d \ge 5000$,
   a contradiction.

## Proof of clause (b) (sharp repeated-column floor)

Note $B/P \le 251/250000 = 0.001004$ and
$(\log_2 r)/P \le (\log_2 101)/500000 < 1/50000$. By the cone, each
column has value $< 2^{\beta + 1} Z$, so
$0 < Z + S(q^d, 2^{d'}) < r \cdot 2^B Z$; clearing $3^{A + (r - 1)k}$
gives
$$P \le z + B + \log_2 r + \alpha\bigl(A + (r - 1) k\bigr). \tag{1.1}$$

Every term has weight $\ge A + s$, so $2^{\min(P, A+s)} \mid Z$. Assume
$A + s \le z < P$ (otherwise $z \ge P$ trivially). For $r = 1$, (1.1)
gives $P \le (1 + \alpha) z + B$, so $z > 0.385 P$ (and $z \ge P - B$
when $A = 0$). Assume $r \ge 2$ below.

**Step 1 bound.** Terms after column $0$ have weight
$\ge A + s + k + t$, so $2^{\min(P, A+s+k+t)} \mid 3^A(Z + U) < 3^A 2^B Z$
(where $U = C 2^s q^A$). If $A + s + k + t \ge P$, then
$P \le (1 + \alpha) z + B$ (or $z + B$ if $A = 0$), stronger than all
claims; assume $A + s + k + t < P$, giving
$$k + t \le z + \delta A - s + B \le z + \delta A + B. \tag{1.2}$$

**Telescoping and killing $L_0 = 0$.** Set $L_0 := Z(1 - v) + U$.
Multiplying $Z + S(q^d, 2^{d'}) \in 2^P \mathbb{Z}_{(2)}$ by the
$2$-adic unit $1 - v$ gives
$L_0 \in 2^{\min(P, W)} \mathbb{Z}_{(2)}$ where
$W := A + s + (r - 1)(k + t)$. If $L_0 = 0$, then $U = Z(v - 1) > 0$,
so $v > 1$ and $J_1 := 2^{k+t} - 3^k > 0$. Clearing denominators gives
$C 2^{s+A} 3^k = Z 3^A J_1$, so $J_1 \mid C$ (as $\gcd(J_1, 6) = 1$).
Since $C < 2^{\beta + t}$, we get
$0 < 1 - 3^k/2^{k+t} = J_1/2^{k+t} < 2^{\beta - k} \le 2^{-9k/10}$,
contradicting `L328` ($1 - 3^k/2^{k+t} \ge \min(1/2,\, 1/(720 k^{13.3}))$)
for $k \ge d \ge 5000$. Thus $L_0 \ne 0$.

Putting $J := \max(A, k)$, the nonzero integer $3^J L_0$ is divisible
by $2^{\min(P, W)}$ and satisfies $|L_0| < 2^{B + \max(0, t - \delta k)} Z$,
yielding
$$\min(P, W) < z + \alpha \max(A, k) + \max(0,\, t - \delta k) + B. \tag{1.3}$$

- **Part (3) ($A = 0$).** Here $\max(A, k) = k$, $k + t \le z + B$, and
  $\alpha k + \max(0, t - \delta k) \le \alpha(k + t)$. For $r = 2$,
  (1.1) gives $P \le (1 + \alpha)(z + B) + 1 \implies z > 0.3858 P$;
  for $r = 3$, $P \le (1 + 2\alpha)(z + B) + \log_2 3 \implies z > 0.2388 P$;
  for $r \ge 4$, $W \ge P$ gives $P < (1 + \alpha)(z + B)$, while
  $W < P$ gives $(r - 1 - \alpha)(k + t) < z + B$ and substituting into
  (1.1) yields $P < c(r)(z + B) + \log_2 r$ with
  $c(r) = 1 + \alpha(r - 1)/(r - 1 - \alpha)$.

- **Part (2) ($v \ge 1$, all $r \ge 2$).** Here $t \ge \delta k$. If
  $A \ge k$: $W \ge P$ gives $P < (1 + 2\alpha) z + 2 B$ via (1.2);
  $W < P$ uses $W - (t - \delta k) \ge A + \alpha(r - 1) k$ to get
  $\alpha(r - 1) k < z + \delta A + B$, so (1.1) gives
  $P < (1 + 2\alpha) z + 2 B + \log_2 r$. If $k > A$: $W \ge P$ gives
  $P < (1 + \alpha) z + 2 B$; $W < P$ at $r = 2$ gives
  $P \le (1 + 2\alpha) z + 2 B + 1$, and at $r \ge 3$ adds
  $A + (r - 2)(k + t) < z + B$ to (1.2) to get
  $\alpha(r - 1) k \le (r - 1)(k + t) < 2 z + (\delta - 1) A + 2 B$,
  which in (1.1) yields
  $P < 3 z + 2\delta A + 3 B + \log_2 r \le (1 + 2\alpha) z + 3 B + \log_2 r$.
  Hence $z > 0.239 P$.

- **Part (1) (arbitrary $A$, $v < 1$, all $r \ge 2$).** Here
  $\max(0, t - \delta k) = 0$. If $A \ge k$, (1.3) and (1.1) give
  $P < (1 + \alpha + \alpha^2) z + (1 + \alpha) B + \log_2 r$. If
  $k > A$: $W \ge P$ gives $P < (1 + \alpha^2) z + (1 + \alpha) B$;
  for $W < P$ we have $A + (r - 1 - \alpha) k < z + B$:
  - $r = 2$: $k \le z + \delta A + B$ in (1.1) gives
    $P \le (1 + \alpha + \alpha^2) z + (1 + \alpha) B + 1$;
  - $r \ge 4$: substituting $(r - 1 - \alpha) k < z - A + B$ into (1.1)
    gives $P < (1 + \frac{3\alpha_+}{3 - \alpha_+})(z + B) + \log_2 r$,
    yielding $z > 0.2283 P > 0.195 P$ (and the $A \ge k$ branch gives
    $z > 0.1956 P > 0.195 P$);
  - $r = 3$: combining $A + (2 - \alpha) k < z + B$ and
    $k - \delta A \le z + B$ with positive weights
    $u = \frac{\alpha(2\alpha - 1)}{-\alpha^2 + 3\alpha - 1}$ and
    $v' = \frac{\alpha^2}{-\alpha^2 + 3\alpha - 1}$ yields
    $P < (1 + \frac{\alpha(3\alpha - 1)}{-\alpha^2 + 3\alpha - 1})(z + B) + \log_2 3$,
    certifying $z > 0.1717 P > P/6$.

## Proof of clause (c) (sharp repeated-block floor for $r \ge 5$)

Put $k := d f$, $t := d' q'$, $v := 2^t q^k$, $U :=$ value of
$\mathcal{B}$, and $W := A + s + (r - 1)(k + t)$. Assume
$A + s \le z < P'$. Each column has value $< 2^{\beta + 1} Z$ and
$S$ has at most $M + 1$ columns, so $U < (M + 1) 2^{\beta + 1} Z$,
$Z + S(q^d, 2^{d'}) < 2^{B'} Z$, and clearing $3^{A + r k}$ gives
$$P' \le z + B' + \alpha(A + r k). \tag{2.1}$$

By hypothesis, copy $r - 1$ has a term of first exponent $\le P'/d$, so
$A + (r - 1) k \le P'$, and the cone condition on that term gives
$(r - 1)(t - \delta k) \le z + \delta A + \delta k$. Telescoping
$L_0 := Z(1 - v) + U \in 2^{\min(P', W)}\mathbb{Z}_{(2)}$ gives
$$\log_2 |3^{A + k} L_0| < z + \alpha(A + k) + \max(0,\, t - \delta k) + B'. \tag{2.2}$$

**Step A (Eliminating $L_0 = 0$).** Suppose $L_0 = 0$. Then
$v = 1 + U/Z < 2^{B'}$, so $t - \delta k < B'$ and
$k + t < \alpha(P' - A)/(r - 1) + B'$, hence
$A + s + 2(k + t) < A + s + \frac{2\alpha}{r - 1} P' + 2 B'$.

- If $A + s + \frac{2\alpha}{r - 1} P' + 2 B' \ge P'$, then since
  $1/(1 - 2\alpha_+/(r - 1)) < c_1(r)$ for all $r \ge 5$, the claimed
  additive-$B'$ bounds $P' \le c_1(r) z + C_B(r) B'$ (arbitrary $A, s$)
  and $P' \le C_B(r) B'$ ($A = s = 0$) hold immediately.

- Otherwise $A + s + 2(k + t) < P'$. If $\mathcal{B}$ has only one
  column, clause (b)'s `L328` divisibility $J_1 \mid C$ contradicts
  $L_0 = 0$. If $\mathcal{B}$ has $\ge 2$ columns with
  $a_{\max} < a_{\min} + f$, copies $0, 1, 2$ are column-disjoint and
  $Z + U = Z v$ gives equal carries
  $H_{\mathrm{end}(a_{\max} + f)} = H_{\mathrm{end}(a_{\max})}$
  (weights $< A + s + 2(k + t) < P'$), contradicting clause (a). If
  $a_{\max} = a_{\min} + f$, writing $U_{\min}$ for column $a_{\min}$
  of $\mathcal{B}$ gives
  $\Sigma_{\mathrm{end}(a_{\min} + f)} = (Z + U) + v U_{\min} = v \Sigma_{\mathrm{end}(a_{\min})}$,
  and since the next columns after $a_{\min}$ and $a_{\min} + f$ lie
  in copies $0$ and $1$ at weights differing by $k + t$ and both
  $< A + s + 2(k + t) < P'$, again
  $H_{\mathrm{end}(a_{\min} + f)} = H_{\mathrm{end}(a_{\min})}$,
  contradicting clause (a).

**Step B ($L_0 \ne 0$).** By (2.2),
$\min(P', W) < z + \alpha(A + k) + \max(0, t - \delta k) + B'$.

- *Case 1 ($W < P'$):* Both $t \le \delta k$ and $t > \delta k$ (where
  $(r - 2)\alpha > r - 1 - \alpha$ for $r \ge 5$) yield
  $(r - 1 - \alpha) k < z + \delta A + B'$. Substituting into (2.1)
  gives $P' < c_0(r) z + C_B(r) B'$ when $A = 0$, and
  $P' < c_1(r) z + C_B(r) B'$ for arbitrary $A \le z$.

- *Case 2 ($W \ge P'$):* Substituting $t - \delta k \le (z + \delta A + \delta k)/(r - 1)$
  and $k \le (P' - A)/(r - 1)$ into (2.2) with $x := 1/(r - 1) \le 1/4$
  yields
  $(1 - \alpha_+ x - \delta_+ x^2) P' < (1 + x) z + (\alpha - x - \delta x^2) A + B'$.
  Since $\delta_+ x^2 < \frac{1}{10}(1 - \alpha_+ x)$, dividing by
  $1 - \alpha_+ x - \delta_+ x^2$ gives coefficients strictly below
  $c_0(r)$ (for $A = 0$) and $c_1(r)$ (for $A \le z$), and error
  coefficient strictly below $C_B(r)$.

Dividing by $P$ with $B'/P \le 11/10000$ gives all standard-modulus
floors of clause (c). $\square$
