---
name: theory/g1_tower/L13692_wild_prime_zp_l580_funnel_and_constant_bank/_proof
desc: |
  Complete proof of L13692: HNF Eisenstein irreducibility of non-collinear
  trinomials, MixedShimura.Datum(7) realizing G_m^6 and 4-step L13676 height
  bridge for fixed-gap wild-prime 2-hop finiteness, 130-partition constant-bank
  exclusion via L13653 + L328, fixed-word W-hop recycling, and V_free boundary.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g1_tower/L13692_wild_prime_zp_l580_funnel_and_constant_bank/_proof

[[theory/g1_tower/L13692_wild_prime_zp_l580_funnel_and_constant_bank/_index|..]]

***

This page proves [[theory/g1_tower/L13692_wild_prime_zp_l580_funnel_and_constant_bank/_index|L13692]] conditionally on `L13675`, `L13676`, `L13653`, and `L13649`, consuming `L13677`, `L13682`, `L13688`, `L328`, and `L580`. Throughout, $\alpha := \log_2 3 = 1.5849625007\dots$.

## 1. HNF Eisenstein Irreducibility of Non-Collinear Trinomials

**Lemma.** Let $a, b, c \in \mathbb{C}^\times$ and let $\alpha_0, \beta_0 \in \mathbb{Z}^2$ be $\mathbb{Q}$-linearly independent ($\det(\alpha_0, \beta_0) \ne 0$). Then $f(t_1, t_2) = a t_1^{\alpha_{0,1}} t_2^{\alpha_{0,2}} - b t_1^{\beta_{0,1}} t_2^{\beta_{0,2}} + c$ is irreducible in $\mathbb{C}[t_1^{\pm 1}, t_2^{\pm 1}]$.

*Proof.* Put $A = \binom{\alpha_0}{\beta_0} \in M_2(\mathbb{Z})$. By column Hermite normal form, there exists $V \in \mathrm{GL}_2(\mathbb{Z})$ with $A V = \begin{pmatrix} d_1 & 0 \\ r & d_2 \end{pmatrix}$ ($d_1, d_2 \ge 1$, $0 \le r < d_2$). The monomial automorphism $(t_1, t_2) = (x^{V_{11}} y^{V_{12}}, x^{V_{21}} y^{V_{22}})$ sends $f$ to $g(x, y) = (-b x^r) y^{d_2} + (a x^{d_1} + c) \in \mathbb{C}[x][y]$. Since $a c \ne 0$, $x \nmid (a x^{d_1} + c)$, so $g$ is primitive in $y$ over $\mathbb{C}[x]$. Since $d_1 \ge 1$ and $\operatorname{char} \mathbb{C} = 0$, $a x^{d_1} + c$ has a nonzero simple root $\xi \in \mathbb{C}^\times$, so $(x - \xi)$ divides the constant term to multiplicity $1$, divides all intermediate $y$-coefficients ($0$), and does not divide $-b x^r$. By Eisenstein's criterion in $\mathbb{C}[x]$, $g$ is irreducible in $\mathbb{C}[x, y]$, and since $x, y \nmid g$, $g$ stays prime in $\mathbb{C}[x^{\pm 1}, y^{\pm 1}]$, so $f$ is irreducible in $\mathbb{C}[t_1^{\pm 1}, t_2^{\pm 1}]$.

## 2. Proof of Clause (a) (Fixed-Gap Wild-Prime 2-Hop `L580` Finiteness)

### Step 1 (`MixedShimura.Datum(7)` realizing $\mathbb{G}_m^6$ and $V_{g_0, g_1}$)

