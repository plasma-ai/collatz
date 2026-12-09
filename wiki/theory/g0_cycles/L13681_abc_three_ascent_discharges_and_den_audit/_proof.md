---
name: theory/g0_cycles/L13681_abc_three_ascent_discharges_and_den_audit/_proof
desc: |
  Complete proof of L13681: n = 5 L13637 discharge of L10347 with 4-way
  optimality hierarchy, sharpened minimal-n = 5 zero-O(1) discharge of
  L10321 yielding an explicit 8-variable (7-inequality) bounding box, and
  ABC-RAD discharge plus four concrete DEN(c, C) obstructions.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13681_abc_three_ascent_discharges_and_den_audit/_proof

[[theory/g0_cycles/L13681_abc_three_ascent_discharges_and_den_audit/_index|..]]

***

This page proves [[theory/g0_cycles/L13681_abc_three_ascent_discharges_and_den_audit/_index|L13681]] conditionally on `L13637` (and compares `L13636`, `L13638`, `L13668`, `L13669`, `L13653`, `L13674`, `L13655`, `L13639`, `L13645`), using `L10347`, `L10321`, `L73`, `L13572`, and `L13628`.

## 1. Proof of Clause (a) (Exact Discharge of `L10347` and 4-Way Optimality)

Instantiate `L13637` at $n = 5$: $1 + \frac{1}{5 + 1} = \frac{7}{6}$ and $12 \cdot 5 + 90 = 150$, so every pairwise coprime positive triple $A + B = C$ satisfies
$$C \;\le\; \kappa \operatorname{rad}(A B C)^{7/6}, \qquad \kappa := \operatorname{tower}(3, 150) = 2^{T_2}, \quad T_2 := 2^{2^{150}}.$$
This matches the exact hypothesis of `L10347`. Combining `L10347`'s two inequalities ($U^5 < 2^{30 + 24 t - 39 e - 6 a} r^{-35}$ raised to $35$ and $2^{35 t} < \kappa^{30} 2^{8 a + 35 e + 66} r^{40}$ raised to $24$) gives exact exponents $35 \cdot 30 + 24 \cdot 66 = 2634$, $-35 \cdot 6 + 24 \cdot 8 = -18$, $-35 \cdot 39 + 24 \cdot 35 = -525$, $35^2 - 24 \cdot 40 = 265$, and $24 \cdot 30 = 720$, so
$$U^{175} \;<\; 2^{720 T_2 + 2634 - 18 a - 525 e} r^{-265} \;\le\; 2^{720 T_2 + 1584 - 18 a} = 2^{18(40 T_2 + 88 - a)}$$
(using $e \ge 2$ and $r \ge 1$). Hence $U < 1$ whenever $a \ge 88 + 40 \cdot 2^{2^{150}}$.

Comparing all four archive routes to $C \le \kappa \operatorname{rad}(A B C)^{7/6}$ on the uniform $\log_2 \kappa$ scale:

1. `L13637` ($n = 5$): $\log_2 \kappa = 2^{2^{150}}$.
2. `L13669` (`SzpiroConjectureSharp.OverRationals`): on the Frey curve ($c_4^3 \asymp C^6$), the effective exponent $1 + \frac{6}{n + 1}$ first reaches $\le 7/6$ at $n = 35$ ($n = 34$ gives $41/35 > 7/6$), yielding $K = \operatorname{tower}(3, 12 \cdot 35 + 150) = \operatorname{tower}(3, 570)$ raised to $\frac{1}{1 - 5\varepsilon} = \frac{41}{36}$, so $\log_2 \kappa > \frac{41}{36} \cdot 2^{2^{570}}$ (and `OverField` is even larger).
3. `L13638` (`SlopeOneExplicit`, $t = 5$) and `L13636` Conjunct 3: additive constant $C(5) = 2^{2^{2^{16} \cdot 7}} = 2^{2^{458752}}$ on $\ln H$, giving $\log_2 \kappa = \frac{1}{\ln 2} \cdot 2^{2^{458752}}$ (`L13638` `SlopeTwoExplicit` has slope $> 2$, insufficient for $7/6$).
4. `L13636` Conjunct 2 ($d = 1, n = 5$): additive constant $2^{2^{24^{160} \cdot 49}}$ on $\ln H$, giving $\log_2 \kappa = \frac{1}{\ln 2} \cdot 2^{2^{24^{160} \cdot 49}}$.

Since $150 \ll 570 \ll 458752 \ll 24^{160} \cdot 49$, `L13637` is strictly sharpest.

## 2. Proof of Clause (b) (Sharpened Minimal-$n = 5$ Discharge of `L10321`)

