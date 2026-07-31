# REPORT — ratio_corridor_tif_kill independent audit

## Header block

- **Vehicle:** `main.collatz.verify_ratio_corridor`, independent verify
  steward, charged to refute.
- **Branch:** `main.collatz.verify_ratio_corridor`.
- **Candidate standing:** tier-0 candidate only. This report neither promotes
  it nor changes any corpus tier.
- **Committed statement pin:** scout commit `02a6bcdb`, row
  `.fractal/main.collatz.scout/memory/leads.md:3248`
  (`ratio_corridor_tif_kill`).
- **Corpus-context pin:** `e6870cdc2986eeecde8f1314de3e7c2674313b85`.
  Parent directive EB400B38 confirms that this is the live commission pin and
  that the step-template literal `363fde28...` is stale and void.
- **Frozen custody bytes read, relative to this worktree:**

  - `../main.collatz.scout/.fractal/main.collatz.scout/tmp/experiment/04_fibonacci_mahler_ray/depth/CANDIDATE_PROOF.md`,
    sha256
    `ddfd1b4c1b5ee4ea12ff7836c8f2cb14625e1d621f2314d9e168e66e88418664`;
  - `../main.collatz.scout/.fractal/main.collatz.scout/tmp/experiment/04_fibonacci_mahler_ray/depth/output.json`,
    sha256
    `c6f9fc9c30affa39888dc2f5f1d6fd06986f271610dd1eb03f207037f89b8a79`;
  - `../main.collatz.scout/.fractal/main.collatz.scout/tmp/experiment/04_fibonacci_mahler_ray/depth/gap_criterion_audit.py`,
    sha256
    `100f15b2f813e9cf184b6684c29312f3b4a0ca85ee0d6d7e20ba63c08f59c236`.

- **Sanctioned corpus and charter reads:**
  `README.md`, `wiki/anatomy.md`, `wiki/nodes/verify.md`,
  `math/lemmas.md`,
  `math/g1_tower/L601_tape_infinitude_form/_index.md`, and
  `math/spine_potential/L527_g1_tower_kill/_index.md`. The live dependency
  read was `git show main.collatz:math/lemmas.md`. Operational reads were
  confined to this node's own plan, isolation record, scripts, radio metadata,
  and the radio/fractal/wiki skill instructions. No adjacent scout audit,
  derivation, literature, source, output, or sibling-candidate file was read.
- **Independent keeper leg:**
  `.fractal/main.collatz.verify_ratio_corridor/scripts/ratio_corridor_independent.py`.
  It uses Python's standard-library `int` and `Fraction` only.

## (a) Restatement

**Theorem A, as frozen.** Let \(e_0,e_1,\ldots\) be nonnegative
integers with \(e_0\le e_1\le\cdots\), and let
\(c_0,c_1,\ldots\in\mathbb Z_{>0}\). Define

\[
  \ell_i=e_i+v_2(c_i),\qquad
  S=\sum_{i=0}^{\infty}c_i(2/3)^{e_i}.
\]

Assume:

1. \((\ell_i)\) is strictly increasing;
2. the displayed series converges in \(\mathbb Q_2\);
3. the corresponding positive real series converges in \(\mathbb R\); and
4. with \(\lambda=\log_2 3\),
   \[
   \limsup_{n\to\infty}
   \bigl(\ell_n-\lambda e_{n-1}\bigr)=+\infty.
   \]

Then the 2-adic sum \(S\) is not rational. The real and 2-adic limits
are not identified: positivity and real convergence are used only to bound
finite partial sums.

**Word corollary, as frozen.** For arbitrary positive integer run and gap
sequences \(d_i,g_i\), put

\[
 w(d,g)=1^{d_0}0^{g_0}1^{d_1}0^{g_1}\cdots,\qquad
 D_i=\sum_{h=0}^i d_h,\quad G_i=\sum_{h=0}^i g_h,
\]

with \(D_{-1}=G_{-1}=0\). If one fixed integer \(G\) satisfies
\(1\le g_i\le G\) for every \(i\), and if

\[
 \frac{d_{i+1}}{d_i}\longrightarrow\rho
 \quad\text{with the two endpoints open:}\quad
 \log_2 3<\rho<\frac53,
\]

then \(w(d,g)\) satisfies `DIV*` and `WordH1`, while its 2-adic seed is
irrational. In particular, the seed has infinitely many nonzero binary
digits. Its exact seed expansion is

\[
 \nu(w(d,g))
 =-1-\sum_{i\ge0}
 2^{G_{i-1}}\bigl(2^{g_i}-1\bigr)(2/3)^{D_i}.
\]

For the single-zero specialization \(g_i=1\), writing \(E_i=D_i\), this
is exactly

