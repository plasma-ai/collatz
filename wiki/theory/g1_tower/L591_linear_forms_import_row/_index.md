---
name: theory/g1_tower/L591_linear_forms_import_row
desc: |
  L591 (the explicit linear-forms import row, archimedean + 2-adic):
  three source-carried lower-bound theorems — the Matveev-lineage
  archimedean carrier (Ddamulira–Luca–Rakotomalala), the Yu-lineage
  2-adic bound (de Weger, CWI Tract 65), and Bugeaud–Laurent's
  sharper two-log 2-adic bound — with source-literal specializations,
  three consumer interfaces (C1–C3), the degenerate-case ledger, and
  the carded library sources. Consumed as published; single-source
  import on each leg. Map: none consumed.
tags: []
sources:
  - "M. Ddamulira, F. Luca, M. Rakotomalala, arXiv 1707.07229v1, §2, Theorem 2 (the Matveev-lineage quotation carrier; carded on the library card ddamulira_luca_rakotomalala_2017_matveev_carrier)"
  - "B. M. M. de Weger, Algorithms for Diophantine Equations, CWI Tract 65 (1989), Lemma 2.6, printed pp. 31–32 (the Yu-lineage primary carrier, including the full constant table; carded on the library card de_weger_1989_algorithms_diophantine_equations)"
  - "Y. Bugeaud, M. Laurent, J. Number Theory 61 (1996), Theorem 3 (the sharper two-log 2-adic source; the author copy is carded on the library card bugeaud_laurent_1996_padic_distance_powers)"