Invoke the datum of `L13688` at $D = 6$ ($n = 7$, Lie lattice $\mathbb{Z}^7$ with $[e_0, e_j] = 2 e_j$ for $1 \le j \le 6$, $|c_{ijk}| \le 2$, $w = e_0$, $u = 0$, $J_0 = 0$, $\mu_0 = -e_0 / 2$). Both `Small D 7` and `Index D μ₀ Γ_full 7` (index $1$) hold, and $\Gamma_{\mathrm{full}} \backslash X \xrightarrow{\sim} \mathbb{G}_m^6(\mathbb{C})$ (and level-$2$ $\Gamma_{\mathbb{G}_m^6} \backslash X \xrightarrow{\sim} \mathbb{G}_m^6(\mathbb{C})$) realizes $\mathbb{G}_m^6(\mathbb{C})$ with special subvarieties precisely the torsion cosets.

In coordinates $(z_1, z_2, X_0, Z_0, X_1, Z_1) \in \mathbb{G}_m^6(\mathbb{C})$, set
$$V_{g_0, g_1} := \{z_1 = 2,\; z_2 = 3,\; X_0 - Z_0 + C_0 = 0,\; X_1 - Z_1 + C_1 = 0\} = \{2\} \times \{3\} \times H'_0 \times H'_1 \subset \mathbb{G}_m^6(\mathbb{C}).$$
Each defining equation is a $\mathbb{C}$-linear combination of $1$ ($\chi = 0$) and $z_j = e^{4\pi i s_j}$ ($\chi = -2 e_j$, `HeightAtMost 2 χ`), so `CutOutInWeight D μ₀ Γ_full 2 V_{g_0, g_1}` holds with uniform weight $\delta = 2$ for all $g_0, g_1 \ge 1$. `L13675` at $s = 7, \delta = 2$ yields at most $\operatorname{ack}(26, 2 + 7 + 1) = \operatorname{ack}(26, 10)$ optimal subvarieties of $V_{g_0, g_1}$. Taking divisors on $\mathbb{P}^1_{X_0}$ and $\mathbb{P}^1_{X_1}$ plus multiplicative independence of $2, 3$ shows the special hull of $V_{g_0, g_1}$ is $\mathbb{G}_m^6$, so $\delta(V_{g_0, g_1}) = 6 - 2 = 4$.

### Step 2 (Atypicality of solutions)

Each solution gives $P := (2, 3, m_0 3^{d_0}, m_1 2^{g_0 + d_1}, m_1 3^{d_1}, m_2 2^{g_1 + d_2}) \in V_{g_0, g_1}(\mathbb{Q}) \cap \mathbb{R}_{>0}^6$, which uniquely determines $(X_0, d_1, d_2, m_1, m_2)$ (and $(d_0, m_0)$ as well when $3 \nmid m_0$; in general at most $v_3(X_0) \le \log_3 X_0$ lifts). $P$ obeys three $\mathbb{Q}$-linearly independent multiplicative relations: $z_1^{g_0 + d_1} z_2^{-d_1} Z_0^{-1} X_1 = 1$ (unique nonzero entry in the $X_1$-column) and the two independent relations from $\operatorname{rank}(\langle 2, 3, m_0, m_1, m_2 \rangle / \langle 2, 3 \rangle) \le 1$ on $(X_0, Z_0, Z_1)$. Hence $\delta(\{P\}) \le 6 - 3 = 3 < 4 = \delta(V_{g_0, g_1})$.

### Step 3 (Exclusion of 1D optimal subvarieties)

Let $W \subsetneq V_{g_0, g_1}$ be an optimal subvariety containing $P$ with $\delta(W) \le 3$. Suppose $\dim W = 1$, and write $W = \{2\} \times \{3\} \times W'$ with $W' \subset H'_0 \times H'_1$ irreducible and $\gamma \cdot K \subseteq \mathbb{G}_m^4$ the smallest coset containing $W'$. Since $2, 3$ are multiplicatively independent, $\dim T_W \ge 2 + \dim K$, so $1 + \dim K \le \delta(W) \le 3 \implies \dim K \in \{1, 2\}$.