\[
 \nu=-1-\sum_{i\ge0}2^i(2/3)^{E_i},
 \qquad
 \limsup_n\{n+E_n-\lambda E_{n-1}\}=+\infty.
\]

The finite-prefix reading is that prepending any finite parity word applies
a nonconstant rational affine map to the tail seed, so it preserves
rationality and irrationality.

**Fibonacci consequence and fences.** For every pair of integers
\(m\ge1,c\ge4\), the unit-gap word with
\(d_i=mF_{i+c}\) is in the open corridor because
\(\log_2 3<8/5<\varphi<5/3\). It has

\[
 E_i=m(F_{i+c+2}-F_{c+1})
\]

and hence the displayed unit-gap seed is irrational. This includes
\(w_{\rm Fib}\) at \((m,c)=(1,4)\). Nothing is asserted at either ratio
endpoint, for unbounded gaps, for the remaining L527 classes, or for L527
itself. The frozen artifact labels all of this a candidate proof, tier 0.

**Committed-row fidelity.** The row and proof agree on Theorem A's
hypotheses and conclusion, the bounded-positive-gap word class, both open
corridor endpoints, `DIV*`, `WordH1`, irrationality, and the full
\((m,c)\) Fibonacci family. The row is compressed prose and should inherit
the proof's explicit \(e_i\in\mathbb Z_{\ge0}\) fence when minted. The
commission seed's assertion that the row records file shas is false: the row
is path-pinned only. The seed also says that the row records 34,867 checks;
the row records no check count.

## (b) Checklist verdicts

**Canonical modes.**

1. **“Almost all” upgraded to “all” — PASS.** The theorem is pointwise for
   every sequence satisfying its hypotheses. The corridor proof uses the
   actual ratio limit and one bound \(G\) belonging to the given schedule;
   it does not extrapolate a density-one subclass.
2. **Induction presupposing termination — NOT APPLICABLE.** No orbit
   termination or descent induction occurs. The Fibonacci identities are
   elementary identities at every finite index.
3. **Probabilistic or averaging heuristic as proof — NOT APPLICABLE.**
   Every inference is deterministic.
4. **Circular use of a Collatz-equivalent statement — PASS for the direct
   theorem; dependency caveat filed in (e).** The irrationality and corridor
   statements do not assume L527 or TIF*. Calling the result an L527-facing
   “TIF* kill” invokes L601's tier-0 equivalence only as a wrapper; that
   wrapper cannot acquire a stronger warrant from this report.
5. **Exceptional sets dropped from a density argument — NOT APPLICABLE.**
   There is no density argument or exceptional set.
6. **2-adic conjugacy misuse — PASS.** The proof concludes that an abstract
   word's seed is irrational in \(\mathbb Q_2\); it never infers that every
   abstract word is a positive-integer orbit. Real convergence is used only
   on positive finite sums, never to identify the real and 2-adic limits.
7. **Finite verification treated as more than base-case coverage — PASS for
   the mathematics.** The frozen checker calls itself a finite audit and
   points to the quantified proof. The independent output does the same.
   The separate check-count metadata defect is item 13 below.
8. **Relaxed/averaged convergence substituted for the actual orbit —
   PASS.** The two series hypotheses apply to the exact compressed seed
   series, and `DIV*` is proved for the exact word.

**Named patterns.**

9. **Model-class transport instead of entailment — NOT APPLICABLE.** No
   axiom-system or certificate-class extension is classified.
10. **Finite instances asserted uniform over an infinite family — PASS.**
    The quantified argument supplies the family result. Its transient
    thresholds may depend on the schedule and on \(G\); no uniform rate or
    threshold is claimed.
11. **Consequence sentences as claim surfaces — PASS.** Separately checked:
    Theorem A's irrationality; the whole-run formula; `DIV*`; `WordH1`;
    infinitely many binary digits; the Fibonacci exponent formula and family;
    the two open endpoint fences; and the explicit statement that L527 is not
    closed. Each follows as re-derived below.
12. **Sequence quantifiers and inventory bounds — PASS, with a drafting
    repair.** The frozen proof quantifies all indices \(i\ge0\), positive
    integer \(d_i,g_i\), a schedule-specific finite gap bound \(G\), and the
    exact ratio limit. When the compressed committed row is minted as a claim,
    it should spell out \(e_i\in\mathbb Z_{\ge0}\) rather than leave that
    domain to the proof's notation.
13. **Reproducibility notes are claims — FINDING.** The author's copied
    checker printed 34,903 checks and reproduced frozen `output.json`
    byte-for-byte. The seed says 34,867, a discrepancy of 36; the committed
    row states no count. Repair: replace the seed's 34,867 statement by
    “frozen output and rerun: 34,903; row: no count,” and either add a custody
    digest manifest to the row or call it path-pinned. This metadata defect
    does not refute the mathematical statement.
