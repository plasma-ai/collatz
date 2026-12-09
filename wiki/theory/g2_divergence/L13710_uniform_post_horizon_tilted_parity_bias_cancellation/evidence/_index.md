---
name: theory/g2_divergence/L13710_uniform_post_horizon_tilted_parity_bias_cancellation/evidence
desc: |
  Exact zero-float integer and 100-dps mpmath.iv verification suite for L13710:
  live bit-for-bit recomputation of the h = 12 integer certificate
  24,134,219,581,312,724 proving |pi_L^(j) - 1/2| < 0.021668064 for L >= 2^25,
  100-dps c_*, log_2 A, lambda, and theta_* constants, exact multiplicative
  identity and Syracuse/DFT/shift-flip checks at L = 7..10.
tags: []
sources: []
created: 2026-12-08T14:34:51Z
updated: 2026-12-08T21:55:00Z
---

# theory/g2_divergence/L13710_uniform_post_horizon_tilted_parity_bias_cancellation/evidence

[[theory/g2_divergence/L13710_uniform_post_horizon_tilted_parity_bias_cancellation/_index|..]]

[[theory/g2_divergence/L13710_uniform_post_horizon_tilted_parity_bias_cancellation/evidence/main.py|main.py]]: Verification driver for L13710.

***

Run from the repository root:

```sh
uv run --no-sync python \
    wiki/theory/g2_divergence/L13710_uniform_post_horizon_tilted_parity_bias_cancellation/evidence/main.py --quick
```

Exit status 0 means every check passed. Both `--quick` and default mode finish
in under three seconds and recompute the entire $h = 12$ zero-float integer
certificate from scratch.

**What is checked.**

1. **100-dps interval-arithmetic constants.** Certifies
   $A = 1.06857040...$, $\log_2 A = 0.0956819613639249...$,
   $c_* = (1 - \log_2 A)/4 = 0.2260795096590187...$,
   $\lambda = \log_3(p/(1-p)) = 0.4880771320938716...$, and
   $\theta_* = 1 - 0.07816443900816/\lambda = 0.8398522818046581...$.
2. **Live bit-for-bit $h = 12$ directed-enclosure integer certificate.** Certifies
   each of the twelve nontrivial floors $\lfloor 2^{40} z^{k - 12} \rfloor$ by
   matching 100-dps directed interval endpoints in `mpmath.iv` (and handles
   exponent $0$ exactly as $2^{40}$), builds
   $w_x = (2\mathbf{1}_{T^{12}(x)\text{ odd}} - 1)\lfloor 2^{40} z^{s_{12}(x)-12} \rfloor$
   for all $0 \le x < 8192$, and evaluates
   $\sum_{s \in \langle 3 \rangle \bmod 8192} \max_{d \bmod 8192} |\sum_{b=0}^{4095} w_{d + s b}|$
   in exact 64-bit integers, verifying exact equality to
   `24,134,219,581,312,724` and certifying in 100-dps `mpmath.iv` that
   $|\pi_L^{(j)} - \frac{1}{2}| < 0.021668064$ for all $j \in \mathbb{Z}$ and
   all $L \ge 2^{25}$.
3. **Multiplicative identity and structural checks.** Verifies Clause (c1)'s
   multiplicative identity across $200$ starts for $t \le 20$, Clause (d1)'s
   Syracuse canonical representative across all $512$ residues at $L = 9$,
   Clause (d2)'s Fourier-band increment identity at $L = 7$ and exact
   $\widehat{F}_{t, d}(\xi)$ recursion for $d \in \{1, -1, 5\}$ at $t = 6$, and
   Clause (d3)'s shift-flip symmetry $\pi_{L+m}^{(j+2^m)} = 1 - \pi_{L+m}^{(j)}$
   at $L = 8, m \in \{0, 1, 2\}$.

**What the run cannot show.** The script certifies the finite $h = 12$
one-step bound for all $L \ge 2^{25}$ and small-$L$ identities; the asymptotic
$m \le c \log_2 L$ cancellation in Clauses (a) and (c3) is established
analytically in `_proof.md`.
