---
name: theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs
desc: |
  Exact-interval mixed-mass excess-exponent cutoffs M(17/16, 3.6419, 0.003903321 < 1/256)
  and zero-import M(17/16, 2.9185, 0.003904732 < 1/256) with actual-interval horizon
  exclusion above 4.532794355834977968..., uniform mod-3^13 single-endpoint fiber bound
  poly(q) 2^(0.615 e), non-maximal p = 2, 3, 4 moments at a/b = 1/4 (1.2263226, 1.6413740,
  2.0564324), inside-shell visit cutoffs, anchored z = 8/5 (K = 3), critical shell z_*
  (K = 2), and zero-import anchored z = 17/16 (K = 6) cutoffs and obstructions.
tags: []
sources: []
id: L13735
statement: |
  For odd carry d in {1, -1, 5}, write T_d(n) = n/2 (n even) and (3n + d)/2 (n odd),
  alpha = log_2(3) = 1.584962500721156181..., a_q(n) = #{0 <= i < q : T_d^i(n) odd},
  e = q - a_q(n), B = 2^L, t = log_2(z), and D(z) = log_2((1 + z)/2) for real z > 1.
  The exponential-mass loss (excess exponent) of a class S_L of starts at tilt z > 1
  and horizon K > 0 is
    limsup_(L -> inf) [L^(-1) log_2 sum_(n in S_L) z^(a_(floor(K L))(n)) - 1 - K D(z)].
  Following L13538(b)-(c), write M(z, K, eta) for the uniform all-interval excess-exponent
  property
    limsup_(L -> inf) [L^(-1) log_2 sup_(|I| = 2^L) sum_(n in I) z^(a_(floor(K L))(n)) - 1 - K D(z)] <= eta,
  where I ranges over all intervals of 2^L consecutive integers. For anchored assertions,
  restrict the sum to qualifying starts n in [B, 2B) with terminal y = T_d^(floor(K L))(n).

  (a) [Corpus dual-spectral: L13533, L13609, L13630-L13632; non-effective onset via
  Corvaja-Zannier (2005)] On every interval of 2^L consecutive integers,
  M(17/16, 3.50, 0.003180), M(17/16, 3.63, 0.003640), and M(17/16, 3.6419, 0.003903321)
  hold with 0.003903321 < 1/256 (an independent prefix-renewal derivation also gives
  M(17/16, 3.50, 0.00382605) and M(17/16, 3.52, 0.00388598)). Moreover, combining the
  record-fiber charge of (b) with one depth-2 suffix row (k = 4, z_b = 23/20,
  Lambda = 274857990 / 10^8) eliminates the six-phase K = 3.89 obstruction witness with
  excess-exponent loss <= 0.003706451 < 1/256.

  (b) [Zero-import] (1) By the record-fiber renewal inequality M(s) - F(s), the
  unconditional all-interval bound M(17/16, 2.9185, 0.003904732) holds with
  0.003904732 < 1/256. (2) At K = 3, optimizing a constant contracting profile under
  record-fiber credit alone yields excess-exponent loss log_2(364/363) > 1/256
  (364^256 > 2 * 363^256). (3) Let C > 0 be the unique root of
  2^C + (17/16) * (2/3)^C = 17/8. Every horizon K strictly exceeding
  (C + 1/256) / log_2(34/33) = 4.532794355834977968... violates M(17/16, K, 1/256) on
  actual translated intervals of 2^L consecutive integers.

  (c) [Zero-import] (1) Uniformly over d in {1, -1, 5} and all integers y, q >= 0, e >= 0
  (q the shortcut length, e = q - a_q(n) the even-step count),
  #{n in Z : T_d^q(n) = y, q - a_q(n) = e} <= poly(q) * 2^(0.615 e), proved by the
  certified mod-3^13 reverse-gap Perron bound G <= 1091958 / 10^6 (gap weight v = 69/100)
  combined with first-block/return induction (no uniform exponent beats log_2(3/2) =
  0.5849625007...). (2) For starts in an interval of length <= 2^b with fixed odd total
  a = b/4 and endpoint multiplicity m_y, sum_y m_y^p <= O(2^(E b)) through depth d = 9
  with certified upper exponents E = 1.2263226 (p = 2), 1.6413740 (p = 3), and 2.0564324
  (p = 4); on a full parity period of length 2^b (where affine support is
  O_d(3^a)), Holder gives asymptotic lower exponents 4 - 7 alpha/4 =
  1.226315623737976... (p = 2, within 7e-6 of 1.2263226), 1.6413531 (p = 3),
  and 2.0563906 (p = 4), and on a full parity period with 1/2 <= a/b <= 3/4
  one has sum_y m_y^2 >= 2^(2b - alpha a - O(log b)). (3) Anchored trajectories visiting arbitrary
  prescribed sets of size <= B^delta at any intermediate time i (with arbitrary subsequent
  rebound) pass their excess-exponent benchmark for delta <= 0.11881943 (z = 8/5, K = 3,
  eta = 1/100), and for delta <= 0.41253320, 0.40983493, 0.40880588 at the critical shell
  (z = z_*, K = 2, eta = Delta(nu)) for the certified L13632 occupation exponent
  nu_1 = 5761472256199 / 6250000000000 and the two specified parametric benchmark values
  nu_2 = 0.91963 and nu_3 = 0.91878885.

  (d) [Corpus dual-spectral: L13533, L13609, L13631 for (1); zero-import for (2)]
  (1) M(8/5, 3, 0.265515) holds on every interval of 2^L consecutive integers.
  (2) As marginal-window method obstructions: against any real-order marginal spectral
  menu built from base-2 and base-3 diagonal/support families, a 7-phase expanding profile
  forces formal loss > 0.21225 (and max m_y = 2^(o(L)), so marginal fiber moments cannot
  improve it); against the tested 224-row menu (40 ternary + 184 binary rows across
  depths 5-10), a 5-phase profile forces formal loss > 0.252.

  (e) [Corpus dual-spectral: L13533, L13537, L13609, L13630-L13632 for (1)-(2);
  zero-import for (3)] For anchored starts n in [B, 2B) at z = 8/5, K = 3:
  (1) Low endpoints y <= B^0.737 have excess-exponent loss <= 0.00999488 + o(1) < 1/100
  (and at theta = 0.78 the restricted single-tail extremizer subclass has loss < 0.009960054).
  (2) High endpoints y >= B^2.67365 have excess-exponent loss <= 0.009999 + o(1) < 1/100.
  (3) Method obstructions: a periodic contracting profile of period 1.97444 obstructs
  single-window horizon extension alone (terminal > B^0.737387, formal loss > 0.01000092),
  and a 2-phase expanding profile (0.970 on [0, 1.65], 0.987 on [1.65, 3]) has terminal
  > B^2.64861576 and formal marginal-window loss > 0.01050265.

  (f) [Corpus dual-spectral: L13533, L13609, L13630, L13631 for (1); zero-import for (2)]
  Set p_0 = 1/alpha, z_* = p_0 / (1 - p_0), and critical shell gap
  Delta(nu) = 2(1 - H_2(p_0)) + nu - 1 evaluated at nu_1 = 5761472256199 / 6250000000000
  (L13632) and the specified benchmark parameters nu_2 = 0.91963 and nu_3 = 0.91878885.
  For anchored starts n in [B, 2B) at z = z_*, K = 2:
  (1) Low/high anchored cutoffs y <= B^(theta_lo) and y >= B^(theta_hi) pass Delta(nu)
  strictly at (theta_lo, theta_hi) = (0.94863, 1.76299) for nu_1, (0.94006, 1.76842) for
  nu_2, and (0.93679, 1.77050) for nu_3.
  (2) A continuous 2-phase marginal-window interior wall on [1.284 alpha - 1, 1.583 alpha - 1],
  [1.281 alpha - 1, 1.591 alpha - 1], and [1.279 alpha - 1, 1.593 alpha - 1] forces formal
  loss >= 0.022280, 0.019820, 0.019041 respectively, while arbitrary terminal sets of size
  <= B^delta and height <= B^theta pass Delta(nu) at 12 certified interior (theta, nu) floors.

  (g) [Zero-import] For anchored starts n in [B, 2B) at z = 17/16, K = 6:
  (1) High terminals y >= B^3.255 have excess-exponent loss < 1/256.
  (2) Polynomially many prescribed targets y >= B^2.270 have loss < 0.00389656 < 1/256;
  L^(1.001)-smooth targets y >= B^2.2769 have excess-exponent loss <= 3876868340 / 10^12
  < 1/256 (certified by the Rankin-exponent-0.001 scalar upper-bound expression lying in
  (3876868339, 3876868340) / 10^12).
  (3) Every anchored subclass satisfying the fixed-time hypothesis |T_d^L(n)| <= B^0.46443
  (with arbitrary subsequent behavior) has excess-exponent loss < 0.003897418 < 1/256.
  (4) For the positive map T_1 (d = 1) only, any orbit hitting m at time tau L
  (mu = log_2(m)/L) whose earlier terms stay >= m^(t/alpha) and which reaches 1 in o(L)
  odd steps has excess-exponent loss <= (tau - 1)(t/alpha) + (6 - tau - mu)_+ t/2 - 6 D(17/16)
  + o(1), strictly below 1/256 for tau <= 5.507175 in general (< 0.003906248536) and
  tau <= 5.89772 when mu >= 6 - tau (< 0.003905720314).
  (5) Signed and Z[1/5] controls: splitting mod |d| and translating by multiples of 2^q
  transfers all-interval and anchored cutoffs to d = -1, 5 and fixed-5^j denominator layers
  (and transfers (c)(1) to all of Z[1/5]), verified exhaustively at q = 7 across
  0 <= y < 2187, while the fixed point 1 of T_(-1) defeats the odd-density-1/2 suffix of (4).
  [map: Collatz spine potential, non-maximal fiber renewal, and anchored mixed mass]
