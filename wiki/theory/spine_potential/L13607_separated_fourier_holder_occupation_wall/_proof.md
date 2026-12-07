---
name: theory/spine_potential/L13607_separated_fourier_holder_occupation_wall/_proof
desc: |
  Self-contained proof of L13607: zero-frequency and Parseval lower
  bounds for p_i >= 2, horizon optimization at L^* = 2/(2 - h), and
  Hausdorff-Young plus L^p-L^4 interpolation for 1 <= p < 2.
tags: []
sources: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-07T10:07:22Z
---

# theory/spine_potential/L13607_separated_fourier_holder_occupation_wall/_proof

[[theory/spine_potential/L13607_separated_fourier_holder_occupation_wall/_index|..]]

***

Let $\alpha := \log_2 3$, $\theta := 1/\alpha$,
$H_2(p) := -p \log_2 p - (1 - p) \log_2(1 - p)$, $h := H_2(\theta)$,
$\eta^* := 1 - h$, and $e(x) := e^{2\pi i x}$. Let $\mu_M$ be the
uniform probability measure on $\mathbb{Z}/M\mathbb{Z}$, so that

$$\|\widehat{N}_i\|_{L^{p_i}(\mu_M)} := \left(\frac{1}{M}\sum_{\xi \bmod M} |\widehat{N}_i(\xi)|^{p_i}\right)^{1/p_i} \quad (1 \le p_i < \infty), \qquad \|\widehat{N}_i\|_{L^\infty(\mu_M)} := \max_{\xi \bmod M} |\widehat{N}_i(\xi)| = |\mathcal{W}_i|.$$

## Proof of (a) (Exact Finite Lower Bound for $p_i \ge 2$)

First, for every $p_i \in [1, \infty)$, retaining only the zero
frequency $\xi = 0$ (where $\widehat{N}_i(0) = \sum_{\beta \bmod M} N_i(\beta) = |\mathcal{W}_i|$)
gives

$$\|\widehat{N}_i\|_{L^{p_i}(\mu_M)} \ge \left(\frac{1}{M} |\widehat{N}_i(0)|^{p_i}\right)^{1/p_i} = M^{-1/p_i} |\mathcal{W}_i|,$$

and for $p_i = \infty$ we have
$\|\widehat{N}_i\|_{L^\infty(\mu_M)} = |\mathcal{W}_i| = M^{-1/\infty} |\mathcal{W}_i|$
because $N_i \ge 0$. Multiplying over $i = 1, \dots, G$ and using
$\sum_{i=1}^G 1/p_i = 1$ yields

$$\mathcal{B}_{\mathrm{FH}}(N_1, \dots, N_G; p_1, \dots, p_G) \ge \frac{1}{M}\prod_{i=1}^G |\mathcal{W}_i|.$$

Second, assume $p_i \in [2, \infty]$ for every $i$. Because $\mu_M$ is
a probability measure, power-mean monotonicity (Jensen's inequality for
$t \mapsto t^{p_i/2}$ when $p_i < \infty$, and trivially when
$p_i = \infty$) gives
$\|\widehat{N}_i\|_{L^{p_i}(\mu_M)} \ge \|\widehat{N}_i\|_{L^2(\mu_M)}$.
By Parseval's identity on $\mathbb{Z}/M\mathbb{Z}$ and integer-valuedness
$N_i(\beta) \in \mathbb{Z}_{\ge 0}$ (which implies
$N_i(\beta)^2 \ge N_i(\beta)$ for every $\beta$),

$$\|\widehat{N}_i\|_{L^2(\mu_M)}^2 = \frac{1}{M}\sum_{\xi \bmod M} |\widehat{N}_i(\xi)|^2 = \sum_{\beta \bmod M} N_i(\beta)^2 \ge \sum_{\beta \bmod M} N_i(\beta) = |\mathcal{W}_i|.$$

Taking square roots and multiplying over $i = 1, \dots, G$ gives
$\mathcal{B}_{\mathrm{FH}} \ge \prod_{i=1}^G |\mathcal{W}_i|^{1/2}$.
Combining both inequalities proves clause (a).

## Proof of (b) (Asymptotic Barrier Across All $L > 1$)

With $q = \lfloor L H \rfloor$, $M = 2^{q - H}$ satisfies
$\log_2 M = (L - 1) H + O(1)$. Together with
$\log_2 \prod_{i=1}^G |\mathcal{W}_i| \ge (L h - \varepsilon_H) H$,
clause (a) gives

$$\frac{\log_2 \mathcal{B}_{\mathrm{FH}}}{H} \ge \max\!\left(L h - (L - 1) - \varepsilon_H + O(1/H),\;\; \frac{L}{2} h - \frac{\varepsilon_H}{2}\right).$$

Since $L h - (L - 1) = 1 - L(1 - h) = 1 - L \eta^*$ and
$\varepsilon_H \to 0$, taking $\liminf_{H \to \infty}$ yields

