---
name: theory/g0_cycles/L13705_cycle_denominator_powerful_split_and_hit_lattice_densities/evidence
desc: |
  Verification suite for L13705 checking D = D_sf * D_pow identities, strict
  1 - exp(-Lambda_0) > (ln 2 / 361) K^(-133/10) and 36*361 = 12996, exact
  n = 473 cutoff for n^(133/10) < 2^(n/4), exact rational coupled {2, 3}-adic
  factors (921/1456, 71/208, 19/28, 5/14), Euler products with wheel-30 tail
  bracket, and empirical/deterministic mod-24 verification on primes up to 300000.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T06:51:05Z
---

# theory/g0_cycles/L13705_cycle_denominator_powerful_split_and_hit_lattice_densities/evidence

[[theory/g0_cycles/L13705_cycle_denominator_powerful_split_and_hit_lattice_densities/_index|..]]

[[theory/g0_cycles/L13705_cycle_denominator_powerful_split_and_hit_lattice_densities/evidence/main.py|main.py]]: Executable verification suite for `L13705`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/g0_cycles/L13705_cycle_denominator_powerful_split_and_hit_lattice_densities/evidence/main.py

Exit status 0 means every check passed. Both default and `--quick` runs complete in under 2 seconds.

**What is checked.**

1. **Clause (a) $D = D_{\mathrm{sf}} D_{\mathrm{pow}}$ split & `L328` strict constants:** Verifies $D = D_{\mathrm{sf}} D_{\mathrm{pow}}$, $\gcd(D_{\mathrm{sf}}, D_{\mathrm{pow}}) = 1$, and $\operatorname{rad}(D) \le D \cdot D_{\mathrm{pow}}^{-1/2}$ on sample cycle denominators $2^n - 3^K$; checks $1 - e^{-\Lambda_0} > (\ln 2 / 361) K^{-133/10}$, $36 \cdot 361 = 12996$, and the exact $n_{\mathrm{pow}}$ threshold cutoff ($n = 472$ fails, $n \ge 473$ passes $n^{133/10} < 2^{n/4}$).
2. **Clause (b) exact rational local factors & coupled $\{2, 3\}$-adic entanglement:** Verifies $c_\ell = 1 - \ell/(\ell^3 - 1)$ and $\mathrm{eq}_\ell = 1 - 2\ell/(\ell^3 - 1)$, $p \equiv 1 \pmod{24}$ pass rates $19/28$ and $5/14$, coupled factors $921/1456$ ($+27/5824$ excess) and $71/208$ ($+27/1456$ excess), and squarefree degree identity $[M_{2m} : \mathbb{Q}] = (2m)^2\varphi(2m) = 4 m^2\varphi(m)$.
3. **Clause (b) Euler products, wheel-$30$ tail bound, & empirical/deterministic mod-$24$ laws:** Computes the Euler products over all primes $p \le 300{,}000$ (`50,000` under `--quick`), certifies $0.697501 < \delta(\mathcal{M}_{2, 3}) < 0.697502$, $0.576586 < \delta(\mathcal{U}_K) < 0.576587$, and $0.282951 < \delta(\mathcal{E}_{2, 3}) < 0.282952$ via the wheel-$30$ tail bound, checks empirical agreement on all primes $5 \le p \le 300{,}000$, and verifies the deterministic mod-$24$ parity laws on every prime in range.

**What the run cannot show.** The provisional statements-only imports `L13637`, `L13653`, `L13655`, `L13639`, and `L13645` have unreleased proofs and are assumed as premises.