status: proved
tier: 0
depends_on:
  - L13533
  - L13537
  - L13538
  - L13609
  - L13630
  - L13631
  - L13632
created: 2026-12-08T14:55:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/_proof|_proof]]: Proof of L13735: exact-interval dual-spectral and zero-import record-fiber mixed-mass
excess-exponent cutoffs, actual-interval horizon exclusion, uniform mod-3^13
single-endpoint fiber bound, non-maximal p = 2, 3, 4 moments at a/b = 1/4, moving-cut
and anchored z = 8/5 cutoffs, critical shell z_* cutoffs, and anchored K = 6 cutoffs.

[[theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/evidence/_index|evidence/]]: Zero-assert exact Fraction and 80-dps outward mpmath.iv verifier for L13735: live
replay of all 140 exact LP duals (assets/lp_duals.json), depth-2/depth-5 binary
spectral rows, 6-phase 3.89 elimination, mod-81/243/729 fiber Perron + 5-row
induction, non-maximal p = 2, 3, 4 moments, inside-shell visit cutoffs, 224-row
0.252 wall, L13537 S_1.71 intercepts, high-side sparse dual, K = 6 ranked renewal,
and q = 7 signed/Z[1/5] transfer, plus optional --full and --replay-c modes.

***

**Exact-interval dual-spectral elimination and zero-import record-fiber renewal establish sharp mixed-mass excess-exponent cutoffs at $z = 17/16$, $z = 8/5$, and the critical occupation shell $z_*$, together with uniform mod-$3^{13}$ single-endpoint fiber bounds, non-maximal $p = 2, 3, 4$ fiber moments at $a/b = 1/4$, anchored $K = 6$ cutoffs, and matching method obstructions.**