Put $L := \log_2 3$, $\delta_{4/3} := \log_2(4/3)$, $z := \log_2 v'$, $h := \log_2 w$, $X := 3^{b+1} v'$, $Q := 2^{f-1} - 1$, $Y := 2^{c+f} w$, and $g := \gcd(X, Q)$ (odd, dividing $w$). Then $X/g + Q/g = Y/g$ is coprime with $\operatorname{rad}((X/g)(Q/g)(Y/g)) \le 6 v' Q w / g^2$.

### Step 1: Applying `L13637` at $n \ge 0$ ($\varepsilon = 1/(n + 1)$)

`L13637` yields $Y \le K_n (6 v' Q w)^{1 + \varepsilon} g^{-1 - 2\varepsilon} \le K_n (6 v' Q w)^{1 + \varepsilon}$. Since $c, w \ge 1$, $Q/Y < 2^{-c-1} \le 1/4$, so $Y < \frac{4}{3} \cdot 3^{b+1} v'$ and $h = \log_2 Y - (c + f) < (b + 1) L + z - (c + f) + \delta_{4/3}$. Taking $\log_2$ of $Y \le K_n (6 v' Q w)^{1 + \varepsilon}$ and using $\log_2 Q < f - 1$ gives
$$c + 1 + \varepsilon - \varepsilon f \;<\; \log_2 K_n + (1 + \varepsilon)\log_2 6 + (1 + 2\varepsilon) z + \varepsilon(b + 1) L - \varepsilon c - \varepsilon f + \varepsilon \delta_{4/3}.$$
The $-\varepsilon f$ terms cancel identically. Dividing by $1 + 2\varepsilon$ with $\eta := \frac{\varepsilon}{1 + 2\varepsilon}$ and $A_\varepsilon := \frac{1 + \varepsilon}{1 + 2\varepsilon}$ yields
$$z \;>\; A_\varepsilon c - \eta L b + C_z(\varepsilon) - \frac{1}{1 + 2\varepsilon} \log_2 K_n, \qquad C_z(\varepsilon) := \frac{(1 + \varepsilon) - \varepsilon L - (1 + \varepsilon)\log_2 6 - \varepsilon \delta_{4/3}}{1 + 2\varepsilon}.$$

### Step 2: First transition and exact minimal $n = 5$

From $3^{a+1} v_0 + (2^{e-1} - 1) = 2^{b+e} v'$ ($b, v' \ge 1$, $e \ge 2$), we have $3^{a+1} v_0 > \frac{3}{4} \cdot 2^{b+e} v'$, so $\log_2 v_0 > b + 2 + z - (a + 1) L - \delta_{4/3}$. Combining with the violation assumption $\log_2 v_0 < \frac{L - 1}{2}(b + c - 2 a)$ and Step 1 yields
$$0 \;>\; \left(\frac{3}{2} - \Bigl(\frac{1}{2} + \eta\Bigr) L\right) b + \left(A_\varepsilon - \frac{L - 1}{2}\right) c - a + C_{\mathrm{tot}}(\varepsilon) - \frac{1}{1 + 2\varepsilon}\log_2 K_n,$$
where $C_{\mathrm{tot}}(\varepsilon) := 2 - L - \delta_{4/3} + C_z(\varepsilon)$. At $n = 4$ ($\varepsilon = 1/5$, $\eta = 1/7$), $s_{b, 4} = 1 - \frac{9}{14} L = -0.01890... < 0$ fails. At $n = 5$ ($\varepsilon = 1/6$, $\eta = 1/8$, $A_{1/6} = 7/8$, $\frac{1}{1 + 2\varepsilon} = 3/4$, $\log_2 K_5 = T_2$), both slacks are strictly positive:
$$s_{b, 5} = 1 - \frac{5}{8} L = 0.009398437... > 0, \qquad s_{c, 5} = \frac{7}{8} - \frac{L}{2} = 0.082518749... > s_{b, 5}.$$
Since $b + c > 2 a$ implies $a \le (b + c - 1)/2$, we obtain $(\frac{1}{2} + s_{b, 5}) b + (\frac{1}{2} + s_{c, 5}) c - a \ge s_{b, 5}(b + c) + \frac{1}{2}$, hence
$$b + c \;<\; \frac{3/4}{s_{b, 5}} T_2 - \frac{C_{\mathrm{tot}}(1/6) + 1/2}{s_{b, 5}}.$$
256-bit ball arithmetic verifies $\frac{3/4}{s_{b, 5}} = 79.80050... < 80$ and $-\frac{C_{\mathrm{tot}}(1/6) + 1/2}{s_{b, 5}} = 120.96... < 121$. Since $b + c$ is an integer, $b + c \le 80 T_2 + 120 =: S_{\max}$.