id: L591
statement: |
  Throughout, `log` means the real natural logarithm and `h` is the absolute
  logarithmic Weil height.  Put

      K_2 = (7/5)*30^5*2^{9/2},    K_3 = (7/5)*30^6*3^{9/2},    C_A := 24 K_3.

  These are deliberately source-literal constants, not optimized constants.

  ## A. Archimedean source statement

  The quotation carrier is Ddamulira–Luca–Rakotomalala, arXiv
  `1707.07229v1`, §2, Theorem 2 (PDF p. 2).  Its statement is the following.
  Let `L` be a real algebraic number field of degree `d_L`.  Let
  `eta_1, ..., eta_l in L` be different from `0, 1`,
  let `d_1, ..., d_l` be nonzero rational integers, and set

      D_0 = max{|d_1|, ..., |d_l|, 3},
      Delta = eta_1^{d_1} ... eta_l^{d_l} - 1.

  Choose `A_j` with

      A_j >= h'(eta_j) := max{d_L h(eta_j), |log eta_j|, 0.16}.

  The carrier literally calls the `A_j` “positive integers.”  If
  `Delta != 0`, it prints

      log|Delta| > -1.4*30^{l+3} l^{4.5} d_L^2
                   (1 + log d_L)(1 + log D_0) A_1 ... A_l.          (A.1)

  There is a typographical seam worth making explicit: the carrier's own
  application immediately chooses nonintegral `A_j`'s such as
  `log alpha`.  Nothing here relies on silently repairing that seam.
  Every corollary below uses **integer** `A_j`'s and is therefore valid
  under the statement exactly as printed.  The standard positive-real
  form would only improve the constants.

  In the rational case `d_L = 1`, (A.1) has respectively the
  constants `K_2, K_3`, and the coefficient height occurs only through
  `1 + log D_0 = log(eD_0)`, to the **first power**.

  ### A source-literal additive corollary

  Let `L = Σ_{j=1}^l d_j log eta_j`, let
  `B = max_j |d_j| >= 1`, and take integer `A_j`'s as above.  If `L != 0`,
  then, for `l = 2, 3`,

      |L| > exp{-4 K_l A_1 ... A_l log(eB)}.                        (A.2)

  Indeed, `log(e max(B, 3)) <= (21/10) log(eB)`.  If `|L| < 1`, then
  `|e^L - 1| < e|L|`; the resulting additive `1` is absorbed by the
  factor `4`, since `K_l A_1 ... A_l log(eB) > 1`.  If `|L| >= 1`,
  (A.2) is immediate.  Thus the first-power coefficient dependence is
  preserved when passing from the multiplicative form to the additive
  form.

  Two specializations will be used:

      |r log 3 - s log 2| > exp{-8 K_2 log(e max(r, s))}   (r, s >= 1).  (A.3)

  Here the literal integer choices are `A_1 = 2` for `3` and `A_2 = 1`
  for `2`.

  For coprime positive odd `a, b`, `a != b`, and `r, s >= 1`, put

      H(a, b) = max{log max(a, b), 0.16}.

  Then

      |r log 3 - s log 2 - log(b/a)|
      > exp{-C_A log 3 log 2 H(a, b) log(e max(r, s))}.             (A.4)

  To keep (A.4) literal, use `(eta_1, eta_2, eta_3) = (3, 2, a/b)`,
  integer parameters `A_1 = 2, A_2 = 1, A_3 = ceil(log max(a, b))`.
  Since `a != b` are odd, `max(a, b) >= 3`, whence
  `A_1 A_2 A_3 < 4 H(a, b)`.  Formula (A.2) therefore costs less than
  `16 K_3 H(a, b) log(e max(r, s))`, while

      C_A log 3 log 2 > 24 K_3 * 1 * (2/3) = 16 K_3.

  This proves the displayed, slightly enlarged, completely explicit
  constant without using the carrier's apparent “integer/real” typo.

  ## B. The Yu/de Weger 2-adic source statement

  The primary carrier is de Weger, *Algorithms for Diophantine
  Equations*, CWI Tract 65 (1989), Lemma 2.6, printed pp. 31–32.  Here is
  the complete notation needed to consume it.

  Let `alpha_1, ..., alpha_n` (`n >= 2`) be nonzero algebraic
  numbers, `L = Q(alpha_1, ..., alpha_n)`, `d = [L : Q]`,
  and `b_1, ..., b_n in Z`.  Let `P | p` have
  ramification index `e_P`, residue degree
  `f_P`, and normalization
  `ord_P(beta) = e_P ord_p(beta)`.  Choose a rational prime
  `q ∤ p(p^{f_P} - 1)`.  Choose

      V_j >= max{h(alpha_j), f_P log p / d},
      V_1 <= ... <= V_{n-1},    V_{n-1}^+ = max(1, V_{n-1}),
      B_0 >= min_{1<=j<=n, b_j != 0} |b_j|,    B_n >= |b_n|,
      B' >= max_{1<=j<=n-1} |b_j|,    B >= max(|b_1|, ..., |b_n|, 2),
      W >= max{log(1 + 3B/(4n)), log B_0, f_P log p / d}.           (B.1)

  Assume

      ord_P(alpha_j) = 0,    [L(alpha_1^{1/q}, ..., alpha_n^{1/q}) : L] = q^n,
      ord_p(b_n) <= ord_p(b_j)

  for every `j`, and
  `alpha_1^{b_1} ... alpha_n^{b_n} != 1`.  Then

      ord_P(alpha_1^{b_1} ... alpha_n^{b_n} - 1)
        < C_1(p,n) a_1^n n^{n+5/2} q^{2n} (q - 1) log^2(nq) *
          (p^{f_P} - 1) (2 + 1/(p-1))^n (f_P log p / d)^{-(n+2)} V_1 ... V_n *
          (W/(6n) + log(4d)) (log(4d V_{n-1}^+) + f_P log p / (8n)),    (B.2)

  where `a_1 = 56e/15` for `n <= 7`, and `a_1 = 8e/3` for `n >= 8`.
  The printed table is

      n          2       3       4       5       6       7       >=8
      C_1(2,n)   768523  476217  373024  318871  284931  261379  2770008
      C_1(3,n)   167881  104028  81486   69657   62243   57098   116055
      C'_1(p,n)  87055   53944   42255   36121   32276   24584   311077

  For `p >= 5`, the carrier states
  `C_1(p,n) = C'_1(p,n)(2 + 1/(p-1))^2`.  Its following remark says that
  Yu (1989) removes condition (2.1), with “more or less the same
  constants”; this draft does **not** transfer the printed constants to
  that later independence-free result.

  For `p = 2, L = Q, d = e_P = f_P = 1`, (B.2)
  becomes the exact cap

      Y_n = C_1(2,n) (56e/15)^n n^{n+5/2} q^{2n} (q - 1) log^2(nq)
            3^n (log 2)^{-(n+2)} V_1 ... V_n *
            (W/(6n) + log 4) (log(4 V_{n-1}^+) + log 2 / (8n)),
      ord_2(alpha_1^{b_1} ... alpha_n^{b_n} - 1) < Y_n,             (B.3)

  for rational odd 2-adic units satisfying the displayed Kummer and
  coefficient-order hypotheses.  In particular
  `C_1(2,2) = 768523`, `C_1(2,3) = 476217`, and the coefficient dependence
  in (B.3) is first power in `W ≍ log(eB)`; every other factor is
  shown.

  ## C. Bugeaud–Laurent's sharper two-log 2-adic source

  Bugeaud–Laurent, J. Number Theory 61 (1996), Theorem 3, uses
  `v(p) = 1` and

      Lambda = alpha_1^{b_1} - alpha_2^{b_2},

  where `b_1, b_2` are positive integers and `alpha_1, alpha_2` are
  algebraic `p`-adic units.  Put `K_v = Q_p(alpha_1, alpha_2)`;
  let `e, f` be its ramification and residue degrees,

      D = [Q(alpha_1, alpha_2) : Q] / f,

  and let `g` be the least positive integer for which both
  `alpha_i^g` are principal units (so `g | p^f - 1`).  Choose

      log A_i >= max{h(alpha_i), log p / D},
      b' = b_1/(D log A_2) + b_2/(D log A_1).

  If `alpha_1, alpha_2` are multiplicatively independent, then

      v(Lambda) <= (24 p g / ((p-1)(log p)^4)) D^4 *
        (max{log b' + log log p + 0.4, 10 log p / D, 10})^2 *
        log A_1 log A_2.                                            (C.1)

  Corollary 1 replaces `g` by `p^f - 1`.

  For positive odd `m` not a power of `3`, take
  `(p, alpha_1, alpha_2, b_1, b_2) = (2, 3, 1/m, d, 1)`.
  Then `f = D = g = 1`, and (C.1) gives the directly consumable display

      v_2(3^d m - 1) <= (48/(log 2)^4) log 3 log H_m *
        (max{log(d/log H_m + 1/log 3) + log log 2 + 0.4, 10})^2,    (C.2)

  where `H_m = max(m, 2)`.  If `m = 3^r`, multiplicative independence
  fails and the exact replacement is LTE:

      v_2(3^{d+r} - 1) = 1,             d + r odd,
                         2 + v_2(d+r),  d + r even.                 (C.3)

  Thus (B.3) supplies the general Yu first-`log B` alternative when
  its explicit Kummer rider is met; (C.2) supplies a rider-free,
  sharper two-log cap with a squared `log B` factor; and (C.3)
  closes its dependent face exactly.

  ## The three consumer interfaces

  ### C1. Consecutive-pd and arbitrary endpoint bridge forms

  Let `u = b/a` be in lowest terms with `a, b` positive odd, `a != b`,
  let `b_1, b_2 >= 1`, and put `B = max(b_1, b_2)`.  The import
  interface is exactly (A.4):

      |b_1 log 3 - b_2 log 2 - log(b/a)| > (eB)^{-C_M},
      C_M = C_A log 3 log 2 max(log M, 0.16),                       (I.1)

  whenever `a, b <= M`.  On the fiber-condition identity
  `Lambda = -epsilon log 2`, `log 2 < 1` gives

      epsilon > (eB)^{-C_M}.                                        (I.2)

  This is the exact import block and step 9 required by
  `pd_pair_three_log_exclusion`, and it is unchanged for a bridge of any
  hop distance because only the two endpoint mantissas enter.

  ### C2. Per-hop demanded valuations

  For an odd mantissa `m`, (C.2)–(C.3) is an unconditional effective
  cap on `g = v_2(3^d m - 1)`.  More generally, after reducing an odd
  rational `u`, apply (C.1) to
  `(alpha_1, alpha_2, b_1, b_2) = (3, u^{-1}, O, 1)`:

      v_2(3^O u - 1) <= (48/(log 2)^4) log 3 log H(u) *
        max{log(O/log H(u) + 1/log 3) + log log 2 + 0.4, 10}^2,     (I.3)

  on the multiplicatively independent face, where
  `log H(u) >= max(h(u), log 2)`; the dependent face is an exact
  two-term LTE computation.  If a first-power coefficient bound is
  needed instead, (B.3), with `n = 2` or `3`, supplies

      v_2(alpha_1^{b_1} ... alpha_n^{b_n} - 1) < Y_n
        = O_{q, V_1, ..., V_n}(log(eB)),                            (I.4)

  **only** under its printed Kummer-degree and coefficient-order
  hypotheses.  Equations (I.3)–(I.4), not a bare invocation of “Yu,”
  are the exact interface for `dlog_linear_forms_trichotomy`.

  ### C3. Effective ceiling for a fixed hop type

  Fix positive integers `(mu, mu', c)`, and consider positive solutions
  of

      2^a mu = 3^b mu' + c.                                         (I.5)

  Reduce `mu/mu' = s/t`.  If `s != t`, set

      A_T = ceil(max{log max(s, t), |log(s/t)|, 0.16}),    kappa_T = 8 K_3 A_T;

  if `s = t`, set `kappa_T = 8 K_2`.  Formula (A.2) gives

      (e max(a, b))^{-kappa_T}
        < a log 2 - b log 3 + log(mu/mu')
        = log(1 + c/(3^b mu'))
        < c/(3^b mu').                                              (I.6)

  Let `r_T` be the least `r >= 0` with
  `mu' + c <= 2^r mu`, and `R_T = 2 + r_T`.  Equation (I.5) gives
  `max(a, b) <= R_T(b+1)`.  Define `b_T` to be the least integer
  `b >= ceil(kappa_T) + 1` for which

      b log 3 >= log(c/mu') + kappa_T log(e R_T (b+1)).             (I.7)

  Certified logarithm intervals find `b_T` effectively.  It exists;
  past the search start the left side minus the right side is strictly
  increasing.  Every solution of (I.5) therefore satisfies

      b < b_T,    a <= R_T b_T.                                     (I.8)

  The 2-adic leg gives an independent ceiling on `a`.  Put
  `s_2 = v_2(mu), t_2 = v_2(mu'), h_2 = v_2(c)`.  If `t_2 != h_2`, then

      a + s_2 = min(t_2, h_2).

  If `t_2 = h_2 = j`, write `mu' = 2^j u'`, `c = 2^j v` with `u', v`
  odd.  Then

      a + s_2 - j = v_2(3^b - (-v/u')),                             (I.9)

  which is bounded by (C.1) for the independent pair
  `(3, -v/u')`, and by exact LTE in the dependent case.  Combining
  `b < b_T` with (I.9) gives a finite, computable second ceiling for
  `a`.  This is the bounded-type hop-ceiling interface; Bennett
  (2001) is the sharper Pillai-equation cross-check, not an input to
  (I.8).

  ## Degenerate-case ledger

  1. **Matveev multiplicative/additive form.**
     `e^L - 1 = 0` is equivalent to `L = 0` in these positive-real
     instantiations.  In (A.4), vanishing is
     `3^r a = 2^s b`, impossible because the left side is odd and the
     right side is even.  There is no exception under the displayed
     hypotheses `r, s >= 1`; the `u=1` slice is instead served by L328.
  2. **Two logarithms.**  `3^r = 2^s` is impossible for `r, s >= 1` by
     unique factorization.
  3. **Yu/de Weger.**  The theorem explicitly assumes
     `prod alpha_j^{b_j} != 1`.  On a Collatz bridge, L381's pair
     ledger gives
     `2^nu m_B = 3^O m_A + c'` with `c' > 0` odd, hence
     `Phi > 1` and `epsilon > 0`; this is the sign-site exclusion.
  4. **Bugeaud–Laurent.**  Equality
     `alpha_1^{b_1} = alpha_2^{b_2}` is excluded by multiplicative
     independence.  The dependent rational face is not discarded:
     (C.3), or its signed LTE analog, evaluates it exactly.
  5. **Fixed type.**  In (I.5), `c > 0` makes the form in (I.6)
     strictly positive.  If `c = 0`, the form vanishes exactly when the
     fixed ratio is the matching `2,3`-power ratio; but a fixed
     `(mu, mu')` admits AT MOST ONE exponent pair — two positive
     solutions of `2^a mu = 3^b mu'` cancel to `2^{a-a'} = 3^{b-b'}`,
     forcing `a = a'` and `b = b'` by unique factorization — so no
     fixed `c = 0` type carries an infinite affine family.  Either
     way the case is outside the positive Mersenne-carry type used by
     L579(i).

  The common Collatz sign-site is the `+1`: it creates the positive odd
  carry `c'` (the Mersenne number `2^g - 1` on a single hop, L579's
  type), which makes the endpoint form nonzero.  No
  off-fiber selection and no per-hop error accounting is used.

  ## Sources and provenance

  The three sources are carded in the library, each with its provenance
  line: `ddamulira_luca_rakotomalala_2017_matveev_carrier`
  (arXiv 1707.07229v1), `de_weger_1989_algorithms_diophantine_equations`
  (CWI Tract 65), and `bugeaud_laurent_1996_padic_distance_powers` (the
  author copy).  `python3 evidence/main.py` runs every
  display/degeneracy/bracket check.

  - Matveev leg: load-bearing quotation carrier read; its integer/real
    wording seam is neutralized by integer parameters.
  - Yu leg: load-bearing primary carrier read, including both printed
    pages and the full constant table.
  - Bugeaud–Laurent leg: load-bearing primary author copy read.
  - Mignotte–Voutier (2022/23) is the three-log sharpening bench;
    Palojärvi–Seppälä is a modern p-adic bench (Padé-approximation
    bounds, compared with Yu's in its Appendix A.2).  Neither is
    silently substituted for the statements above.

  This is a single-source import on each leg.  Theorems (A.1), (B.2),
  and (C.1) are not “verified” by the finite evidence: they are consumed
  as published.  The evidence checks transcribed constants, specialization
  algebra, exact finite witnesses, and negative controls only.
  [map: none consumed -- pure diophantine import row]
status: proved
tier: 0
depends_on: [L381, L328]
created: 2026-07-30T02:40:00Z
updated: 2026-10-07T22:49:57Z
---

# theory/g1_tower/L591_linear_forms_import_row

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L591_linear_forms_import_row/evidence/_index|evidence/]]: Runnable exact-arithmetic checks for the linear-forms import row:
specialization constants, certified near-convergent brackets,
degeneracies, and planted false bounds.

***

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames the effective
lanes this import row supplies with their Diophantine instruments]].

## Annotations of record

1. **The tight 21/10 bracket at B = 1.** The additive-corollary step uses
   `log(e·max(B,3)) <= (21/10)·log(eB)`; at `B = 1` this is
   `1 + log 3 = 2.09861… <= 2.1` — margin ≈ 0.0014. The bracket is tight
   there and the constant 21/10 is not slack; any tightening of the
   corollary must re-derive it.
2. **(B.3)'s displayed constant is the n <= 7 instantiation** (via
   `a_1 = 56e/15` for `n <= 7`); for `n >= 8` the printed `a_1 = 8e/3` and
   `C_1(2, >=8) = 2770008` replace it. The display is not uniform in n.

## Significance

The shared Diophantine instrument row: one card carrying, source-literally,
the three imported lower-bound theorems the effective lanes consume, so that
every consumer cites an interface — never a bare invocation of "Matveev" or
"Yu". Known consumers, by interface:
[[theory/g1_tower/L595_pd_pair_three_log_exclusion/_index|L595]] via C1/(I.1)–(I.2);
the `dlog_linear_forms_trichotomy` route via C2/(I.3)–(I.4); the
`bounded_type_hop_ceiling` route via C3/(I.5)–(I.9); the moving-threshold
bridge-height law ([[theory/g1_tower/L592_moving_threshold_bridge_height/_index|L592]])
via C1 with `C_M`. The row's corpus consumption is exactly its
`depends_on`: [[theory/g1_tower/L381_u2_collar/_index|L381]]'s pair ledger,
consumed in degenerate-ledger item 3, and
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]'s equal-ratio
`u = 1` slice, cited in degenerate-ledger item 1; otherwise it is the
import, and its "proof" is the cited sources.

## How to verify

This is a single-source import on each leg: theorems (A.1), (B.2), and (C.1)
are consumed as published and are NOT verified by the finite evidence. What
is checkable is checked: `evidence/main.py` runs every display, degeneracy,
and bracket check in exact integers or `fractions.Fraction` (specialization
algebra, certified near-convergent brackets, planted false bounds as
negative controls). The sources are carded on their library cards.

Shelf pointers for two of the legs. The archimedean quotation carrier's
Theorem 2 is carded at
[[../library/ddamulira_luca_rakotomalala_2017_matveev_carrier/theorem_2|Ddamulira–Luca–Rakotomalala, Theorem 2]]
(statement checked against the carrier's print, not against Matveev; the
carrier gives no proof). On the 2-adic leg, the print behind the tract's
quotation, Yu, Acta Arith. 53 (1989), Theorem 1
([[../library/yu_1989_linear_forms_padic_logarithms/theorem_1|carded]]), agrees
with the tract's statement and table, except that the tract's condition
on W is the simplified sufficient condition the print gives for Yu's
(0.4), with log B_0 kept in both of its cases.

## Current standing

Proved, tier 0 — author-recorded as an import row: the row's warrant is the
cited sources, consumed as published; the evidence checks transcribed
constants, specialization algebra, exact finite witnesses, and negative
controls only. An independent quantifier-by-quantifier fidelity audit
against the frozen shelf is described, without a retained record — a
fresh-context adversarial pass charged to refute, reading only bytes at
the pin of 2026-07-30: every displayed hypothesis, factor, and branch
condition of (A.1)/(B.2)/(C.1) was checked
against rendered source pages, and the three imports, their specializations, all
three consumer interfaces, and both annotations of record survived. The one
refuted surface was the former degenerate-ledger item-5 consequence (an infinite
affine family at a fixed `c = 0` type — false: cancellation forces
`2^{a-a'} = 3^{b-b'}`, so a fixed `(mu, mu')` admits at most one exponent pair,
exactly as the repaired item states). A further non-author check re-derived
the integer-`A_j` discipline (every corollary uses integer `A_j`), the
`A_1 A_2 A_3 < 4H(a,b)` step, and the `C_A log 3 log 2 > 16 K_3` step by hand
(`24·1·(2/3) = 16` exact; `log 3 · log 2 > 2/3`), finding no defect. No
report, grade or verification record of either pass is retained in this
repository, so they confer no tier. The frontmatter carries the
statement's real consumption: L381's pair ledger,
consumed in degenerate-ledger item 3, and L328's `u = 1` slice, cited in
degenerate-ledger item 1. No novelty assertion is made. On 2026-10-07 the
statement's C1 hypotheses were corrected from "`a, b` positive odd, `a != b`"
to the same with `b_1, b_2 >= 1` added, the hypothesis `r, s >= 1` that (A.4)
carries in the same statement. On 2026-10-07 the statement's closing sentence
was corrected from "the positive odd Mersenne carry `c'`" to "the positive odd
carry `c'` (the Mersenne number `2^g - 1` on a single hop, L579's type)", since
L381's carry ledger (`_proof.md`, Lemma D2(iv)) makes `c'` a sum of
3-power-times-2-power terms that is Mersenne only on a single hop. On
2026-10-07 the statement's provenance list was corrected from calling
Palojärvi–Seppälä "the modern Yu-line bench" to a p-adic bench by Padé
approximation compared with Yu's bounds, as the paper's abstract and
Appendix A.2 (page 30) state and its library card records. On 2026-10-13 the
statement's sources paragraph was corrected from "The three source files are
held on their library cards" to "The three sources are carded in the
library", and its three legs from calling their carriers "held" to "read",
when the library stopped holding the three papers' files, since no license on
record permits their redistribution.

## Roadmap

- [x] Statement, pins, interfaces, degenerate-case ledger, and runnable
  evidence filed; the source route on L428's ladder points here.
- [x] Independent quantifier-by-quantifier source-fidelity audit against
  the frozen shelf described (at the pin above; sources, specializations,
  interfaces, and annotations survived; the degenerate-ledger item-5
  consequence refuted and repaired in place); no record retained.
- [x] The three sources carded on their library cards.
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- an
  independent fidelity audit's report naming its subject by date and
  paths, and a grade by a grader distinct from author and reviewer.