## Statement

For odd carry $d \in \{1, -1, 5\}$, write $T_d(n) = n/2$ ($n$ even) and $(3n + d)/2$ ($n$ odd), $\alpha := \log_2 3 = 1.584962500721156181\dots$, $a_q(n) := \#\{0 \le i < q : T_d^i(n)\text{ odd}\}$, $e := q - a_q(n)$, $B := 2^L$, $t := \log_2 z$, and $D(z) := \log_2((1 + z)/2)$ for real $z > 1$. The **exponential-mass loss** (excess exponent) of a class $\mathcal{S}_L$ of starts at tilt $z > 1$ and horizon $K > 0$ is
$$
\limsup_{L \to \infty} \left[ L^{-1} \log_2 \sum_{n \in \mathcal{S}_L} z^{a_{\lfloor KL \rfloor}(n)} - 1 - K D(z) \right].
$$
Following `L13538(b)–(c)`, write $M(z, K, \eta)$ for the uniform all-interval excess-exponent property
$$
\limsup_{L \to \infty} \left[ L^{-1} \log_2 \sup_{|I| = 2^L} \sum_{n \in I} z^{a_{\lfloor KL \rfloor}(n)} - 1 - K D(z) \right] \le \eta,
$$
where $I$ ranges over all intervals of $2^L$ consecutive integers. For anchored assertions (Clauses (e), (f), (g)), restrict the sum to qualifying starts $n \in [B, 2B)$ with terminal $y = T_d^{\lfloor KL \rfloor}(n)$.