14. **Verdict words spelled in full — PASS.** This report uses only the full
    verdict word in its verdict-bearing surfaces.
15. **Certified-bracket functions fail loudly — NOT APPLICABLE.** Neither
    checker returns numerical brackets. All logarithmic comparisons in the
    independent leg are exact integer power inequalities.
16. **Harness leg with no failing input — PASS.** Every independent output
    section names the input that makes it fail. Examples include a
    cylinder/compressed sign mismatch, a wrong tail valuation, a raw H1 score
    mismatch, a bounded rational congruence hit, or a failed control identity.

## (c) Weakest steps re-derived

**1. Whole-run summation and sign.** For a parity word
\(\omega_0,\omega_1,\ldots\), let
\(O_N=\sum_{j<N}\omega_j\) and

\[
 C_0=0,\qquad C_{N+1}=3^{\omega_N}C_N+\omega_N2^N.
\]

Induction on \(N\) gives

\[
 C_N3^{-O_N}
 =\sum_{\substack{0\le j<N\\\omega_j=1}}
 2^j3^{-O_{j+1}},
\]

so the compatible cylinder residue is the negative of this sum. In block
\(i\), a 1 at offset \(0\le t<d_i\) has position
\(D_{i-1}+G_{i-1}+t\) and is the
\((D_{i-1}+t+1)\)-st 1. Direct geometric summation therefore gives the
block deposit

\[
 2^{G_{i-1}}
 \left((2/3)^{D_{i-1}}-(2/3)^{D_i}\right).
\]

Put \(q_i=2^{G_{i-1}}\), \(a_i=(2/3)^{D_i}\), and \(a_{-1}=1\).
For every \(N\ge0\), a direct rearrangement of the finite sum gives

\[
\sum_{i=0}^Nq_i(a_{i-1}-a_i)
=1+\sum_{i=0}^{N-1}q_i(2^{g_i}-1)a_i-q_Na_N.
\]

The boundary has 2-adic valuation \(G_{N-1}+D_N\to\infty\). If the
positive compressed real series converges, then
\(0\le q_Na_N\le q_N(2^{g_N}-1)a_N\to0\) in \(\mathbb R\).
This proves the frozen seed identity, including its minus sign. For unit
gaps, \(G_{i-1}=i\) and \(2^{g_i}-1=1\), yielding the stated formula.

**2. Unique first-tail valuation and the same finite numerator.** In
Theorem A, the \(i\)-th term has valuation \(\ell_i\). Strict increase
over integers implies that after removing the first \(n\) terms, every
term after the \(n\)-th is divisible by one further power of two.
Convergence in \(\mathbb Q_2\) then gives

\[
 v_2(R_n)=\ell_n,\qquad
 R_n=S-\frac{P_n}{3^{e_{n-1}}},
\]

where, using the nondecreasing integer-exponent hypothesis,

\[
 P_n=\sum_{i=0}^{n-1}
 c_i2^{e_i}3^{e_{n-1}-e_i}\in\mathbb Z
 \quad(n\ge1).
\]

If \(S=a/b\), with \(a,b\in\mathbb Z\) and \(b>0\), define the single
integer

\[
 N_n=a3^{e_{n-1}}-bP_n.
\]

Since \(R_n=N_n/(b3^{e_{n-1}})\),
\[
 v_2(N_n)=\ell_n+v_2(b),
\]
including even presentations of \(b\). The unique-tail result also gives
\(N_n\ne0\). Positivity and real convergence, without comparing the two
infinite limits, give

\[
 0\le P_n/3^{e_{n-1}}\le C_{c,e}
\]

and hence, for the same \(N_n\),

\[
 0<|N_n|\le(|a|+bC_{c,e})3^{e_{n-1}}.
\]

Because a nonzero integer satisfies \(2^{v_2(N_n)}\le|N_n|\), one obtains

\[
 \ell_n-\lambda e_{n-1}
 \le\log_2(|a|+bC_{c,e})-v_2(b)
\]

for every \(n\ge1\), contradicting the limsup hypothesis. The
nondecreasing \(e_i\), strict \(\ell_i\), positive-real convergence, and
limsup hypotheses are thus used at distinct, visible lines.

**3. Corridor membership (`DIV*`, `WordH1`, and irrationality).** For the
compressed coefficients

\[
 c_i=2^{G_{i-1}}(2^{g_i}-1),\qquad e_i=D_i,
\]

the odd Mersenne factor gives
\(\ell_i=D_i+G_{i-1}\), and
\(\ell_{i+1}-\ell_i=d_{i+1}+g_i>0\). Consecutive positive real terms
have ratio at most

