---
name: theory/g2_divergence/L13633_spectral_h1_band_residence/_proof
desc: |
  Proof of L13633: finite-block plug-in lemma from L13630 into L13611/L13612
  for all finite b >= b_*, zero-float 420-pair Base-2 spectral
  menu (d in {7, 8, 9, 10}), continuous 256-bit flint.arb 2D certification of
  5711/10000 (window max > 7/4), and continuous 1D certifications of 557/1000,
  4999/10000 at 541/1250, 1249/2500 at 433/1000, and 4773/10000 at 89/200.
tags: []
sources: []
created: 2026-12-07T12:19:40Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13633_spectral_h1_band_residence/_proof

[[theory/g2_divergence/L13633_spectral_h1_band_residence/_index|..]]

***

## Proof of clause (a): spectral `H1` finite-block plug-in

Let $\mathcal{K}_{\mathrm{fin}} \subset \mathbb{Z}_{\ge 2}$ and
$\mathcal{Z} \subset \mathbb{Q}_{>0}$ be finite menus. For each pair
$(k, z) \in \mathcal{K}_{\mathrm{fin}} \times \mathcal{Z}$ with $z = u/v$
($u, v \in \mathbb{Z}_{\ge 1}$), suppose
[[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|L13630]]
clause (c) at coarse level $d(k, z) \ge 2$ certifies integers $p_R, q_R \ge 1$
and a real upper bound

$$
\overline{F}_k(z) \ge \frac{1}{2}\log_2\!\left(\frac{p_R}{v^2 q_R}\right) + \varepsilon
$$

with $\varepsilon > 0$. By `L13630` clause (b.2)–(c), there exists an
explicit finite integer $b_0(k, z) \ge d(k, z)$ such that
$F_{k, b}(z) < \overline{F}_k(z)$ for every finite block length
$b \ge b_0(k, z)$ (and in particular every $b \ge d(k, z)$ once
$b \ge b_0(k, z)$). Setting

$$
b_* := \max\bigl(\{1\} \cup \{b_0(k, z) : (k, z) \in \mathcal{K}_{\mathrm{fin}} \times \mathcal{Z}\}\bigr)
\ge \max\bigl(\{1\} \cup \{d(k, z) : (k, z) \in \mathcal{K}_{\mathrm{fin}} \times \mathcal{Z}\}\bigr)
$$

yields a single finite block length $b_* \ge 1$ such that
$F_{k, b}(z) < \overline{F}_k(z)$ holds simultaneously across the entire
finite menu $\mathcal{K}_{\mathrm{fin}} \times \mathcal{Z}$ for every
finite $b \ge b_*$.

In [[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_index|L13611]]
clauses (a)–(b), the macro-cell size $r_0 = b_* \lceil 32/(b_* e) \rceil$,
the energy-increment constants $(D, N, P_0)$, and the ineffective
`L13533` threshold $h_0$ depend only on the fixed finite block length
$b_*$ and the finite menus $(\mathcal{Z}, \mathcal{K}, L, e)$. Since
$F_{k, b_*}(z) < \overline{F}_k(z)$ for every $(k, z)$, the spectral
profile function

$$
\overline{S}_k(a, p) := \min\!\Bigl(\Bigl\{\frac{k + 1}{2 k} H(a, p)\Bigr\}
\cup \bigl\{(1 - a)\overline{F}_k(z) - (p - a)\log_2 z : z \in \mathcal{Z}\bigr\}\Bigr)
$$

dominates $S_k(a, p)$ pointwise on $\Delta = \{(a, p) : 0 \le a \le p \le 1\}$,
so $\overline{V}_k(a, p) := (1 - \omega(p)) H(a, p) + \omega(p)\overline{S}_k(a, p) \ge V_k(a, p)$
and hence $\overline{V}_{g_L}(\pi) \ge V_{g_L}(\pi)$ for every 2D profile
$\pi$. Therefore replacing $F_{k, b_*}(z)$ by $\overline{F}_k(z)$
preserves `L13611` clauses (a)–(b) and
[[theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/_index|L13612]]
clause (b) verbatim. $\square$

## Construction of the $420$-pair Base-2 spectral menu

Fix the $15$ finite moment orders and $28$ exact rational tilts

$$
\mathcal{K}_{\mathrm{fin}} = \{2, 3, 4, 5, 6, 8, 10, 12, 14, 16, 18, 20, 24, 32, 48\},
$$