**Provenance split.** Clauses (b), (c), (d)(2), (e)(3), (f)(2), and (g) are **wholly zero-import** (elementary arithmetic, exact rational linear programs, and finite-state Perron certificates). Clauses (a), (d)(1), (e)(1)–(2), and (f)(1) depend on the Tier-0 spine-potential cards (`L13533`, `L13537`, `L13609`, `L13630`, `L13631`, `L13632`), where `L13533(a)` inherits the finite-place rational Subspace Theorem ([[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja-Zannier 2005]]), so asymptotic onset thresholds $L \ge L_0$ are non-effective. The certified occupation exponent $\nu_1 = 5761472256199 / 6250000000000$ comes from `L13632`; the two sharper values $\nu_2 = 0.91963$ and $\nu_3 = 0.91878885$ enter Clauses (c) and (f) strictly as **specified parametric benchmark values**, without importing any external occupation theorem.

1. **(a) All-interval mixed-mass cutoff at $z = 17/16$ *(corpus dual-spectral: `L13533`, `L13609`, `L13630`–`L13632`)*.**
   - On every translated interval of $2^L$ consecutive integers,
     $$M(17/16, 3.50, 0.003180), \qquad M(17/16, 3.63, 0.003640), \qquad M(17/16, 3.6419, 0.003903321),$$
     with $0.003903321 < 1/256 = 0.00390625$. An independent price-banded prefix-renewal calculation also certifies $M(17/16, 3.50, 0.00382605)$ and $M(17/16, 3.52, 0.00388598)$ (both $< 1/256$).
   - Under the record-fiber charge of (b) together with one depth-$2$ suffix row ($k = 4$, $z_b = 23/20$, $\Lambda = 274857990 / 10^8$), the prior six-phase $K = 3.89$ obstruction witness has excess-exponent loss $\le 0.003706451 < 1/256$.
2. **(b) Record-fiber renewal and actual-interval horizon exclusion *(zero-import)*.**
   - *(1)* By the record-fiber renewal inequality $M(s) - F(s)$, the unconditional all-interval cutoff $M(17/16, 2.9185, 0.003904732)$ holds with $0.003904732 < 1/256$.
   - *(2)* At $K = 3$, optimizing a constant contracting profile under record-fiber credit alone yields excess-exponent loss $\log_2(364/363) > 1/256$ (certified by $364^{256} > 2 \cdot 363^{256}$).
   - *(3)* Let $C > 0$ be the unique root of $2^C + (17/16)(2/3)^C = 17/8$. Every horizon $K$ strictly exceeding
     $$K_{\max}(17/16) := \frac{C + 1/256}{\log_2(34/33)} = 4.532794355834977968\dots$$
     violates $M(17/16, K, 1/256)$ on actual translated intervals of $2^L$ consecutive integers. (This is an exclusion ceiling; no matching attainment is claimed at $K_{\max}$.)
