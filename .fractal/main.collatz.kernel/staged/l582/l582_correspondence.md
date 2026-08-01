---
name: staged/l582/l582_correspondence
title: L582 statement-correspondence note
desc: ...
tags: []
sources: []
created: 2026-07-31T00:06:47Z
updated: 2026-07-31T00:06:47Z
---

70.1

# L582 statement-correspondence note

## Sources and scratch variants

Ground truth is the `statement:` field of
`math/g2_divergence/div/L582_finite_word_convergent_completion/_index.md`;
the filed derivation is its `_proof.md`, and the non-author restatement is
Lot 2 of `.fractal/main.collatz.verify_second_cycle/REPORT.md`.

The two checked variants are:

- **Filed/plain:** `.fractal/main.collatz.kernel/tmp/attack/attack_l582/lean/`.
  Its sole new module is
  `Collatz/G2Divergence/L582_FiniteWordConvergentCompletion/Content.lean`,
  all declarations are in plain `namespace Collatz`, and its generated
  manifest has no L582 claim surface.
- **Staged triple:**
  `.fractal/main.collatz.kernel/tmp/attack/attack_l582/surface/lean/`.
  It has the byte-identical `Content.lean` plus `Statement.lean`,
  `Proof.lean`, and `Fidelity.lean`. Its manifest pretty-print is
  `Collatz.L582.partI ∧ Collatz.L582.partII ∧
  Collatz.L582.partIII ∧ Collatz.L582.partIV`; the only direct claim
  dependency is `L260`.

## Setting and convention pins

| Page prose | Lean rendering | Correspondence decision |
|---|---|---|
| Positive shortcut map \(T(x)=(3x+1)/2\) at odd \(x\), \(x/2\) at even \(x\) | L260's `TInt 3 1` on integers and Core's `collatzT` on naturals; equality is pinned by `TInt_three_one_eq_collatzT` in staged `Fidelity.lean:20` | Exact map, shortcut clock. No map substitution. |
| A parity word records \(x_j\bmod 2\) before step \(j\) | L260's `RealizesWord`; the iff with the iterate parity test is pinned in staged `Fidelity.lean:25` | `List Bool`, with `true = odd`, is L260's existing word encoding. |
| \(N=|u|\), \(O\) is the number of ones | `u.length`, `wordK u` | The page's “nonzero word” is rendered as `1 ≤ wordK u`, not merely `u ≠ []`. |
| \(c_u=\sum_{u_j=1}3^{O-O(j)-1}2^j\) | L260's `wordC 3 u`; `wordC_eq_sum` is pinned in staged `Fidelity.lean:33` | L260 writes the exponent as the number of ones strictly after \(j\). `l582_suffix_ones_eq_total_sub_prefix` (`Content.lean:55`) proves that, at a one-position, this is exactly \(O-O(j)-1\). Thus the carry convention agrees exactly. |
| Following \(u\) maps \(x\) to \((3^O x+c_u)/2^N\) | Cleared equality `2^N * T^N(x) = 3^O*x+c_u`, pinned from `Collatz.L260.claim` in staged `Fidelity.lean:50` | Division-free form is equivalent because \(2^N\ne0\). This is a setting pin, not an extra fifth claim clause. |

## Clause table