$$
\mathcal{Z} = \left\{
\frac{1}{5}, \frac{3}{10}, \frac{2}{5}, \frac{9}{20}, \frac{1}{2},
\frac{13}{25}, \frac{27}{50}, \frac{14}{25}, \frac{29}{50}, \frac{3}{5},
\frac{31}{50}, \frac{16}{25}, \frac{13}{20}, \frac{33}{50}, \frac{67}{100},
\frac{17}{25}, \frac{69}{100}, \frac{7}{10}, \frac{18}{25}, \frac{37}{50},
\frac{19}{25}, \frac{39}{50}, \frac{4}{5}, \frac{21}{25}, \frac{9}{10},
1, \frac{6}{5}, \frac{3}{2}
\right\}.
$$

Applying `L13630` clause (c) with zero-float arbitrary-precision Python
integer verification ($q_R = 10^6$, $V \in \mathbb{Z}_{\ge 1}^{2^{d-1} \times 2^d}$
with $1 \le V \le 10^6$) across all $420$ pairs — $105$ pairs at $d = 7$,
$180$ at $d = 8$, $108$ at $d = 9$, and $27$ targeted active-curve pairs
at $d = 10$ — and rounding $\frac{1}{2}\log_2(p_R/(v^2 q_R))$ strictly
upward in 256-bit `flint.arb` to $10^{-12}\mathbb{Z}$ plus the asymptotic
slack $+10^{-8}$ produces $420$ certified rational bounds
$\overline{F}_k(z) \in 10^{-12}\mathbb{Z}$ stored in
`evidence/assets/spectral_h1_certificate_summary.json` and recomputed from
scratch in the full run of `evidence/main.py`. Representative rates
compared against `L13634`'s uniform lower bound
$F_k^{\mathrm{lb}}(z) := F^{\mathrm{lb}}(z; 1 - 1/k)$ are:

| $(k, z)$ | $d$ | $p_R$ ($q_R = 10^6$) | $\overline{F}_k(z)$ | $\overline{F}_k(z) - F_k^{\mathrm{lb}}(z)$ |
| --- | ---: | ---: | ---: | ---: |
| $(8, 3/5)$ | $10$ | $34898127$ | $0.240610766730$ | $+0.000039$ |
| $(12, 33/50)$ | $10$ | $3649422459$ | $0.272870046407$ | $+0.000020$ |
| $(16, 17/25)$ | $10$ | $921075826$ | $0.279731879423$ | $+0.000021$ |
| $(20, 7/10)$ | $10$ | $149599899$ | $0.290554610607$ | $+0.000020$ |
| $(32, 19/25)$ | $9$ | $989216961$ | $0.331215403225$ | $+0.000015$ |

By clause (a), all $420$ strict inequalities $F_{k, b_*}(z) < \overline{F}_k(z)$
hold simultaneously at a single finite block length $b_* \ge 10$.

## Proof of clause (b): unconditional spectral `H1` residence and window maxima

Follow the single-hyperplane reverse-Markov reduction of `L13611`
(Proof of Theorem 1 there) with horizon $L = 703/500$
($g_L = 2(1 - 1/L) = 406/703$, $\ell_{\max} = 1/g_L = 703/406$), slope
$s_p = -183/250$, and hyperplane functional
$Z(a, p) = (a - 2/5) + s_p (p - p_0)$. Because every row sequence with
the depth condition at $a_0 = 2/5$ and positive exponent $\sigma > 0$ has
row-mean odd density $p = p_0 + o(1)$ and macro-cell all-one density
$\ge 2/5 - o(1)$, a positive share of indices satisfies $Z(a_B, p_B) \ge -\delta$
in the 2D profile $\pi(n)$ of `L13611` clause (b). By Lagrangian duality,

$$
\sigma \le \sup_{\ell \in [0, 1/g_L]} \inf_{\gamma \ge 0}
\sup_{(a, p) \in \Delta}
L \Bigl(\overline{\psi}_\ell(a, p) + \gamma Z(a, p) - \ell g_L\Bigr),
$$

where $\overline{\psi}_\ell(a, p) = \min_{k \in \mathcal{K}} \bigl[\overline{V}_k(a, p) + \ell c(p)\omega(p)(1 - 1/k)\bigr]$.

Changing variables from $(a, p) \in \Delta$ to $(a, q) \in [0, 1]^2$ via
$p = a + (1 - a) q$, `evidence/main.py` covers $[0, 1/g_L]$ by $566$
exact rational intervals $[\ell_-, \ell_+]$ and on each interval picks a
rational multiplier $\gamma \in \mathbb{Q}_{\ge 0}$
($\max \gamma = 1809/1000$) and covers $[0, 1]^2$ by adaptive dyadic
2D boxes ($1{,}637{,}917$ boxes total) in 256-bit `flint.arb` ball
arithmetic. On every box $[a_-, a_+] \times [q_-, q_+]$:

- For $k = 1$, writing $p = a + (1 - a)q$ gives
  $\overline{V}_1(a, p) + \gamma Z(a, p) - \ell_- g_L = (1 - a)\bigl(H_2(q) + \gamma s_p q\bigr) + \gamma\bigl((a - 2/5) + s_p(a - p_0)\bigr) - \ell_- g_L$;
  the concave function $H_2(q) + \gamma s_p q$ has unconstrained maximizer
  $q_* = 2^{\gamma s_p}/(1 + 2^{\gamma s_p})$ and is therefore maximized
  over $q \in [q_-, q_+]$ at the box-clamped point
  $\min(\max(q_*, q_-), q_+)$, after which the affine expression in $a$
  is maximized at the endpoints $a \in \{a_-, a_+\}$.
- On boxes where $2\alpha p_- \ge 1$ ($\omega \equiv 1$), each tilted
  branch $(1 - a)(\overline{F}_k(z) - q\log_2 z) + \gamma Z(a, p) + \ell_+ c(p)(1 - 1/k)$
  is convex in $a$ and $q$ separately (maximum of two bilinear functions
  from $c(p) = \max(1, \alpha p)$), hence bounded above by the maximum of
  its four corners.
- On remaining boxes, monotone 256-bit `flint.arb` bounds on $H_2(q)$,
  $\omega(p)$, $c(p)\omega(p)$, and $Z(a, p)$ give a sound upper bound.

Across all $566$ multiplier intervals and $1{,}637{,}917$ boxes, the
certified global upper bound is

$$
\sigma \le 0.5710999988 < \frac{5711}{10000}.
$$

The deduction of $\limsup_{X \to \infty} (\log_2 R_n(X))/\log_2 X \le 5711/10000$
and the window-maximum growth bound $\max_{s \le t \le s+M} x_t \ge (M + 1)^{1/(5711/10000 + \varepsilon)}$
follows identically from `L13495` Lemma 3(iii) and `L13611` clause (d),
with exact rational comparison $10000 \cdot 4 = 40000 > 39977 = 7 \cdot 5711$
giving $\frac{10000}{5711} = 1.7510068289\dots > \frac{7}{4} = 1.75$.
This proves clause (b). $\square$

## Proof of clause (c): height-conditioned arbitrary-sublinear-run bounds

By `L13612` clause (a), the height hypothesis at $B_i + \lfloor B_i/3 \rfloor$
extends automatically to every fixed linear horizon $q_i = \lfloor L B_i \rfloor$,
pinning the odd-step density of every level-$l$ block in `L13611` clause
(b) within $\tau_0 \to 0$ of $p_0 = 1/\alpha$. Since $c(p_0) = 1$ and
$\omega(p_0) = 1$, the 2D dual problem collapses to the 1D slice
$a \in [0, p_0]$ with $q(a) = (p_0 - a)/(1 - a)$:

$$
\sigma \le \sup_{\ell \in [0, 1/g_L]} \inf_{\gamma \ge 0}
\sup_{a \in [0, p_0]}
L \Bigl(\overline{\psi}_\ell(a, p_0) + \gamma (a - a_0) - \ell g_L\Bigr).
$$

On each 1D subinterval $[a_-, a_+] \subset [0, 647/1024]$ (noting
$647/1024 > p_0$), every tilted witness
$(1 - a)\overline{F}_k(z) - (p_0 - a)\log_2 z + \gamma(a - a_0) + \ell_+(1 - 1/k) - \ell_- g_L$
is affine in $a$, hence maximized at one of the two endpoints
$a \in \{a_-, a_+\}$; entropy witnesses are bounded via monotone
256-bit `flint.arb` bounds on $(1 - a)$ and $H_2(q)$. Adaptive dyadic
subdivision in 256-bit `flint.arb` (`evidence/main.py`) certifies all four
targets with strict margin:

| Clause | $a_0$ | $L$ | $\ell$-intervals | 1D boxes | $\max \gamma$ | Certified upper bound | Target |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| (c.1) | $2/5$ | $187/100$ | $2223$ | $960{,}653$ | $69/50$ | $0.5569999990$ | $< 557/1000$ |
| (c.2) | $541/1250$ | $363/200$ | $3024$ | $1{,}189{,}980$ | $3029/2000$ | $0.499899999983$ | $< 4999/10000 < 1/2$ |
| (c.2) | $433/1000$ | $363/200$ | $1262$ | $472{,}955$ | $3029/2000$ | $0.4995999490$ | $< 1249/2500 < 1/2$ |
| (c.3) | $89/200$ | $89/50$ | $1103$ | $425{,}365$ | $3153/2000$ | $0.4772999989$ | $< 4773/10000$ |

Letting the block-flatness tolerance $\tau_0 \to 0$ and reserve $e \to 0$
by continuity completes the proof of clauses (c.1)–(c.3). $\square$