3. **(c) Uniform single-endpoint fibers, non-maximal moments at $a/b = 1/4$, and inside-shell visit cutoffs *(zero-import)*.**
   - *(1) Uniform single-endpoint fiber bound:* For $d \in \{1, -1, 5\}$ and all integers $y$ and $q, e \ge 0$ ($q$ the shortcut length, $e = q - a_q(n)$ the even-step count),
     $$\#\{n \in \mathbb{Z} : T_d^q(n) = y,\; q - a_q(n) = e\} \le \mathrm{poly}(q) \cdot 2^{0.615 e},$$
     via the certified mod-$3^{13}$ reverse-gap Perron bound $G \le 1091958 / 10^6$ (at gap weight $v = 69/100$) combined with first-block/return induction. No uniform exponent beats $\log_2(3/2) = 0.5849625007\dots$.
   - *(2) Non-maximal $p$-th moments at $a/b = 1/4$:* For starts in an interval of length $\le 2^b$ with endpoint multiplicity $m_y$ at fixed odd total $a = b/4$, $\sum_y m_y^p \le O(2^{E b})$ through depth $d = 9$ with certified upper exponents
     $$E = 1.2263226 \;\; (p = 2), \qquad E = 1.6413740 \;\; (p = 3), \qquad E = 2.0564324 \;\; (p = 4).$$
     On a full parity period of length $2^b$ (where affine physical endpoint support is $O_d(3^{b/4})$), Hölder on $\binom{b}{b/4}$ starts gives asymptotic lower exponents $4 - 7\alpha/4 = 1.226315623737976\dots$ ($p = 2$, within $7 \times 10^{-6}$ of $1.2263226$), $1.6413531$ ($p = 3$), and $2.0563906$ ($p = 4$). Conversely, on a full parity period with $1/2 \le a/b \le 3/4$, $\sum_y m_y^2 \ge 2^{2b - \alpha a - O(\log b)}$.
   - *(3) Prescribed inside-shell visits:* Anchored trajectories visiting arbitrary prescribed sets of size $\le B^\delta$ at any intermediate time $i$ (with arbitrary subsequent rebound) pass their excess-exponent benchmark for $\delta \le 0.11881943$ ($z = 8/5, K = 3, \eta = 1/100$), and at the critical shell ($z = z_*, K = 2, \eta = \Delta(\nu)$) for $\delta \le 0.41253320$ ($\nu_1$), $0.40983493$ ($\nu_2$), and $0.40880588$ ($\nu_3$).
4. **(d) All-interval $z = 8/5, K = 3$ and marginal-window obstructions.**
   - *(1, corpus dual-spectral: `L13533`, `L13609`, `L13631`)* $M(8/5, 3, 0.265515)$ holds on every interval of $2^L$ consecutive integers.
   - *(2, zero-import)* Against any real-order marginal spectral menu built from the base-$2$ and base-$3$ diagonal/support families, a $7$-phase balanced expanding profile forces formal loss $> 0.21225$ (with $\max m_y = 2^{o(L)}$, so marginal fiber $p$-th moments cannot improve it). Against the tested $224$-row menu ($40$ ternary $+ 184$ binary rows across depths $5$–$10$), a $5$-phase profile forces formal loss $> 0.252$.