- **$\dim K = 1$:** $W' = \gamma \cdot K$ projects to a 1D coset in some $H'_i = \{X_i - Z_i + C_i = 0\}$, impossible by Dedekind linear independence of characters.
- **$\dim K = 2$:** Here $\dim T_W = 4$, so the defining constants of $\gamma \cdot K \subset \mathbb{G}_m^4$ lie in the division group $\sqrt{\langle 2, 3 \rangle} = \{z \in \mathbb{C}^\times : \exists N \ge 1,\, z^N \in \langle 2, 3 \rangle\}$, and $\sqrt{\langle 2, 3 \rangle} \cap \mathbb{Z}_{>0} = \langle 2, 3 \rangle$.
  - If $\pi_0(W') = \{(X_0^*, Z_0^*)\}$ is a point, then $X_0^*, Z_0^* \in \langle 2, 3 \rangle$, forcing $m_1 \in \langle 3 \rangle$ (contradicting (a1)) and, by `L13682(a2)` (`L13649` on $X_0^* + C_0 = Z_0^*$), $h(x_{c_1}) = d_1 + \log_2 m_1 \le 3^{2^{420}}(1 + \ln(6 C_0))/\ln 2$ (contradicting (a2)).
  - If $\pi_1(W') = \{(X_1^*, Z_1^*)\}$ is a point, then $X_1^*, Z_1^* \in \langle 2, 3 \rangle$, forcing $m_1 \in \langle 3 \rangle$ (contradicting (a1)) and $h(x_{c_1}) < 3^{2^{420}}(1 + \ln(6 C_1))/\ln 2 + g_1$ (contradicting (a2)).
  - If both $\pi_0(W')$ and $\pi_1(W')$ are 1-dimensional, then on $\gamma \cdot K \cong \mathbb{G}_m^2$ the restrictions $f_0(t) = X_0(t) - Z_0(t) + C_0$ and $f_1(t) = X_1(t) - Z_1(t) + C_1$ have non-collinear exponents (by minimality of $\gamma \cdot K$), hence are both irreducible in $\mathbb{C}[t_1^{\pm 1}, t_2^{\pm 1}]$ by Section 1. Vanishing on $W'$ forces $f_0(t) = \mu(t) f_1(t)$ for a monomial $\mu(t)$. Evaluating at $P \in \mathbb{R}_{>0}^4$ forces $\mu(t_P) > 0$ (sign match $(+, -, +)$) and $\mu(t_P) Z_1(t_P) = Z_0(t_P)$, leaving two permutations:
    1. $\mu(t_P) C_1 = C_0, \mu(t_P) X_1 = X_0$: then $m_1(C_1 2^{g_0 + d_1} - C_0 3^{d_1}) = C_0 C_1 > 0$, giving $d_1 < (g_0 + g_1)/(\alpha - 1)$ (contradicting (a1)) and $m_1 \le C_0 C_1 < 2^{g_0 + g_1}$, so $h(x_{c_1}) < \frac{\alpha}{\alpha - 1}(g_0 + g_1)$ (contradicting (a2)).
    2. $\mu(t_P) X_1 = C_0, \mu(t_P) C_1 = X_0$: then $X_0 X_1 = C_0 C_1 < 2^{g_0 + g_1}$, giving $d_1 < (g_0 + g_1)/\alpha - 1 < (g_0 + g_1)/(\alpha - 1)$ (contradicting (a1)) and $h(x_{c_1}) < g_0 + g_1 < \frac{\alpha}{\alpha - 1}(g_0 + g_1)$ (contradicting (a2)).

Hence $W = \{P\}$ is 0-dimensional optimal, giving at most $\operatorname{ack}(26, 10)$ points $P$.

### Step 4 (4-step `L13676` height bridge and divergent-orbit corollary)

Applying `L13676` to our $\mathbb{G}_m^6$ datum ($n = 7, N = 2, s = 8$) gives $\Lambda \le \Gamma_{\mathbb{G}_m^6}$ (`Index <= ack(26, 9)`) and projective model $\theta$ of complexity $R = \operatorname{ack}(26, 9)$: (1) `IsForm.index` and `Model.ne` make $\theta(\mu(s)) = [c_0 e^{-2\pi i \chi_0 \cdot s} : \dots : c_{r-1} e^{-2\pi i \chi_{r-1} \cdot s}]$ globally monomial; (2) `Model.sep` recovers each standard coordinate $z_m$ as a bounded-exponent Laurent monomial in $\frac{\theta_i / c_i}{\theta_j / c_j}$; (3) `Eqns` at $U_0 = \mathbb{Q} e_0$ algebraizes $c_i / c_j$, giving `CutOutOverIntegers b_{g_0, g_1} V_{g_0, g_1}`; (4) `HeightsAtMost` cuts out the finite fiber $\Gamma_{\mathbb{G}_m^6} \cdot \mu_P \pmod{\Lambda}$ (cardinality $\le [\Gamma_{\mathbb{G}_m^6} : \Lambda] \le \operatorname{ack}(26, 9)$) on the quasi-projective cone $(\mathcal{E}_{\mathrm{cone}}, \mathcal{X}_{\mathrm{cone}})$; effective 0-dimensional elimination via `L13688` Steps 3–4 (eliminating separately on each chart $Q \in \mathcal{X}_{\mathrm{cone}}$ with $y Q(\zeta, x) - 1 = 0$ and the homogeneous $X$-components of the relative cone equations, then taking the finite union over $Q$) bounds all coordinates of $P$, yielding $H_{\mathrm{ZP}}(g_0, g_1)$. On any divergent positive orbit (no `H1` needed!), $x_t \to \infty$ forces $h(x_{c_{r+1}}) > \max_{g_0, g_1 \le G_{\max}} h_{\mathrm{crit}}(g_0, g_1)$ and $h(x_{c_r}) > \max_{g_0, g_1 \le G_{\max}} H_{\mathrm{ZP}}(g_0, g_1)$ for all large $r$, proving (iii).

## 3. Proof of Clause (b) (Free-Gap Constant-Bank Exclusion $m_0 = m_1 = m_2 = m$)

Eliminating $m$ from $m(2^{g_0 + d_1} - 3^{d_0}) = 2^{g_0} - 1$ and $m(2^{g_1 + d_2} - 3^{d_1}) = 2^{g_1} - 1$ yields the 8-term pure $\{2, 3\}$-unit equation $P_1 + P_2 + P_3 + P_4 - N_1 - N_2 - N_3 - N_4 = 0$, where $P_1 = 2^{g_0 + g_1 + d_2}$, $P_2 = 3^{d_1}$, $P_3 = 2^{g_1} 3^{d_0}$, $P_4 = 2^{g_0 + d_1}$, $N_1 = 2^{g_0} 3^{d_1}$, $N_2 = 2^{g_1 + d_2}$, $N_3 = 2^{g_0 + g_1 + d_1}$, $N_4 = 3^{d_0}$. Partitioning into minimal nonempty vanishing subsums (respecting positivity $g_0, g_1, d_0, d_1, d_2 \ge 1$) yields exactly **130** valid signed partitions:

- **123 full-rank partitions:** On each minimal subsum $S_l$, `L13677(c1)` (`L13653`) bounds $|v_2(t) - v_2(t')| \le E_{\mathrm{wt}}(7, 1)(1 + \ln 6)/\ln 2$ and $|v_3(t) - v_3(t')| \le E_{\mathrm{wt}}(7, 1)(1 + \ln 6)/\ln 3$. In every one of the 123 partitions, the linear difference system on $(g_0, g_1, d_0, d_1, d_2)$ contains a $5 \times 5$ nonsingular matrix $A$ with exact rational inverse norm $\|A^{-1}\|_\infty \le 5$ using base-anchored differences, tightening to $\|A^{-1}\|_\infty \le 4$ over all intra-block pairs, giving $\max(g_0, g_1, d_0, d_1, d_2) \le 4 E_{\mathrm{wt}}(7, 1)(1 + \ln 6)/\ln 2$ and $m = (2^{g_0} - 1)/(2^{g_0 + d_1} - 3^{d_0}) < 2^{g_0}$.
- **5 rank-deficient cycle partitions:** `[{P3, N1}, {P4, N2}, {P1, N3}, {P2, N4}]`, `[{P1, P4, N2, N3}, {P2, P3, N1, N4}]`, `[{P3, N1}, {P1, P4, N2, N3}, {P2, N4}]`, `[{P4, N2}, {P1, N3}, {P2, P3, N1, N4}]`, and `[{P3, P4, N1, N2}, {P1, N3}, {P2, N4}]` each force $g_0 = g_1$ and $d_0 = d_1 = d_2$, reducing to the 1-circuit cycle $m(2^{g_0 + d_0} - 3^{d_0}) = 2^{g_0} - 1$. Then $0 < (g_0 + d_0)\ln 2 - d_0 \ln 3 < 2^{g_0}/3^{d_0} < 2 \cdot 2^{-d_0}$; `L328` ($|\log_2 3 - (g_0 + d_0)/d_0| > 1/(360 d_0^{14.3})$) forces $d_0 \le 97$, and exhaustive integer check yields the unique solution $(d_0, g_0, m) = (1, 1, 1)$.
- **2 mod-2 impossible partitions:** `[{P1, P3, N2, N3}, {P2, P4, N1, N4}]` divides by $2^{g_1}$ to give odd $3^{d_0}$ equal to even $2^{d_2} + 2^{g_0 + d_1} - 2^{g_0 + d_2}$; `[{P1, P4, N1, N3}, {P2, P3, N2, N4}]` divides by $2^{g_0}$ to give odd $3^{d_1}$ equal to even $2^{g_1 + d_2} + 2^{d_1} - 2^{g_1 + d_1}$.

## 4. Proof of Clauses (c) and (d)

For Clause (c), since $y_{c_j}(x) = x_{c_j} + 1 = 2^{d_j} m_j$, any multiplicative relation on $(m_0, \dots, m_W)$ modulo $\langle 2, 3 \rangle$ is identical to the same relation on $(y_{c_0}(x), \dots, y_{c_W}(x))$ modulo $\langle 2, 3 \rangle$ (with $0 = c_0 < \dots < c_W < L$, and identically at $c_W = L$ when $x_L$ is odd). Applying `L13688` (`L13675`–`L13676` at ambient $\mathbb{G}_m^{W + 3}$, $s = W + 4$, uniform weight $\delta = 2$) yields at most $\operatorname{ack}(26, 2 + (W + 4) + 1) = \operatorname{ack}(26, W + 7)$ positive integer seeds following $w$ with $\operatorname{rank}(\langle 2, 3, m_0, \dots, m_W \rangle / \langle 2, 3 \rangle) \le W - 1$, all of effectively bounded height.

For Clause (d), for every odd $g_0 \ge 1$, $m_0 = (2^{g_0} + 1)/3 \in \mathbb{Z}_{\mathrm{odd}, \ge 1}$ with $d_0 = d_1 = d_2 = g_1 = 1$, $m_1 = m_2 = 1$ solves both 2-hop equations (`2 m_0 - 1 -> 2^{g_0} -> ... -> 1 -> 2 -> 1`) and satisfies $\operatorname{rank} \le 1$ modulo $\langle 2, 3 \rangle$. These points lie on the 1D curve $W = \{2\} \times \{3\} \times \{X_0 - Y_0 = 1, Z_0 = 2 Y_0\} \times \{(3, 2, 4)\}$ ($\dim W = 1, \dim T_W = 4, \delta(W) = 3$), strictly inside $W' := \{2\} \times \{3\} \times H_0 \times \{(3, 2, 4)\} \subset V_{\mathrm{free}}$ ($\dim W' = 2, \dim T_{W'} = 5, \delta(W') = 3$). Every strictly larger irreducible $W'' \supsetneq W'$ in $V_{\mathrm{free}}$ has $\dim W'' \in \{3, 4\}$. If $\dim W'' = 4$ then $W'' = V_{\mathrm{free}}$ has special hull $\mathbb{G}_m^8$ and $\delta(W'') = 8 - 4 = 4 > 3$. If $\dim W'' = 3$, then $W'' \supset W'$ projects onto $H_0$ (restricting any character constant on $W''$ to $W' = \{2\} \times \{3\} \times H_0 \times \{(3, 2, 4)\}$ forces its $H_0$-exponents to vanish, since $H_0$ lies in no proper coset of $\mathbb{G}_m^3$), while the closure $S_1 := \overline{\pi_1(W'')} \subseteq H_1$ of its projection to $H_1$ is irreducible, contains $(3, 2, 4)$, and satisfies $\dim S_1 \in \{1, 2\}$ (since the fiber over $(3, 2, 4)$ already has dimension $2$).

- If $\dim S_1 = 2$, then $S_1 = H_1$ (for example, the irreducible threefold $W'' = \{2\} \times \{3\} \times \{(X_0, Y_0, Z_0, X_1, Y_1, Z_1) \in H_0 \times H_1 : X_1 - 3 = X_0(Y_1 - 2)\}$ contains $W'$ and projects densely onto $H_1$, since $X_0$ is solved directly for $Y_1 \ne 2$). Any character constant as a root of unity on $W''$ has zero $H_0$-exponents (as above), hence descends to a constant character on $\{2\} \times \{3\} \times S_1 = \{2\} \times \{3\} \times H_1$; because $H_1$ lies in no proper coset of $\mathbb{G}_m^3$ and $2, 3$ are multiplicatively independent, the character must be trivial. Thus $T_{W''} = \mathbb{G}_m^8$ ($\dim T_{W''} = 8$) and $\delta(W'') = 8 - 3 = 5 > 3$.
- If $\dim S_1 = 1$, then $C_1 := S_1 \subseteq H_1$ is an irreducible curve through $(3, 2, 4)$. No 1-dimensional coset $(3 t^{u_1}, 2 t^{u_2}, 4 t^{u_3})$ with $(u_1, u_2, u_3) \ne 0$ lies in $H_1 = \{X_1 + Y_1 - Z_1 = 1\}$ because no nonempty proper subset of the coefficients $\{3, 2, -4, -1\}$ sums to $0$ (violating Dedekind linear independence of characters); hence the smallest coset $\gamma_1 \cdot K_1 \subseteq \mathbb{G}_m^3$ containing $C_1$ has $\dim K_1 \ge 2$, and the lattice $L$ of characters on $\{2\} \times \{3\} \times C_1$ constant as roots of unity injects into the lattice of characters constant on $C_1$ (by multiplicative independence of $2, 3$), so $\operatorname{rank}(L) \le 3 - \dim K_1 \le 1$. Thus $\dim T_{W''} = 8 - \operatorname{rank}(L) \ge 7$ (for example, $C_1 = \{(t, 2t - 4, 3t - 5)\}$ has $\dim T_{W''} = 8$ and $\delta(W'') = 5$), forcing $\delta(W'') = \dim T_{W''} - \dim W'' \ge 4 > 3$.

In every case $\delta(W'') > 3 = \delta(W')$, so $W'$ is genuinely 2D optimal in $V_{\mathrm{free}}$. Finally, on $Z_0^2 = X_0 Y_0^2$ ($X_0 = u^2, Y_0 = v, Z_0 = u v$), $X_0 + Y_0 - Z_0 - 1 = (1 - u)(v - u - 1)$ exhibits a nontrivial 4-term Ostrowski factorization (ruled out on Collatz hops by $v_2(Z_0) = g_0 \implies d_1 = 0$), showing why free-gap variable-exponent lifting requires classifying higher-dimensional optimal subvarieties of $H_0 \times H_1$. $\square$