\[
 2^G(2^G-1)(2/3)^{d_{i+1}}\longrightarrow0,
\]

because \(\rho>1\) forces \(d_i\to\infty\). Also
\[
 \frac{D_{n-1}}{d_n}\longrightarrow\frac1{\rho-1},
 \qquad \frac n{d_n}\longrightarrow0.
\]

The first limit follows either from Stolz--Cesàro or directly by trapping
the backward geometric sum using
\(\rho-\varepsilon<d_{i+1}/d_i<\rho+\varepsilon\). Therefore

\[
\frac{D_n+G_{n-1}-\lambda D_{n-1}}{d_n}
\longrightarrow
\frac{\rho-\lambda}{\rho-1}>0.
\]

This supplies Theorem A's limsup and proves irrationality.

For `DIV*`, the word factor \(P_N=3^{O_N}/2^N\) is multiplied across
block \(i\) by \(3^{d_i}/2^{d_i+g_i}\to\infty\). These factors are
eventually at least \(2\). Within a block \(P_N\) rises through its 1s
and loses at most the fixed factor \(2^G\) through its zeros, so every
position's \(P_N\) tends to infinity. Since
`divScale` \(=P_N(1+S_N)\ge P_N\), `DIV*` follows.

For `WordH1`, let \(r_i=D_{i-1}+G_{i-1}\) be block \(i\)'s start and
let
\[
 A_i=3d_i-2r_i,\qquad
 \Delta_i=A_i-A_{i+1}=5d_i+2g_i-3d_{i+1}.
\]
The upper corridor fence makes \(\Delta_i>0\) eventually, so all later
anchor scores are below \(A_{i+1}\). A zero at offset \(z\) after the
run is beaten by the next anchor by
\(3d_{i+1}-2(g_i-z)>0\) eventually. At offset \(j\) in the current
1-run, the score is \(A_i-5j\); hence that position is present-dominated
exactly when \(5j\le\Delta_i\). For all sufficiently large \(i\), the
least depth among these positions is
\[
 d_i-\lfloor\Delta_i/5\rfloor,
\qquad
\frac{d_i-\lfloor\Delta_i/5\rfloor}{d_i}\longrightarrow\frac{3\rho}{5}>0.
\]
All later zero positions are non-pd, so every sufficiently late pd
depth tends to infinity. This is precisely the eventual `WordH1`
quantifier. The finite cases where the next anchor has not yet beaten a
long gap are harmless and were explicitly found by the attack harness.

**4. Prefix stability.** For a finite prefix \(u\) of length \(p\), with
\(k\) ones and carry \(C_u\), its affine composition is
\[
 T^p(x)=\frac{3^kx+C_u}{2^p}.
\]
If \(t\) is the 2-adic seed of the tail, the full seed is
\[
 x=\frac{2^pt-C_u}{3^k}.
\]
Both coefficients are rational and the coefficient of \(t\) is nonzero;
the inverse formula is the preceding display for \(T^p(x)\). Thus
\(x\in\mathbb Q\) iff \(t\in\mathbb Q\), proving both rational and
irrational prefix stability. Neither the frozen proof nor the committed row
states this as a labeled lemma; if it is intended as filed support, the repair
is to add this two-line affine lemma. It is not needed for a word already
quantified from block \(0\).

**5. Fibonacci specialization.** The sum identity
\(\sum_{h=0}^iF_{h+c}=F_{i+c+2}-F_{c+1}\) gives the asserted \(E_i\).
The exact identities
\[
 5d_i-3d_{i+1}+2=mF_{i+c-4}+2>0
\]
and
\[
 5E_n-8E_{n-1}
 =m(F_{n+c-4}+3F_{c+1})>0
\]
check the H1 and lower-gap signs without decimals. Finally,
\(3^5<2^8\), \(\sqrt5>11/5\), and \(\sqrt5<7/3\) give
\(\lambda<8/5<\varphi<5/3\).

## (d) Strongest attack

**Interior schedule and separation hunt.** The independent harness attacked
four exact families: rounded powers with limiting ratios
\(158497/100000\), \(13/8\), and \(499999/300000\), plus an alternating
rational perturbation tending to \(13/8\). The closest lower schedule is
certified inside without decimals:

\[
 3^{306}<2^{485},\qquad
 158497\cdot306-485\cdot100000=82>0,
\]

and \(3\cdot158497<5\cdot100000\). The near-upper schedule has
\(5\cdot300000-3\cdot499999=3>0\). Irregular gaps ranged from 1 through
7. In the finite inventories the lower-gap certificate became positive by
index 1; even after inserting a hypothetical 4096-bit Archimedean prefactor,
the last first-separation index was 45 (the near-lower family). Direct
suffix maxima over 41,806 individual word positions agreed with the H1
classification, with finite-transient starts 0 or 2. No interior schedule
made the valuation and real bound fail to separate.