| Filed clause | Surface declaration | Proof declarations and exact boundary handling |
|---|---|---|
| **(i)** \(\gcd(c_u,3)=1\) for \(O\ge1\) | `Collatz.L582.partI` (`Statement.lean:36`) | `l582_three_not_dvd_wordC` recursively exposes the filed last-one argument; `l582_wordC_gcd_three` (`Content.lean:49`) converts the result to the literal `Int.gcd = 1` form. The empty/all-zero cases cannot satisfy `1 ≤ wordK u`. |
| **(ii)** \(\operatorname{ord}_{3^O}(2)=2\cdot3^{O-1}=\varphi(3^O)\) | `Collatz.L582.partII` (`Statement.lean:41`) | `l582_orderOf_two_mod_three_pow` (`Content.lean:71`) obtains the order of \(4=1+3\) from Mathlib's kernel theorem `ZMod.orderOf_one_add_prime`, maps \(2\) down to `ZMod 3` to prove the omitted-even-factor step explicitly, and applies `orderOf_pow'`. `l582_two_mul_three_pow_eq_totient` (`Content.lean:113`) proves the phi equality. The `O=1` instance is separately compiled in staged `Fidelity.lean:73`; no subtraction-edge assumption is hidden. |
| **(iii-a)** Arbitrarily large \(E\) solve \(2^E\equiv c_u\pmod{3^O}\) | First conjunct of `Collatz.L582.partIII` (`Statement.lean:50`) with `congruentExponent` (`Statement.lean:23`) | “Arbitrarily large” is rendered literally as `∀ B : ℕ, ∃ E : ℕ, B ≤ E ∧ ...`. `l582_exists_power_two_eq_wordC` uses (i), (ii), and the full unit group; `l582_exists_large_power_two_eq_wordC` (`Content.lean:169`) adds a multiple of the order. |
| **(iii-b)** For **every** such \(E\) with \(E\ge N+2\) and \(2^E>c_u\), \(n_E=(2^E-c_u)/3^O\) is positive, realizes \(u\), has endpoint \(2^{E-N}\), and reaches \(1\) | Second conjunct of `Collatz.L582.partIII`; exact quotient `l582CompletionN` (`Content.lean:166`); named `completionPackage` (`Statement.lean:28`) | Both fences are explicit hypotheses, after the universal `u,E`. `l582_completion_num_identity`, `_positive`, `_realizes`, `_endpoint`, and `_reaches_one` assemble in `l582_completion_package` (`Content.lean:685`). The word-realization step at `Content.lean:224` explicitly extracts L260's `compositeIdentity` and `realizerExists` from `Collatz.L260.claim`; it then uses L260's residue-class translation `odd_dvd_transfer` and `realizes_add_two_pow`. This is the filed L260(T1) citation site, and the staged manifest independently reports `depends: ["L260"]`. |
| **(iv-a)** Every finite nonzero word has a positive convergent realizer | First conjunct of `Collatz.L582.partIV` (`Statement.lean:83`) | `l582_exists_admissible_exponent` chooses an exponent satisfying both fences; `l582_every_nonzero_word_has_convergent_completion` (`Content.lean:702`) returns a positive integer realizing the word and an iterate equal to \(1\). “Converges” is rendered as the page's explicit conclusion “reaches 1”; the deterministic \(1\leftrightarrow2\) tail is also proved below. |
| **(iv-b)** Tail \(0^{E-N}(10)^\infty\), with at least two zeros after the cutoff | First two conjuncts of `tailCertificatePackage` (`Statement.lean:64`) | `l582_completion_tail_before_terminal` (`Content.lean:418`) gives the exact positive power of two at every \(N\le s<E\); `l582_completion_tail_one` and `_two` (`Content.lean:505`, `:519`) give values \(1\) at \(E+2t\) and \(2\) at \(E+2t+1\). Hence the parity tail is literally the filed word. `E ≥ N+2` is retained at the `partIV` call site. |
| **(iv-c)** Every D3/pd certificate displayed inside \(u\) remains valid | Third and fourth conjuncts of `tailCertificatePackage` | `l582D3TermAt` (`Content.lean:541`) is exactly \(3v_2(T^{j+k}(n)+1)-2k\). `L582DisplayedD3Certificate` records an attained maximum with every relevant term displayed before \(N\); `L582D3CertificateAt` is the full-orbit counterpart. `l582_completion_preserves_displayed_d3` (`Content.lean:617`) preserves that general D3 value. `L582DisplayedPdInside`/`L582PdCertificateAt` and `l582_completion_preserves_displayed_pd` (`Content.lean:651`) state the present-dominated specialization. Thus “D3/pd” is not weakened to pd alone. |
| **(iv-d)** Every new tail contribution is negative; terminal ones contribute \(3-2k<0\) | Fifth conjunct of `tailCertificatePackage` | `l582_completion_tail_d3_neg` (`Content.lean:571`) proves all outside-prefix terms negative: before \(E\), \(v_2(2^a+1)=0\); from \(E\) onward, the orbit is \(1\) or \(2\), the valuation is at most one, and \(j<N\), \(E\ge N+2\) force \(k\ge3\). `l582_terminal_one_contribution_neg` (`Content.lean:680`) separately renders the filed formula \(3-2(E+2t-j)<0\). The \(k=0\) term is nonnegative, so a negative tail cannot change a displayed maximum. |

## Fidelity decisions and obstruction audit

1. **Integer/natural bridge.** Clause (iii) is stated over the exact
   integer quotient `l582CompletionN`. Clause (iv)'s \(v_2\) and
   `collatzT` vocabulary use its natural representative
   `l582CompletionNat`; `l582_completionNat_cast` proves equality once
   the numerator fence gives positivity. No truncation is used without
   that proof.
2. **D3 framework.** No open L527 theorem is consumed. The page uses D3/pd
   terminology only through the explicit score formula, so the lift defines
   that exact term and proves domination directly on the eventually periodic
   completion. This agrees with the dependency audit's conclusion that L260
   is the only claim premise.
3. **General D3 versus pd.** A first prototype encoded only the pd
   specialization. That would have under-rendered the slash phrase
   “D3/pd”; the final modules add an attained displayed maximum and prove
   both the general D3 and pd preservation statements.
4. **Proof-mechanism substitution in (ii).** The filed proof writes the
   \(3\)-adic induction explicitly. The final Lean proof invokes Mathlib's
   theorem for `orderOf (1+p)` to carry exactly that induction, while
   retaining the filed evenness step as explicit code. This changes no
   quantified statement or boundary case.
5. **No obstruction remains.** Every page clause has a surface
   declaration, proof, and fidelity pin. No definition mismatch, missing
   dependency, or silently strengthened hypothesis was found.

## Executed verification

From the filed/plain project:

```sh
cd .fractal/main.collatz.kernel/tmp/attack/attack_l582/lean
lake build
lake exe audit --emit
lake exe audit --check
grep -rn "sorry" Collatz/G2Divergence/L582_FiniteWordConvergentCompletion
```

Fresh final outputs are in
`.fractal/main.collatz.kernel/tmp/attack/filed_lake_build_final.log`,
`.fractal/main.collatz.kernel/tmp/attack/filed_audit_emit_final.log`,
`.fractal/main.collatz.kernel/tmp/attack/filed_audit_check_final.log`, and
`.fractal/main.collatz.kernel/tmp/attack/filed_sorry_grep_final.log`. The build completed 3108 jobs;
the audit reported 3294 constants, 98 modules, 25 claims, `AUDIT PASS`;
the grep exit was 1 with no match. The generated manifest's L582 module
list and empty L582 claim list are in
`.fractal/main.collatz.kernel/tmp/attack/filed_manifest_l582_modules_final.json`
and
`.fractal/main.collatz.kernel/tmp/attack/filed_manifest_l582_surface_final.json`.

From the staged-triple project:

```sh
cd .fractal/main.collatz.kernel/tmp/attack/attack_l582/surface/lean
lake build
lake exe audit --emit
lake exe audit --check
grep -rn "sorry" Collatz/G2Divergence/L582_FiniteWordConvergentCompletion
```

Fresh successful outputs are in
`.fractal/main.collatz.kernel/tmp/attack/surface_lake_build_03.log`,
`.fractal/main.collatz.kernel/tmp/attack/surface_audit_emit.log`,
`.fractal/main.collatz.kernel/tmp/attack/surface_audit_check.log`, and
`.fractal/main.collatz.kernel/tmp/attack/surface_sorry_grep.log`. The build completed 3111 jobs; the
audit reported 3309 constants, 101 modules, 26 claims, `AUDIT PASS`; the
grep exit was 1 with no match. The exact L582 manifest row is
`.fractal/main.collatz.kernel/tmp/attack/surface_manifest_l582.json`.