### Step 3: Remaining box bounds

From $b + c \le S_{\max}$: $2 a \le S_{\max} - 1 \implies a \le 40 T_2 + 59$; $\log_2 v_0 < \frac{L - 1}{2} S_{\max} < 0.2925 S_{\max}$; $3^{a+1} v_0 - 1 = 2^{e-1}(2^{b+1} v' - 1) \ge 3 \cdot 2^{e-1}$ gives $2^{e-1} < 3^a v_0$, hence $e \le \lfloor 1 + a \log_2 3 + \log_2 v_0 \rfloor$ and $2^{b+e} v' < 4 \cdot 3^a v_0 \implies v' < \frac{1}{2} 3^a v_0$ (using $2^{b+e} \ge 8$); identically $f \le \lfloor 1 + b \log_2 3 + \log_2 v' \rfloor$ and $w < \frac{1}{2} 3^b v'$.

## 3. Proof of Clause (c) (`ABC-RAD` Discharge and `DEN(c, C)` Obstruction Audit)

- **Clause (c1):** Applying `L13637` at $n_0 \ge 0$ ($\varepsilon = 1/(n_0 + 1)$) to the coprime positive triple $3^K + \Delta = 2^n$ ($\Delta = 2^n - 3^K > 0$) gives $2^n \le K_{n_0} (6 \operatorname{rad}(\Delta))^{1 + \varepsilon}$, hence $\operatorname{rad}(\Delta) \ge (6 K_{n_0}^{1/(1+\varepsilon)})^{-1} 2^{n/(1+\varepsilon)}$ and $\Delta / \operatorname{rad}(\Delta) \le 6 K_{n_0}^{1/(1+\varepsilon)} 2^{\varepsilon n / (1+\varepsilon)}$ (using $\Delta < 2^n$).
- **Clause (c2):**
  1. *Prime conductor does not force $q(w) > 1$:* On the `3x - 1` cycle through $17$ with $(n, K) = (11, 7)$ and exponent gaps $(1, 1, 1, 2, 1, 1, 4)$, $|\Delta| = |2^{11} - 3^7| = 139$ is prime ($\operatorname{rad}(|\Delta|) = |\Delta|$), yet $\rho(w_{17}) = 2363 = 17 \cdot 139$, so $q(w_{17}) = 1$. On shallow $r_j = 1$ circuits $3 y_j - 1 = 2^s z_{j+1}$, taking $s = 5, y_j = 11, z_{j+1} = 1$ gives $32 + 1 = 33$ with exact radical $\operatorname{rad}(32 \cdot 1 \cdot 33) = \operatorname{rad}(2^5 \cdot 3 \cdot 11) = 66 > 33 = C$ (and similarly for any odd $s$ where the Wagstaff number $y_j = (2^s + 1)/3$ is prime/squarefree, e.g. $s = 5$ or $s = 101$, $\operatorname{rad}(2^s \cdot 1 \cdot 3 y_j) = 6 y_j > 3 y_j = C$), making `abc` trivially vacuous.
  2. *Growing circuit count:* For generic words $w \in W(n, K)$, $\rho(w) = x_0 \Delta$ has $m = \Theta(K)$ odd-run blocks and logarithmic height $h = \Theta(n)$, exceeding `L13653`'s ceiling $m \lesssim \frac{\ln\ln n}{3 \ln\ln\ln n}$ (from $B(r, R, 1, t) = 2^{(16(r + R + 1))^{3r + 70}\cdots} < \Theta(n)$) and `L13674`'s ceiling $m \lesssim (\log^{(5)} n)^{1/5}$ (from $\operatorname{tower}(5, 10^{16}(b + 1)^5) < \Theta(n)$).
  3. *ERH/Artin/Dedekind walls:* Even with `L13655 + L13639 + L13645`, `L73(vi)` bars every prime $p \in \mathcal{A}_2 := \{p \text{ prime} : \operatorname{ord}_p(2) = p - 1\}$ from dividing $2^n - 3^K$ whenever $n$ is odd and $K$ is even; ERH gives densities over all primes $p \le X$, not prime divisors of the sparse sequence $2^n - 3^K$; and `L13572` blocks cofactor-5-blind ensemble bounds.
  4. *Tower-constant chasm:* Every explicit constant in `L13637` ($\operatorname{tower}(3, 90)$), `L13653` ($B(2, 2, 1, 0) > 2^{7 \cdot 10^{148}}$, $B(2, 3, 1, 0) > 2^{7 \cdot 10^{154}}$), `L13669`, and `L13674` ($\operatorname{tower}(5, 10^{16})$) exceeds `(H68)`/`L13628(1b)` thresholds by multiple exponentiation levels. $\square$