The same bit-generated corridor seed
\[
d_0=5,\quad d_1=9,\quad
d_n=d_{n-1}+d_{n-2}+\mathbf1_{4\mid n}
\]
has ratio limit \(\varphi\) and gaps cycling \(4,1,5,2,3\). Its cylinder
residue modulo \(2^{4096}\) was exhaustively tested against every reduced
rational \(a/b\) with odd \(1\le b\le511\) and \(|a|\le10^6\); there were
no hits. This bounded congruence search is attack evidence only, not the
proof of irrationality.

**Mutation teeth and the two required rational controls.**

- With \(e_i=i\),
  \[
  \sum_{i\ge0}2^i(2/3)^i=\sum_{i\ge0}(4/3)^i=-3
  \quad\text{in }\mathbb Q_2.
  \]
  Its 2-adic terms tend to zero, and
  \(n+e_n-\lambda e_{n-1}=2n-\lambda(n-1)\to+\infty\) because
  \(\lambda<2\), but the real terms do not tend to zero. Thus deletion of
  real convergence admits a rational counterexample.
- With \(e_i=2i\),
  \[
  \sum_{i\ge0}2^i(2/3)^{2i}
  =\sum_{i\ge0}(8/9)^i=9
  \]
  in both completions. Its gap
  \(3n-2\lambda(n-1)\to-\infty\), since
  \(\lambda>3/2\). Thus deletion of the limsup condition also admits a
  rational counterexample.
- Strict valuation increase is used genuinely: for
  \(e=[10,10]\), \(c=[1,31]\), the two terms both have valuation 10 but
  their two-term sum has valuation 15.
- Monotonicity of \(e_i\) is used to make \(P_n\) integral: the mutation
  \(e=[3,1]\) puts \(3^{-2}\) into the proposed common numerator.
- Positivity is used at both the real bound and cancellation step:
  \(c=[1,-1]\) deletes both at once.

The first raw H1 run found the concrete finite transient
`middle, block 1`, where \(3d_2\le2g_1\), so the next anchor did not yet
beat that gap. The theorem says “eventually,” and the corrected harness
begins only after both eventual inequalities hold. This failed attack
confirms that the eventual quantifier cannot be silently strengthened to a
from-the-first-block assertion.

**Author checker re-run.** The checker was copied, sha-verified, inspected
for writes, and executed only in this node's scratch. Command:

```sh
timeout 90s python3 \
  .fractal/main.collatz.verify_ratio_corridor/tmp/execute/author_gap_criterion_audit.py \
  | tee .fractal/main.collatz.verify_ratio_corridor/tmp/execute/author_rerun_output.json
```

Printed output:

```json
{
  "arithmetic": "exact integers and Fraction; no floating point",
  "bounds": {
    "compression_gaps": "cyclic 1,2,3",
    "compression_rows": 15,
    "fibonacci_indices": [0, 59],
    "fibonacci_scales": [1, 8],
    "fibonacci_shifts": [4, 12],
    "rational_control_n": [1, 40],
    "rounded_schedule_indices": [0, 80],
    "tail_gap_patterns": ["unit", "cyclic 1,2,3"],
    "tail_modulus_bits": 4096,
    "tail_n": [1, 12]
  },
  "checks": 34903,
  "corridor_and_mutations": {
    "bounded_gap_pattern": "cyclic 1,2,3,4",
    "interior_anchor_from": 0,
    "interior_gap_from": 1,
    "interior_ratio": "13/8",
    "lower_gap_negative_from": 13,
    "lower_ratio_mutation": "3/2",
    "upper_anchor_failure_from": 8,
    "upper_ratio_mutation": "17/10"
  },
  "fibonacci": {
    "all_exact_checks": true,
    "anchor_drop": "5d_i-3d_(i+1)+2=mF_(i+c-4)+2",
    "family_rows": 72,
    "identity": "5E_n-8E_(n-1)=m(F_(n+c-4)+3F_(c+1))",
    "minimum_checked_pd_depth": 3
  },
  "general_block_criterion": {
    "coefficient": "2^G_(i-1) * (2^g_i - 1)",
    "gap": "d_i - log2(P_at_block_start)",
    "term_valuation": "D_i + G_(i-1)",
    "variable_gap_compression_checked": true
  },
  "rational_controls": {
    "e_i=2i": {
      "gap": "tends to -infinity",
      "purpose": "gap hypothesis removal",
      "q2_and_real_sum": "9"
    },
    "e_i=i": {
      "purpose": "real-convergence hypothesis removal",
      "q2_sum": "-3",
      "real": "diverges"
    },
    "even_denominator_presentations_checked": true,
    "rows": 160
  },
  "scope": "finite exact audit of identities and controls; quantified proof is in CANDIDATE_PROOF.md",
  "tail_valuation": {
    "all_exact_checks": true,
    "identity": "v2(tail_n)=D_n+G_(n-1)",
    "rows": 24
  }
}
```