$$\liminf_{H \to \infty} \frac{\log_2 \mathcal{B}_{\mathrm{FH}}}{H} \ge \max\!\left(1 - L \eta^*,\;\; \frac{L}{2} h\right).$$

On $(1, \infty)$, $L \mapsto 1 - L \eta^*$ is strictly decreasing
($\eta^* > 0$) and $L \mapsto \frac{L}{2} h$ is strictly increasing
($h > 0$). Their unique point of equality solves
$1 - L(1 - h) = \frac{L}{2} h$, i.e. $L(1 - h/2) = 1$, giving
$L^* = \frac{2}{2 - h} \in (1, 2)$ (since $0 < h < 1$), with common
value

$$\beta_{\mathrm{FH}} := \frac{L^*}{2} h = \frac{h}{2 - h} = 1 - \frac{2(1 - h)}{2 - h} = 1 - \frac{2 \eta^*}{1 + \eta^*}.$$

Certified 256-bit `flint.arb` enclosures give
$h = 0.9499555271883306\dots$, $\eta^* = 0.0500444728116693\dots$,
$L^* = 1.9046812318764615\dots$,
$\beta_{\mathrm{FH}} = 0.9046812318764615\dots$, and
$\eta_{\mathrm{FH}} = 1 - \beta_{\mathrm{FH}} = 0.0953187681235384\dots < 1/10$.

## Proof of (c) (Complementary Asymmetric Regime $1 \le p < 2$)

**Part (c.1) (Hausdorff–Young floor).** Let $q := p/(p - 1) \in (2, \infty]$
be the conjugate exponent ($1/p + 1/q = 1$). The inverse Fourier
transform
$\mathcal{F}^{-1} f(\beta) := \frac{1}{M}\sum_{\xi \bmod M} f(\xi) e(\xi \beta / M)$
has operator norm $\le 1$ from $L^1(\mu_M)$ to
$\ell^\infty(\mathbb{Z}/M\mathbb{Z})$ (triangle inequality) and is an
isometry from $L^2(\mu_M)$ to $\ell^2(\mathbb{Z}/M\mathbb{Z})$
(Parseval). By Riesz–Thorin interpolation on $\mathbb{Z}/M\mathbb{Z}$,
$\|\mathcal{F}^{-1} f\|_{\ell^q} \le \|f\|_{L^p(\mu_M)}$ for all
$p \in [1, 2]$. Applying this to $f = \widehat{N}$ (so
$\mathcal{F}^{-1} \widehat{N} = N$) and using $N(\beta) \in \mathbb{Z}_{\ge 0}$:

- for $p \in (1, 2)$, $N(\beta)^q \ge N(\beta)$ gives
  $\|\widehat{N}\|_{L^p(\mu_M)} \ge \bigl(\sum_\beta N(\beta)^q\bigr)^{1/q} \ge \bigl(\sum_\beta N(\beta)\bigr)^{1/q} = |\mathcal{W}|^{1 - 1/p}$;
- for $p = 1$ ($q = \infty$), $|\mathcal{W}| \ge 1$ ensures
  $\max_\beta N(\beta) \ge 1 = |\mathcal{W}|^0$.

**Part (c.2) ($L^p$–$L^4$ anti-flatness floor).** Set
$\lambda := \frac{2 - p}{4 - p} \in (0, 1/3]$, so
$1 - \lambda = \frac{2}{4 - p}$ and $(1 - \lambda) p + 4 \lambda = 2$.
By Hölder's inequality with exponents $\frac{1}{1 - \lambda}$ and
$\frac{1}{\lambda}$ applied to
$\mathbb{E}_{\mu_M}[|\widehat{N}|^2] = \mathbb{E}_{\mu_M}[|\widehat{N}|^{p(1-\lambda)} |\widehat{N}|^{4\lambda}]$,

$$|\mathcal{W}| \le \|\widehat{N}\|_{L^2(\mu_M)}^2 \le \|\widehat{N}\|_{L^p(\mu_M)}^{p(1 - \lambda)} \|\widehat{N}\|_{L^4(\mu_M)}^{4\lambda}.$$

Because $\|\widehat{N}\|_{L^4(\mu_M)} \ge \|\widehat{N}\|_{L^2(\mu_M)} \ge |\mathcal{W}|^{1/2} > 0$,
raising both sides to $\frac{1}{p(1 - \lambda)} = \frac{4 - p}{2 p} = \frac{1}{2} + \frac{2 - p}{p}$
and noting $\frac{4\lambda}{p(1 - \lambda)} = \frac{2(2 - p)}{p}$ gives

$$\|\widehat{N}\|_{L^p(\mu_M)} \ge |\mathcal{W}|^{1/2}\left(\frac{|\mathcal{W}|^{1/2}}{\|\widehat{N}\|_{L^4(\mu_M)}}\right)^{\frac{2(2 - p)}{p}}. \qquad \square$$
