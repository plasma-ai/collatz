---
name: theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/evidence
desc: |
  Zero-assert exact int, Fraction, and 256-bit flint.arb verification suite
  for L13767 checking exact Pade Beta/Wronskian identities, the complete
  prime-free mu=1.55478 forest (841 roots, 498 witnesses), defect-2 Kummer
  divisibility, 77-cell analytic divisor, Triple B single-hop rows and
  rounding controls, the complete Triple A mu=1.4409 forest (182 rows, 848
  roots, 5,053 witnesses), restricted graphs, and W1-W4 simultaneous floors.
tags: []
sources: []
created: 2026-12-10T07:15:48Z
updated: 2026-12-10T07:15:48Z
---

# theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/evidence

[[theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/_index|..]]

[[theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/evidence/certificates.json.gz|certificates.json.gz]]: Compressed exact finite certificate data for both the prime-free 29-state mu = 1.55478 growth cover and the Chebyshev Triple A 31-state mu = 1.4409 growth cover (182 rows, 848 roots, 5,053 witness boxes).

[[theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/evidence/main.py|main.py]]: Zero-assert exact verification driver for L13767 covering Clauses (a), (b), and (c) plus ablations and negative controls.

[[theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/evidence/pade_cert.py|pade_cert.py]]: Certified 256-bit flint.arb Padé entropy-rate, Kummer prime-cell saving (with nonnegative-integer validation), box-forest, and dict-keyed restricted-graph verifier.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/evidence/main.py
```

Exit status 0 means every check passed. Default (full) mode finishes in
under five seconds (including the full 5,053-box Triple A replay, full
477-active / 498-memo prime-free replay, and exact Chebyshev prime-sieve boundary checks)
using exact Python `int`/`Fraction` arithmetic and 256-bit `flint.arb` ball
arithmetic (zero bare `assert`s). Pass `--quick` to skip the prime-sieve
boundary loop and shorten the small-$N$ polynomial sweep while keeping every
rate, box-forest, ablation, rounding, and `W1`–`W4` check active.

**What is checked.**

1. **Clause `(a)` — Exact Padé identities, prime-free `1.55478` growth,
   prime-free single-hop floor, and counterfamilies.** Checks the exact Beta
   integral remainder, shifted numerator, $2$-adic/$3$-adic contact, exact
   Wronskian, and adjacent-degree switch bounds on $693$ triples ($2 \le N \le 12$;
   $2 \le N \le 8$ in `--quick`) plus $4$ cancellation/sign controls; replays
   the complete $29$-state prime-free growth certificate ($7$ rows at
   $N_0 = 250$, $841$ roots, $477$ active witness boxes and $498$ memo entries, $841$ integer Lyapunov
   inequalities giving $\mu = 77739/50000 = 1.55478$, oscillation $21/20$,
   $1/\ln\mu > 2.26585$); certifies the prime-free Place-3 row
   `(13/25, 21/50)` at $L \ge 6000$ (`0.23304 / 0.003136` plus `0.003138`
   unsafe-rounding control); verifies the prime-free vanishing-cofactor
   limits (`1.49096 / 1.216`) and both zero-height counterfamilies.
2. **Clause `(b)` — Defect-2 Kummer divisibility, Chebyshev endpoints,
   77-cell analytic divisor, and Triple B single-hop rows.** Verifies
   coefficientwise divisibility of all four adjacent polynomials at BOTH $p$
   and $p + 1$ at $N = 60, 120, 200$ plus $3$ negative controls (composite
   $\ell = 4$, defect-$1$ $\ell = 2$, spurious endpoint prime $7$ at $N = 60$);
   verifies exact prime-sieve transitions at $487{,}381$ (RS 75) and
   $1{,}155{,}901$ (Sch 76) in full mode; reproduces the exact $77$-cell
   rational saving $\sigma_{\mathrm{new}} = 0.328664391... > 16433/50000$;
   certifies all three Triple B headroom rows (`0.03406 / 0.4058`,
   `0.019208 / 0.43834`, `0.22589 / 0.19855`), unsafe-rounding controls
   (`0.01921`, `0.1986`), RS 75 ablation (`3/3` fail without RS 75), gains
   over `L13743`'s $2^{-48}$, and Chebyshev B vanishing-cofactor limits
   (`1.36405 / 0.891 < 1`).
3. **Clause `(c)` — Complete Triple A `1.4409` certificate, restricted
   graphs, and `W1`–`W4` simultaneous floors.** Validates every one of the
   $5{,}122$ Kummer cell triples as nonnegative integers, certifies all $182$
   rows, traverses all $848$ roots, $5{,}053$ witness boxes, and $4{,}310$
   direct leaves, checks all $961$ edges of the $31$-state Lyapunov matrix
   ($\mu = 14409/10000 = 1.4409$, oscillation $11/10$, $1/\ln\mu > 2.7377$),
   confirms BKLNW $e^{20}$ ablation (`96/182` rows need $e^{20}$), checks
   the dict-keyed restricted-graph potentials (`1.372` prefactor `1`,
   `1.385` prefactor `1`, `1.43` exact rational prefactor
   `9972785485275/9826885173248 = 1.0148470557...`), and certifies all six
   simultaneous `W1`–`W4` linear headroom floors at $d \ge 2 \times 10^9$
   plus `L13743` card-unit bounds and the unbalanced-`W4` check.

**What the run cannot show.** The published Chebyshev $\vartheta(x)$ bounds
of Broadbent–Kadiri–Lumley–Ng–Wilk (2021), Rosser–Schoenfeld (1975), and
Schoenfeld (1976) are external inputs consumed in Clauses `(b)` and `(c)` at
their library read status (*claims checked; proofs not verified*); Clause
`(a)` is completely self-contained.