`cmp -l` against frozen `output.json` printed nothing, and the rerun
output had the same sha256
`c6f9fc9c30affa39888dc2f5f1d6fd06986f271610dd1eb03f207037f89b8a79`.
Thus the actual and frozen counts are 34,903; the seed's 34,867 is wrong,
and the committed row gives no count.

**Structurally disjoint reproduction.** The author starts with compressed
block terms and checks their valuations. The keeper leg instead generates
the seed bit-by-bit from \(C_{N+1}=3^{\omega_N}C_N+\omega_N2^N\),
subtracts compressed prefixes only after that independent generation, and
computes H1 by raw suffix maxima over individual positions. Its Fibonacci
grid \(m=9,\ldots,13\), \(c=13,\ldots,17\) does not overlap the author's
recorded grid. A summation-by-parts or preassigned-tail bug therefore cannot
make both seed routes agree.

Exact rerun command (Python 3.13.12 scratch venv, standard library only):

```sh
timeout 90s \
  .fractal/main.collatz.verify_ratio_corridor/tmp/venv/bin/python \
  .fractal/main.collatz.verify_ratio_corridor/scripts/ratio_corridor_independent.py \
  | tee .fractal/main.collatz.verify_ratio_corridor/tmp/execute/independent_output.json
```

Printed output:

```json
{
  "arithmetic": "exact int and Fraction only; no floating point",
  "checks": 39985,
  "controls": {
    "e_i=2i": {
      "gap_tooth": "lambda > 19/12 makes the gap tend to -infinity",
      "modulus_bits": 521,
      "q2_and_real": "9",
      "terms_needed": 174
    },
    "e_i=i": {
      "gap_tooth": "lambda < 2",
      "modulus_bits": 521,
      "q2_residue": "-3",
      "real_tooth": "term ratio 4/3 > 1",
      "terms_needed": 261
    },
    "failure_input": "a wrong control residue or an (a,b,n) row whose N_n is zero, has wrong v2, or violates the real bound",
    "same_numerator_rows": 180
  },
  "corridor_attack": {
    "middle": {
      "anchor_start": 0,
      "gap_bound_start": 1,
      "ratio": "13/8",
      "score_attack": {
        "anchor_start": 2,
        "blocks": 18,
        "first_min_pd_depth": 1,
        "last_min_pd_depth": 2304,
        "positions": 10058
      },
      "separation_4096_index": 23
    },
    "near_lower": {
      "anchor_start": 0,
      "gap_bound_start": 1,
      "ratio": "158497/100000",
      "score_attack": {
        "anchor_start": 0,
        "blocks": 18,
        "first_min_pd_depth": 1,
        "last_min_pd_depth": 1508,
        "positions": 6873
      },
      "separation_4096_index": 45
    },
    "near_upper": {
      "anchor_start": 0,
      "gap_bound_start": 1,
      "ratio": "499999/300000",
      "score_attack": {
        "anchor_start": 2,
        "blocks": 18,
        "first_min_pd_depth": 3,
        "last_min_pd_depth": 3544,
        "positions": 14845
      },
      "separation_4096_index": 21
    },
    "slow_oscillation": {
      "anchor_start": 0,
      "gap_bound_start": 1,
      "ratio": "13/8",
      "score_attack": {
        "anchor_start": 0,
        "blocks": 18,
        "first_min_pd_depth": 1,
        "last_min_pd_depth": 2284,
        "positions": 10030
      },
      "separation_4096_index": 24
    }
  },
  "disjointness": {
    "author_route": "compressed-term identities and per-term modular tail sums",
    "shared_bug_class_avoided": "the seed residue never uses summation by parts or a preassigned least-valuation term",
    "verifier_route": "bitwise cylinder-carry recursion, raw position-score suffix maxima, and a nonoverlapping Fibonacci parameter grid"
  },
  "div_star_attack": {
    "middle": {"checked_blocks": 24, "multiplier_gt_one_from": 4},
    "near_lower": {"checked_blocks": 24, "multiplier_gt_one_from": 3},
    "near_upper": {"checked_blocks": 24, "multiplier_gt_one_from": 4},
    "slow_oscillation": {"checked_blocks": 24, "multiplier_gt_one_from": 4}
  },
  "fibonacci": {
    "c_range": [13, 17],
    "failure_input": "a listed (m,c,i) violating an exponent, anchor, or 8/5-gap identity",
    "indices": [0, 30],
    "m_range": [9, 13],
    "minimum_checked_pd_depth": 2036,
    "rows": 25
  },
  "hypothesis_mutations": {
    "failure_input": "a mutation that leaves the cited proof line valid",
    "nondecreasing_e": "e=[3,1]: the proposed common numerator contains 3^(-2)",
    "positivity": "c=[1,-1]: the positive partial-sum bound and unique tail fail",
    "strict_l": "e=[10,10], c=[1,31]: term valuations 10, two-term tail valuation 15"
  },
  "prefix_stability": {
    "failure_input": "a listed prefix/tail failing the affine seed formula or rational round trip",
    "rows": [
      {"carry": 1, "length": 1, "ones": 1},
      {"carry": 10, "length": 4, "ones": 2},
      {"carry": 151, "length": 7, "ones": 4}
    ]
  },
  "rational_seed_hunt": {
    "failure_input": "a reduced a/b in the stated box with a congruent cylinder residue",
    "hits": [],
    "modulus_bits": 4096,
    "numerator_abs_max": 1000000,
    "odd_denominator_range": [1, 511],
    "seed": "bounded-perturbation Fibonacci depths; gaps cycle 4,1,5,2,3"
  },
  "scope": "finite exact refutation hunt plus independent derivations",
  "whole_run_and_tail": {
    "failure_input": "a cylinder/compressed sign mismatch or tail v2 != D_n+G_(n-1)",
    "included_compressed_blocks": 14,
    "modulus_bits": 8192,
    "seed": "bounded-perturbation Fibonacci depths; gaps cycle 4,1,5,2,3",
    "tail_rows": [
      {"n": 0, "valuation": 5},
      {"n": 1, "valuation": 18},
      {"n": 2, "valuation": 33},
      {"n": 3, "valuation": 61},
      {"n": 4, "valuation": 101},
      {"n": 5, "valuation": 165},
      {"n": 6, "valuation": 268},
      {"n": 7, "valuation": 429},
      {"n": 8, "valuation": 694},
      {"n": 9, "valuation": 1116},
      {"n": 10, "valuation": 1799},
      {"n": 11, "valuation": 2903},
      {"n": 12, "valuation": 4685},
      {"n": 13, "valuation": 7571}
    ]
  }
}
```