5. **(e) Anchored cutoffs and obstructions at $z = 8/5$, $K = 3$.** For anchored starts $n \in [B, 2B)$:
   - *(1, corpus dual-spectral: `L13533`, `L13537`, `L13609`, `L13630`–`L13632`)* Low endpoints $y \le B^{0.737}$ have excess-exponent loss $\le 0.00999488 + o(1) < 1/100$. Additionally, at $\theta = 0.78$, the restricted single-tail extremizer subclass ($0.19 \le g_{1.92} \le 0.20$, $U_{1.92} \le g_{1.92} + 10^{-4}$, initial $0.324 L$ density $\ge 0.5895$) has loss $< 0.009960054$.
   - *(2, corpus dual-spectral: `L13533`, `L13630`)* High endpoints $y \ge B^{2.67365}$ have excess-exponent loss $\le 0.009999 + o(1) < 1/100$.
   - *(3, zero-import)* Method obstructions: a periodic contracting profile of period $\kappa = 1.97444$ has terminal $> B^{0.737387}$ and formal loss $> 0.01000092$, blocking single-window horizon extension alone; a $2$-phase expanding profile ($0.970$ on $[0, 1.65]$, $0.987$ on $[1.65, 3]$) has terminal $> B^{2.64861576}$ and formal marginal-window loss $> 0.01050265$, placing $\theta = 2.60$ outside marginal-window bounds.
6. **(f) Critical shell cutoffs at $z_* = p_0/(1 - p_0)$, $K = 2$.** Set $p_0 := 1/\alpha$, $z_* := p_0/(1 - p_0)$, and critical shell gap
   $$\Delta(\nu) := 2(1 - H_2(p_0)) + \nu - 1,$$
   evaluated at $\nu_1 = 5761472256199 / 6250000000000$ (`L13632`) and the benchmark parameters $\nu_2 = 0.91963$, $\nu_3 = 0.91878885$ ($\lfloor 10^{12}\Delta(\nu_i) \rfloor = 21924506615, 19718945623, 18877795623$). For anchored starts $n \in [B, 2B)$:
   - *(1, corpus dual-spectral: `L13533`, `L13609`, `L13630`, `L13631`)* Low and high anchored cutoffs $y \le B^{\theta_{\mathrm{lo}}}$ and $y \ge B^{\theta_{\mathrm{hi}}}$ pass $\Delta(\nu)$ strictly at $(\theta_{\mathrm{lo}}, \theta_{\mathrm{hi}}) = (0.94863, 1.76299)$ ($\nu_1$), $(0.94006, 1.76842)$ ($\nu_2$), and $(0.93679, 1.77050)$ ($\nu_3$).
   - *(2, zero-import)* Every terminal exponent in $[1.284\alpha - 1, 1.583\alpha - 1]$ ($\nu_1$), $[1.281\alpha - 1, 1.591\alpha - 1]$ ($\nu_2$), and $[1.279\alpha - 1, 1.593\alpha - 1]$ ($\nu_3$) admits a $2$-phase profile with formal real-order marginal-window loss $\ge 0.022280$, $0.019820$, and $0.019041$ respectively. Conversely, arbitrary terminal sets of size $\le B^\delta$ and height $\le B^\theta$ pass $\Delta(\nu)$ whenever $10^8 \delta$ lies below the $12$ certified interior floors at $\theta \in \{1, 1.25, 1.5, 1.67\}$.