The displayed JSON is a compact transcription of the actual output; the
complete machine output, including every `failure_input` string and
`ratio_limit_reason`, is preserved at
`.fractal/main.collatz.verify_ratio_corridor/tmp/execute/independent_output.json`.

## (e) Dependency check

At filing time the live authority is
`git show main.collatz:math/lemmas.md`, with `main.collatz` at
`5b452fa9fb5e61463189df82519fdd0ab2ec0603`.

| Row | Live standing | Use here | Dependency verdict |
|---|---|---|---|
| L260 | proved, tier 2, no stale mark | Shortcut-map and parity-before-step convention | Terminology/convention; admissible and independently instantiated by the cylinder recursion. |
| L261 | proved, tier 2, no stale mark | Exact rational fences for \(\log_2 3\) are consistent with its ledger row | Not needed as a premise; the small power comparisons used here were rerun exactly. |
| L527 | open statement shell; no tier | Identification target and definitions of pd/H1 | Not a theorem premise. No truth of L527 is assumed. |
| L601 | proved, tier 0, no stale mark | Names \(\nu\), `DIV*`, `WordH1`, and the L527 \(\leftrightarrow\) TIF* wrapper | Dual reading below. |

**Dual reading required by the charter.** On the direct-content reading,
L601 supplies only well-defined notation and an elementary cylinder identity:
the identity, seed sign, `DIV*` estimate, and H1 score criterion are all
re-derived in this report and independently recomputed. Theorem A, the word
corollary, and the Fibonacci family therefore consume no unproved assertion
from L601, and (e) passes for that direct statement.

On the chain-wrapper reading, the phrase “an L527-facing TIF* kill” uses
L601's substantive equivalence \(L527\leftrightarrow\mathrm{TIF}^*\).
L601 is currently tier 0, so that bridge fails the verify charter's
tier-\(\ge1\) dependency condition and remains provisional. The repair is not
to weaken this candidate: mint its direct irrationality/corridor statement
with the elementary definitions in-line, and keep the L527/TIF* bridge at the
live tier of L601 until L601's owed re-verification lands.

Beyond elementary 2-adic valuation arithmetic, the proof uses finite cylinder
algebra, positivity in the real completion, the real ratio test, and
Stolz--Cesàro (replaceable by elementary geometric trapping). It does **not**
use the Mahler functional equation, any Collatz-equivalent assertion, or any
literature theorem. The frozen artifact explicitly makes no novelty claim;
this isolated audit did not cross its literature fence.