7. **(g) Anchored $z = 17/16$, $K = 6$ cutoffs, $T_1$ basin absorption, and signed/$\mathbb{Z}[1/5]$ controls *(zero-import)*.** For anchored starts $n \in [B, 2B)$:
   - *(1) High terminal:* $y \ge B^{3.255}$ gives excess-exponent loss $< 1/256$.
   - *(2) Sparse and smooth terminals:* Polynomially many prescribed targets at $y \ge B^{2.270}$ give loss $< 0.00389656 < 1/256$; $L^{1.001}$-smooth targets at $y \ge B^{2.2769}$ have excess-exponent loss $\le 3876868340/10^{12} < 1/256$ (where the verifier's Rankin-exponent-$0.001$ scalar upper-bound expression lies in $(3876868339, 3876868340)/10^{12}$).
   - *(3) Fixed-time visit (hypothesis):* Every anchored subclass satisfying $|T_d^L(n)| \le B^{0.46443}$ (with arbitrary subsequent trajectory) has excess-exponent loss $< 0.003897418 < 1/256$.
   - *(4) $T_1$ basin absorption ($d = 1$ positive map only):* Any $T_1$-orbit hitting $m$ at time $\tau L$ ($\mu = \log_2(m)/L$) whose earlier terms stay $\ge m^{t/\alpha}$ and which reaches $1$ in $o(L)$ odd steps has excess-exponent loss $\le (\tau - 1)(t/\alpha) + (6 - \tau - \mu)_+ t/2 - 6 D(17/16) + o(1)$, strictly below $1/256$ for $\tau \le 5.507175$ in general ($< 0.003906248536$) and $\tau \le 5.89772$ when $\mu \ge 6 - \tau$ ($< 0.003905720314$).
   - *(5) Signed and $\mathbb{Z}[1/5]$ controls:* Splitting mod $|d|$ and translating by multiples of $2^q$ transfers all-interval and anchored cutoffs to $d \in \{-1, 5\}$ and fixed-$5^j$ denominator layers (and transfers (c)(1) to all of $\mathbb{Z}[1/5]$), verified exhaustively at $q = 7$ over $0 \le y < 2187$, alongside explicit cycles $5, 7, 10$ ($d = -1$) and $19, 31, 49, 76, 38$ ($d = 5$). Because $T_{-1}$ has a fixed point at $1$, the odd-density-$1/2$ suffix in (4) is specific to $T_1$.

## What it says

**Closing the gap between zero-import renewal and dual-spectral cutoffs.** Record-fiber renewal $M(s) - F(s)$ pushes the wholly zero-import all-interval excess-exponent bound at $z = 17/16$ to horizon $K = 2.9185$ with loss strictly below $1/256$, while proving why pure record-only arguments saturate before $K = 3$ and why actual translated integer intervals violate $M(17/16, K, 1/256)$ for every $K > 4.532794355834977968\dots$. Combining exact-interval stopping-time decomposition with the corpus dual-spectral bounds (`L13533`, `L13609`, `L13630`–`L13632`) extends the all-interval horizon to $K = 3.6419$ and eliminates the six-phase $K = 3.89$ witness.

**Non-maximal fiber control and anchored shells.** The mod-$3^{13}$ reverse-gap Perron certificate combined with first-block/return induction yields the uniform single-endpoint fiber bound $\mathrm{poly}(q) \cdot 2^{0.615 e}$ across all shortcut lengths $q \ge 0$, while depth-$9$ non-maximal moments at $a/b = 1/4$ certify $(1.2263226, 1.6413740, 2.0564324)$ for $p = 2, 3, 4$, pressing within $7 \times 10^{-6}$ of the exact support floor $4 - 7\alpha/4$ at $p = 2$. At $z = 8/5$ ($K = 3$), critical shells $z_*$ ($K = 2$), and $z = 17/16$ ($K = 6$), anchored cutoffs carve out outer terminal regimes while matching obstructions map the exact interior walls of single-window and marginal-window methods.

## What it does not give

- **Global $M(17/16, 3.89, 1/256)$ and $M(17/16, 6, 1/256)$:** Clause (a) eliminates only the six-phase $K = 3.89$ witness; global all-interval $K = 3.89$ remains open, and by (b)(3) all-interval $M(17/16, K, 1/256)$ is false for every $K > 4.532794355834977968\dots$ (so `L13538(b)`'s anchored $K = 6$ threshold cannot be met by an all-interval bound).
- **Unrestricted low-terminal anchored $K = 6$ or full interior bands:** Unrestricted anchored $y \le B^{3.255}$ at $z = 17/16, K = 6$, unrestricted low $\theta = 0.75$ and high $\theta = 2.60$ at $z = 8/5, K = 3$, all-interval $M(8/5, 3, 0.25)$, and the unrestricted critical interior shell at $z_*, K = 2$ all remain open.
- **No external occupation imports for $\nu_2, \nu_3$:** Clauses (c)(3) and (f) treat $\nu_2 = 0.91963$ and $\nu_3 = 0.91878885$ purely as parametric benchmark values; only $\nu_1 = 5761472256199 / 6250000000000$ is certified as a Collatz occupation exponent by `L13632`.
- **Non-effective onset in dual-spectral clauses:** Clauses (a), (d)(1), (e)(1)–(2), and (f)(1) inherit non-effective asymptotic onset $L \ge L_0$ from `L13533(a)` via Corvaja-Zannier (2005).

## What was on file and what is new

- `L13538` established the odd-count horizon criterion $M(17/16, 6, 1/256)$ and the all-interval obstruction past $2\kappa = 4.81884\dots$; `L13735` sharpens the actual-interval exclusion ceiling at $z = 17/16$ to $4.532794355834977968\dots$ and pushes the certified all-interval cutoff to $K = 3.6419$ (and $K = 2.9185$ zero-import).
- `L13533`, `L13537`, `L13609`, and `L13630`–`L13632` supply the dual-spectral base-$2$/base-$3$ inequalities and guarded-count table `rates_171_100.txt`; `L13735` combines them with stopping-time interlacing, chronological $25$-chamber LPs, and prefix renewal to cut out anchored low/high bands at $z = 8/5$ and $z_*$, and introduces wholly zero-import mod-$3^{13}$ single-endpoint fibers, depth-$9$ non-maximal $p = 2, 3, 4$ moments, and $K = 6$ ranked renewal.

## Standing

- **Tier 0 (`status: proved`).** All seven clauses are rigorously proved with exact provenance separation between wholly zero-import results ((b), (c), (d)(2), (e)(3), (f)(2), (g)) and corpus dual-spectral results ((a), (d)(1), (e)(1)–(2), (f)(1)). All 140 exact rational LP duals are archived in `evidence/assets/lp_duals.json` and live-checked in pure `Fraction` arithmetic; all C spectral/Perron kernels are archived in `evidence/assets/certs.c`.

## How to verify

Run from the repository root:
```shell
uv run --no-sync python -O wiki/theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/evidence/main.py
```
Default mode live-verifies all 140 exact `Fraction` LP duals (`lp_duals.json`), all 53 depth-$2$ and 144 depth-$5$ binary spectral rows, the 6-phase $3.89$ witness elimination, mod-$81/243/729$ fiber Perron and the 5-row induction through $c = 0.615$, the $p = 2, 3, 4$ non-maximal moment table and $4 - 7\alpha/4$ floor, the 4 inside-shell visit cutoffs, the 224-row $0.252$ wall, the 37 `L13537` $S_{1.71}$ intercepts, the high-side sparse dual, the 12 sparse critical-shell cutoffs, the $K = 6$ ranked renewal / absorption bounds, and the exhaustive $q = 7$ signed/$\mathbb{Z}[1/5]$ transfer. Pass `--full` to also replay the heavy Python grids (moving-cut $N = 2048$, real-order $m = 8192$, prefix-renewal $(14)$, and all 6 critical shell cutoffs at $N = 131{,}072$ + 331-int wall), and `--replay-c` to compile and execute `evidence/assets/certs.c` (`-O3 -pthread -Wall -Wextra -Werror`).

## Roadmap

- Closing the anchored $K = 6$ interior band below $y = B^{3.255}$ (or the anchored $z = 8/5$ interior band $B^{0.737} < y < B^{2.67365}$ and critical interior shell at $z_*$) requires genuine multi-window / coupled-offset inequalities going beyond the marginal-window obstructions proved in Clauses (d)(2), (e)(3), and (f)(2).