## Independence

**1. Committed-clean/no-merge check.** The PREPARE check and the later
recheck printed:

```text
$ git status --short
?? .fractal/main.collatz.verify_ratio_corridor/
$ git rev-parse -q --verify MERGE_HEAD || echo ABSENT
ABSENT
$ git log --merges --oneline main.collatz..HEAD
[no output]
```

The sole status row is this verifier's own seeded work surface. No upstream
project file was modified and no merge occurred.

**2. Merge-base check.**

```text
$ git rev-parse HEAD
e6870cdc2986eeecde8f1314de3e7c2674313b85
$ git merge-base HEAD main.collatz
e6870cdc2986eeecde8f1314de3e7c2674313b85
```

This equals the first-iteration merge-base recorded in
`.fractal/main.collatz.verify_ratio_corridor/memory/isolation.md`; it did not
move. The parent branch advanced outward to
`5b452fa9fb5e61463189df82519fdd0ab2ec0603` before filing and contains
e6870cdc; no upstream byte entered this blind worktree.

**3. Pin-resolution check.**

```text
$ git cat-file -t e6870cdc2986eeecde8f1314de3e7c2674313b85
commit
$ git cat-file -t 02a6bcdb
commit
```

Parent directive EB400B38 resolved the seed-template conflict: e6870cdc is
the corpus pin; 02a6bcdb pins the committed row. The literal 363fde28 is not
the commission pin.

**4. Archive/custody check.** The committed row was independently extracted
with:

```sh
git archive 02a6bcdb \
  .fractal/main.collatz.scout/memory/leads.md \
  | tar -xf - -C \
    .fractal/main.collatz.verify_ratio_corridor/tmp/execute/pin_archive
```

Line 3248 was byte-identical in content to the earlier `git show`; the
archived file sha256 was
`63de5dedf0809250962b092638b8cb66d94d99682977af3036cd586a54ce23aa`.
The frozen proof, JSON, and checker are not present in commit 02a6bcdb, so
it would be false to claim that they came from `git archive`. They are the
commission's explicit read-only custody exception; their three shas matched
at the initial check and are rechecked immediately before the verdict below.

**Subscriptions, inbox, and search isolation.**

```text
$ fractal radio subs
sub_id,node,target,channel,created_at
$ fractal radio messages --json
0 unread (1 total; --all shows everything)
[]
```

The table stayed empty. The sole all-messages row was EB400B38 from
`main.collatz`, priority 8, carrying only the pin-resolution directive and
no verdict expectation. Its body remained unread during PREPARE's blind
check; the explicit EXECUTE instruction “Radio first; read priority 5+”
caused it to be read before mission work, and this report records that
resolution. PREPARE's outbound custody notice was 5D619F45, priority 7; it
reported the missing row shas and the 34,867/34,903 discrepancy without
asking for mathematical guidance.

No subscription was added. No scout path other than the three frozen files
and the single committed row was read. No adjacent audit, derivation,
literature, sources, alternative outputs, sibling verifier surface, or other
`.fractal` node directory was searched. Every `grep`, `find`, and archive
operation was explicitly path-scoped to an allowed file, cited claim path,
the ledger, or this node's own directory.

**Final custody shas.** The immediate pre-verdict command printed:

```text
ddfd1b4c1b5ee4ea12ff7836c8f2cb14625e1d621f2314d9e168e66e88418664  CANDIDATE_PROOF.md
c6f9fc9c30affa39888dc2f5f1d6fd06986f271610dd1eb03f207037f89b8a79  output.json
100f15b2f813e9cf184b6684c29312f3b4a0ca85ee0d6d7e20ba63c08f59c236  gap_criterion_audit.py
```

All three equal the initial custody baseline. The subscription table was still
empty and EB400B38 was still the sole inbox row.

## Verdict

**refutation-failed**

The tier-0 direct theorem survived the refutation charge. The whole-run sign
and boundary indices, unique first-tail valuation, same-numerator
Archimedean comparison, open-corridor irrationality, `DIV*`, `WordH1`,
prefix stability, and the full Fibonacci specialization all re-derived
without a mathematical gap. Exact near-endpoint, oscillatory, rational-seed,
and hypothesis-mutation attacks found no counterexample, while both required
rational controls fired. This verdict is pinned to the three custody shas
above. It carries two non-refuting findings: the commission's 34,867/check-sha
metadata is wrong (actual frozen/rerun count 34,903; the row has neither count
nor shas), and the L527-facing equivalence wrapper remains only as warranted as
tier-0 L601. The direct irrationality/corridor result does not consume that
wrapper. No tier promotion is asserted here; grading and any minting belong to
the commissioner.
