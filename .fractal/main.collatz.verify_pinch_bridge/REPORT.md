# REPORT — verify steward main.collatz.verify_pinch_bridge

## Header block

**Verify vehicle:** `main.collatz.verify_pinch_bridge`

**Verifier branch:** `main.collatz.verify_pinch_bridge`

**Frozen branch and commit:** `main.collatz` at
`363fde285d4b853069cfe1c820ea5d7b50278498`

**Verdict-filing live-ledger commit:** `main.collatz` at
`77fe4b8304f45bb94eb23b21da2a21d18b096cc3`

This report adjudicates both docket lots in dependency order: lot 1 in
iteration 58.1 and lot 2 in iteration 58.2.

The frozen artifact was read only by `git archive`/`git show` from the pinned
commit. Its rooted surfaces were:

- `math/spine_potential/L528_g2_prime_top_density_kill/routes/band_escape_entropy_pinch/_index.md`;
- the complete code and output tree below
  `math/spine_potential/L528_g2_prime_top_density_kill/routes/band_escape_entropy_pinch/evidence/`;
- the cited pages and proof/evidence trees below
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/`,
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/`,
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/garcia_tal_floor_import/`,
  `math/spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law/`,
  `math/wall/wallb/d1/L260_schedule_rigidity/`,
  `math/wall/foundations/L29_divergence_dichotomy/`, and
  `math/g2_divergence/b2/L34_ghost_ray_divergence/`;
- the pinned `math/lemmas.md`; and
- the path-scoped frozen shelf
  `math/library/diophantine/linear_forms/`, which contains no copy or catalog
  card for the Matveev source consumed by the route;
- `math/spine_potential/L528_g2_prime_top_density_kill/routes/tape_anchor_bridge_package/_index.md`
  and its complete `evidence/` code/output tree; and
- the lot-2 cited statement pages at
  `math/g1_tower/L601_tape_infinitude_form/_index.md`,
  `math/g1_tower/L577_anchor_clearance_reduction/_index.md`,
  `math/g2_divergence/b1/L10_parity_words_above_floor/_index.md`,
  `math/models_computation/L115_bounded_excess_fragments/_index.md`,
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/_index.md`,
  `math/g2_divergence/zeta/L268_chi_completeness_rotation/_index.md`,
  `math/g2_divergence/c2/L16_negation_transfer_isomorphism/_index.md`,
  `math/spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law/_index.md`,
  `math/g2_divergence/L568_coset_minimum_reduction/_index.md`,
  `math/wall/wallb/d1/L260_schedule_rigidity/_index.md`,
  `math/wall/wallb/d1/L261_cf_ladder/_index.md`, and
  `math/spine_potential/L528_g2_prime_top_density_kill/_index.md`.

The external primary source used for the literature-fidelity check was E. M.
Matveev, *An explicit lower bound for a homogeneous rational linear form in
the logarithms of algebraic numbers. II*, Izv. Math. 64:6 (2000), 1217–1269,
[official Math-Net page](https://www.mathnet.ru/eng/im314), DOI
10.1070/IM2000v064n06ABEH000314. The fetched 53-page English PDF had 526302
bytes and SHA-256
`e395e4698837950b683362558441e1e75298ad28cb0cc8cf260a556c93093574`.

## Lot 1 — band_escape_entropy_pinch

### (a) Restatement

Use the shortcut map
\[
T(x)=
\begin{cases}
(3x+1)/2,&x\ \text{odd},\\
x/2,&x\ \text{even}.
\end{cases}
\]
Put
\[
\lambda=\log_2 3,\qquad
\gamma=\frac{2-\lambda}{\lambda-1},\qquad
h_0=\frac{H_2(\gamma)}{2+\gamma},\qquad
c_*=\frac{2+\gamma}{H_2(\gamma)}.
\]
An infinite gap-one anchor word has \(g_j=1\) and
\(d_j\in\{1,2\}\). With
\[
D_j=\sum_{i<j}d_i,\qquad
\rho_j=(\lambda-1)D_j-j,
\]
it is band-locked at target \(c>0\) precisely when there is an integer
\(J\) such that
\[
\left|\rho_j-c\log_2(j+2)\right|<1
\quad\text{for every }j\ge J.
\]
The finite prefix before \(J\) is unrestricted by this definition.

The pinned card makes two candidate assertions.

1. **Band pinch.** For every \(c\) with \(1<c<c_*\), and every eventually
   band-locked gap-one depth-\(\{1,2\}\) word at that target, if the word is
   the anchor-tail word of a divergent positive \(T\)-orbit, then the
   factor complexity \(p(N)\) of the coded \(T\)-parity word
   \(1\mapsto10,\ 2\mapsto110\) obeys
   \[
   \limsup_{N\to\infty}\frac{\log_2p(N)}N\ge\frac1c
   \quad\text{and}\quad
   \limsup_{N\to\infty}\frac{\log_2p(N)}N\le h_0.
   \]
   Since \(1/c>h_0\) exactly for \(c<c_*\), no such divergent realization
   exists. The card registers the strict rational enclosures
   \[
   0.3208518<h_0<0.3208520,\qquad
   3.11670<c_*<3.11671.
   \]
   In particular, the canonical \(c=2\) word is in the asserted excluded
   range.
2. **Greedy all-target corollary.** For each \(c>0\), the particular threshold
   word selected by the card's greedy rule has anchor complexity
   \(O_c(N^{\kappa+1})\) and coded complexity
   \(O_c(N^{\kappa+2})\), for some fixed finite Diophantine exponent
   \(\kappa\); hence it has entropy zero. The card therefore excludes this
   one greedy word from divergent positive realization for every target:
   for \(c>1\), the polynomial height/escape-time lower bound contradicts
   entropy zero; for \(0<c\le1\), the band makes
   \(\sum_j2^{-\rho_j}\) diverge, whereas FLOOR forces that series to
   converge on a divergent positive realization.

The exact excluded classes are therefore (i) **all** eventually band-locked
gap-one depth-\(\{1,2\}\) words only in the strict interval
\(1<c<c_*\), and (ii) **only the greedy member** at every \(c>0\).
The pinch itself says nothing at \(c\le1\), at \(c=c_*\), or at
\(c>c_*\). It says nothing about arbitrary gap words, unbounded depths,
or the weaker bounded-depth pd-subsequence shell.

The fence is genuine and remains in force at this verdict: this route does
**not** close or adjudicate L528. Even after the local repairs identified
below, the successor faces include \(c\ge c_*\) with entropy at least \(1/c\),
all non-band words, and L528's strictly weaker bounded-depth pd-subsequence
hypothesis.

### (b) Checklist verdicts

1. **“Almost all” upgraded to “all” — pass.** No density-one theorem is used.
   The all-orbit inputs are L29(i), L260(T1), and FLOOR/L683, each with its
   actual universal quantifier.
2. **Induction presupposing termination — not applicable.** The greedy band
   crossing follows from a divergent sum of positive increments; no orbit
   termination or Collatz conclusion is assumed.
3. **Probabilistic or averaging heuristic presented as proof — pass.** The
   entropy cap is a deterministic word count. The finite probes are expressly
   bounded diagnostics.
4. **Circular use of an equivalent Collatz statement — pass.** Divergence is
   assumed only to derive a conditional word obstruction. Neither candidate
   assertion assumes L528 or no-divergence.
5. **Exceptional sets dropped from a density argument — not applicable.**
   There is no density exceptional set. There is, however, an omitted finite
   ramp inventory parameter; that distinct quantifier defect is recorded in
   items 10 and 12.
6. **2-adic conjugacy misuse — pass.** Equal length-\(N\) parity factors are
   used only through L260(T1)'s integer residue bijection. L29 supplies
   distinct actual orbit states. No shift-space property is transported to
   positive integers without this arithmetic input.
7. **Finite verification overreach — pass for the mathematical asymptotics.**
   The card explicitly says its finite factor counts prove no asymptotic
   statement. The inaccurate “exact-arithmetic” coverage claim is instead a
   reproducibility failure under item 13.
8. **Relaxed/averaged convergence substituted for the actual orbit — pass.**
   The \(0<c\le1\) leg consumes L683 on actual divergent positive orbits and
   an exact anchor factorisation, not a relaxed model.
9. **Model-class transport instead of entailment — not applicable.** L34's
   ghost is used only as an adversarial control. It is rejected because it
   lacks the integer cylinder bijection, not because its axioms look different.
10. **Uniformity over an infinite family — hit.** At
    `_index.md:123-126`, “ramp-window factors contribute \(O_c(N)\)” asserts
    an implied constant depending only on \(c\), although the band-start
    \(J\) and the entire finite prefix are unrestricted. The exact de Bruijn
    family in part (d) proves that no such \(c\)-uniform constant exists.
11. **Consequence sentences are claim surfaces — hit.** Three surfaces fail:
    the \(O_c(N)\) ramp consequence at `_index.md:123`; the claim at
    `_index.md:165-166` that boundary-order preservation makes the late
    factor set *equal* to the full rotation language; and the “Four
    exact-arithmetic legs” statement at `_index.md:23`. The first must become
    \(O_{c,J}(N)\) or \(O_w(N)\); the second needs only “is contained in”;
    the third must identify the greedy leg as high-precision Decimal
    diagnostics or replace it with certified interval arithmetic. By contrast,
    the repeated consequence “does not close L528” is accurate.
12. **Sequence quantifiers carry their inventory bounds — hit.** The
    unrestricted finite ramp is an inventory indexed by \(J\), but \(J\) is
    absent from the displayed \(O_c\) constants. For a fixed word, starts
    before \(\max(J,\ell)\) contribute at most \(O(J+\ell)\), which is enough
    for entropy but is not uniform in \(c\) alone.
13. **Reproducibility notes are claims — hit.** All four frozen legs reran and
    reproduced their committed output byte-for-byte. Nevertheless,
    `evidence/main.py:4-5` says every leg uses only exact integer/Fraction
    arithmetic, while
    `evidence/util/greedy_polynomial_complexity_check.py:15,73-159` uses
    `Decimal.ln()` in verdict-bearing floor, spacing, threshold, containment,
    and mutation assertions without certified rounding intervals. That script
    honestly calls itself a finite high-precision diagnostic. It and the
    parser also refer to a nonexistent `AUDIT.md`. The mathematical derivation
    is on the card, but the stated rerun/coverage description is false.
14. **Verdict words spelled in full — not applicable to the pinned card.** It
    carried no verification verdict. This report uses the full required word.
15. **Certified-bracket functions fail loudly — pass.** The author's
    120-term Fraction/atanh enclosure has an explicit positive tail bound and
    asserts strict containment. The disjoint 300-term positive-series
    enclosure agrees. Neither routine returns a cap artifact as certified.
16. **Every harness leg has a failing input — pass, with one author-side
    coverage caveat.** The author output fires an all-depth-two balance
    mutation, the \(\tau+1\) injection boundary, boundary allowance three,
    and slope \(s+0.05\). The author's constant leg exposes no endpoint
    mutation as a CLI input; the disjoint leg supplies the exact failing input
    `--h0-upper-numerator 3208518`. The disjoint leg also actually ran
    `--expected-debruijn-count 4095`, `--claimed-boundary-max 3`, and
    `--recovery-steps 1000`; all exited nonzero with the exact witnesses in
    part (d).

The neighbouring merged-orbit deduplication discipline is not applicable:
no statistical significance claim is made. The evidence-tests-its-own-clauses
discipline bites at the same place as item 13: the finite greedy leg does not
and cannot test the infinite Matveev/boundary argument, and its prose correctly
admits this, but its advertised arithmetic class does not match its code.

### (c) Weakest steps re-derived

#### 1. Exact telescope and escape-time composition

At anchor \(j\), write \(x_{r_j}+1=2^{d_j}m_j\), with \(m_j\) odd. Gap one
gives
\[
2^{1+d_{j+1}}m_{j+1}=3^{d_j}m_j+1.
\]
Let
\[
H_n=\sum_{j<n}(1+d_{j+1}),\qquad
D_n=\sum_{j<n}d_j.
\]
Induction, with no limiting interchange, yields
\[
m_n=\frac{3^{D_n}}{2^{H_n}}(m_0+S_n),\qquad
S_n=\sum_{k<n}\frac{2^{H_k}}{3^{D_{k+1}}},
\]
and direct exponent bookkeeping gives
\[
\frac{3^{D_n}}{2^{H_n}}=2^{\rho_n+d_0-d_n},\qquad
\frac{2^{H_k}}{3^{D_{k+1}}}
=2^{-\rho_k-d_0-(\lambda-1)d_k}.
\]
Thus a \(c>1\) band makes \(S_\infty<\infty\), and
\[
x_{r_n}+1
=2^{\rho_n+d_0}(m_0+S_n)
\le 2^{d_0+1}(m_0+S_\infty)(n+2)^c.
\]
Within a depth-\(d\) block, \(x+1\) is multiplied by at most
\((3/2)^d\le9/4\), and each hop occupies \(d+1\in\{2,3\}\) \(T\)-steps.
After absorbing the finite prefix,
\[
x_t+1\le C(t+2)^c\qquad(t\ge0),
\]
where \(C\) may depend on the realized word/orbit and its ramp.

For a divergent orbit define
\[
\tau(N)=\min\{t:x_t+1>2^N\}.
\]
It exists because divergence is Archimedean. If
\(0\le s<t<\tau(N)\) had equal length-\(N\) parity factors, L260(T1)
would give \(x_s\equiv x_t\pmod{2^N}\). The shortcut orbit states are a
subsequence of the charter orbit, so L29(i) makes them distinct. Hence
\[
2^N\le |x_t-x_s|<2^N,
\]
an impossibility. The first \(\tau(N)\) factors are distinct, so
\[
p(N)\ge\tau(N)\ge(2^N/C)^{1/c}-2
\]
and
\[
\limsup_N\frac{\log_2p(N)}N
\ge\liminf_N\frac{\log_2\tau(N)}N\ge\frac1c.
\]
The strict stopping convention and the \(x+1\) shift are both necessary;
the frozen bounded control finds their sharp failure immediately at
\(\tau+1\): seed \(55\), \(N=8\), \(\tau=18\), earlier position \(4\),
factor `01111010`.

#### 2. Balance, parser, and the finite-ramp inventory

For a source window \([j,j+\ell)\) containing \(K\) depth-two letters,
\[
\rho_{j+\ell}-\rho_j
=(\lambda-1)(K-\gamma\ell).
\]
If \(j\ge\max(J,\ell)\), the two band errors contribute less than \(2\), and
\[
c\log_2\frac{j+\ell+2}{j+2}<c,
\]
so
\[
|K-\gamma\ell|<B_c:=\frac{2+c}{\lambda-1}.
\]
Every coded length-\(N\) factor has a left and right partial codeword of
at most two symbols each and a complete-block core, whence
\[
N-4\le2\ell+K\le N.
\]
For late windows this forces
\[
\ell=\frac{N}{2+\gamma}+O_c(1)
\]
and only \(O_c(1)\) pairs \((\ell,K)\). Their count is bounded by a constant
times \(\binom{\ell}{K}\), giving exponential rate
\[
\frac{H_2(\gamma)}{2+\gamma}=h_0.
\]

The exact early count is the repair point: starts with
\(j<\max(J,\ell)\) contribute \(O(J+\ell)\), not uniformly \(O_c(N)\).
For each fixed word this is still \(O_{J}(N)\), and consequently
\[
p(N)\le O_{c,J}(N)+
2^{h_0N+O_c(\log N)}
\]
has the same per-word entropy upper bound. Therefore the de Bruijn
counterexample below refutes the frozen **uniformity sentence**, not the
repaired per-word entropy conclusion.

The boundary constant was independently reproduced target-first. Among 10215
accepted automaton paths of lengths \(5\) through \(24\), the maximum omitted
boundary length is exactly \(4\), with sharp witness
\[
(N,\text{factor},\text{state path})=(6,\texttt{101011},\texttt{1201012}).
\]

#### 3. Matveev, labelled boundaries, and greedy coding

Matveev's Corollary 2.3 applies to a nonzero
\(\Lambda=\sum_{j=1}^n b_j\log\alpha_j\), with
\[
A_j\ge\max\{D h(\alpha_j),|\log\alpha_j|,0.16\},
\]
and permits the general-case coefficient parameter
\(B^*=\max_j|b_j|\). It gives
\[
\log|\Lambda|>
-C_1(n)D^2(A_1\cdots A_n)\log(eD)\log(eB^*).
\]
For \(K=\mathbb Q\), \(D=1\), \(\alpha_1=2,\alpha_2=3\), real logarithms,
\(A_1=\log2,A_2=\log3\) are admissible. If
\((A,B)\ne(0,0)\), then \(A\log2+B\log3\ne0\) by the prime valuations of
\(2^A3^B\). Thus, for constants \(C_0,\kappa>0\),
\[
|A\log2+B\log3|\ge
C_0\max(|A|,|B|)^{-\kappa}.
\]
This is a weakening of the published strict bound, not a strengthening.

For
\[
s=\frac{2\lambda-3}{\lambda-1}\in(0,1)
\]
and \(p\) nearest to \(ms\),
\[
ms-p=
\frac{(p-3m)\log2+(2m-p)\log3}{\log3-\log2}.
\]
The two coefficients are not both zero and are at most \(3m\) in absolute
value (the card only needs a constant multiple of \(m\)). Hence
\[
\|ms\|\ge C_1m^{-\kappa}.
\]
The field, height, branch, coefficient, and nonvanishing hypotheses all match
the primary source. The hunted literature misquotation was not found.

Past the greedy crossing, the depth-one indicator has the exact formal shape
\[
a_n=\lfloor F_n\rfloor-\lfloor F_{n-1}\rfloor,\qquad
F_n=\eta+sn-\frac cL\log_2(J+n+2),\quad L=\lambda-1.
\]
Indeed, summing the error recurrence writes the current band error as \(L\)
times \(F_n\) minus the number of earlier depth-one choices. The greedy rule
chooses depth one exactly when the increasing \(F_n\) crosses the next integer;
since
\[
0<F_n-F_{n-1}
=s-\frac cL\log_2\frac{J+n+2}{J+n+1}<1
\]
after increasing the crossing index if necessary, induction gives the displayed
floor difference. This is the infinite algebraic proof; the 59925 Decimal
comparisons are only its bounded diagnostic.

For \(0\le r\le\ell\),
\[
F_{n+r}=F_n+sr-\delta_{n,r},\qquad
0\le\delta_{n,r}\le C_c\frac{\ell}{n}.
\]
Differences between distinct unperturbed labelled boundaries are
\(\|ms\|\) with \(1\le m\le\ell\), and are therefore at least
\(C_1\ell^{-\kappa}\). Once
\(n\ge C_2\ell^{\kappa+1}\), no labelled boundary can cross another.
Consequently every late perturbed factor is **contained in** the
\((\ell+1)\)-word irrational-rotation language. Boundary-order preservation
alone does not prove that the actual phases \(F_n\bmod1\) visit every cell,
so `_index.md:165-166` overstates “contained in” as “equals.” Equality would
need an additional density/equidistribution lemma; it is unnecessary here.
Early starts plus the late containment give
\[
p_a(\ell)=O_c(\ell^{\kappa+1}).
\]
For a coded length-\(N\) factor, there are \(O(N)\) possible complete-source
lengths and only constantly many boundary phases. Summing the preceding bound
over those lengths gives
\[
p_y(N)=O_c(N^{\kappa+2}),
\]
so the repaired greedy complexity conclusion still has entropy zero.

Finally, the \(0<c\le1\) composition can be derived without accepting the
whole tier-0 lead as a black box. In the gap-one recurrence, put
\(u_j=1/(3^{d_j}m_j)>0\). The exact anchor factorisation is
\[
x_{r_j}+1=(x_{r_0}+1)2^{\rho_j}\prod_{i<j}(1+u_i).
\]
Moreover \(u_j<1/x_{r_{j+1}}\). L683 makes the actual-orbit reciprocal sum,
and hence this anchor subseries, converge, so the product is bounded. It
follows that
\[
\sum_j2^{-\rho_j}
\le C\sum_j\frac1{x_{r_j}+1}<\infty.
\]
Band lock makes \(2^{-\rho_j}\) lie within a factor \(2\) of
\((j+2)^{-c}\), whose sum diverges for \(0<c\le1\). This excludes a
divergent positive realization of the greedy word in that range.

### (d) Strongest attack

#### Exact counterexample to the card's \(c\)-uniform ramp count

The attack list was fixed before any audit surface was opened; the frozen lot
contains no `audit.md`. The strongest attack succeeded.

Fix \(c=2\). For every \(m\ge1\), take a cyclic binary de Bruijn word of order
\(m\), linearize it by appending its first \(m-1\) bits, and map a bit
\(b\) to depth \(1+b\). The resulting finite anchor prefix contains every
binary depth word of length \(m\). For
\[
K=\lfloor m/2\rfloor
\]
there are exactly \(\binom mK\) such words with \(K\) depth-two letters.
The code \(1\mapsto10,\ 2\mapsto110\) is uniquely decodable, and all these
words encode to distinct \(T\)-factors of the same length
\[
N_m=2m+K.
\]

Append the exact threshold rule “choose depth two when
\(\rho_j<2\log_2(j+2)\), otherwise depth one.” Any finite starting error is
eventually driven across the target because the below-target increments are
\[
\log_2(9/8)-2\log_2\frac{j+3}{j+2}>0
\]
eventually and have divergent sum. Above the target, one depth-one step
decreases the error by
\[
\log_2(4/3)+2\log_2\frac{j+3}{j+2}.
\]
For all sufficiently large \(j\), both crossing overshoots have absolute
value less than \(1\); thereafter the strict unit band is invariant. Thus
every de Bruijn prefix extends to an eventually band-locked \(c=2\) word.

If the card's \(O_c(N)\) meant a constant depending only on \(c\), then one
constant would satisfy
\[
\binom m{\lfloor m/2\rfloor}\le C(2)\,
\bigl(2m+\lfloor m/2\rfloor\bigr)
\]
for all \(m\), which is false because the left side is exponential and the
right side is linear. This is a symbolic exact family, not an extrapolation
from the finite run.

The structurally disjoint keeper is
`.fractal/main.collatz.verify_pinch_bridge/harness/lot1/verify_lot1.py`; its
explanation and commands are
`.fractal/main.collatz.verify_pinch_bridge/harness/lot1/README.md`. The author
generates source depth words forward and slices their encodings. This verifier
instead enumerates target-first paths in a three-state code automaton,
constructs an adversarial de Bruijn prefix, uses integer power comparisons for
the band, and encloses the constants with the positive series
\(-\log(1-z)=\sum_{k\ge1}z^k/k\), rather than the author's atanh series.

Exact rerun command from the repository root:

```sh
.fractal/main.collatz.verify_pinch_bridge/tmp/venv_lot1_58_1/bin/python \
  .fractal/main.collatz.verify_pinch_bridge/harness/lot1/verify_lot1.py \
  --debruijn-order 12 --parser-max-factor 24 --recovery-steps 12000
```

The printed verdict-bearing output was:

```text
verdict=REFUTATION_WITNESS_CONFIRMED
arithmetic=integers, Fractions, tuples, and finite strings only
debruijn: order=12 cycle_length=4096 linear_prefix_length=4107
debruijn: distinct_anchor_factors=4096 selected_K=6
debruijn: common_T_factor_length=30 distinct_same_length_T_factors_at_least=924
recovery: last_band_failure_index=7233 certified_tail_start=7234
recovery: terminal_index=16107 terminal_depth_sum=27583 terminal_band=1
recovery: band_hits_during_recovery=8873
parser: target_paths_checked=10215 max_boundary_letters=4
parser: witness N=6 factor=101011 state_path=1201012
constants: terms=300 h0_scaled_1e15_inner_floor=[320851848794035,320851848794035]
constants: cstar_scaled_1e15_inner_floor=[3116703250296463,3116703250296463]
constants: c2_strict_margin=true
```

The finite recovery line certifies only the displayed finite tail; the
preceding increment argument proves the infinite continuation. The four
failing inputs were run, not merely proposed:

```text
--debruijn-order 12 --expected-debruijn-count 4095
FAIL debruijn_count: input order=12, expected=4095, actual=4096

--claimed-boundary-max 3
FAIL parser_boundary: input claimed_max=3, actual=4,
witness={N:6, factor:101011, state_path:1201012, boundary_letters:4}

--recovery-steps 1000
FAIL band_recovery: prefix_anchor_length=4107, terminal_index=5107,
terminal_depth_sum=8155, terminal_band=0, band_hits_during_recovery=0

--h0-upper-numerator 3208518
FAIL independent_constants: input h0_upper_numerator=3208518;
independent h0 enclosure missed registered interval
```

Each exited \(1\). Full raw outputs are in
`.fractal/main.collatz.verify_pinch_bridge/tmp/execute/disjoint_default.txt`
and
`.fractal/main.collatz.verify_pinch_bridge/tmp/execute/disjoint_mutation_{debruijn,parser,recovery,constants}.txt`.

#### Frozen author-evidence reruns

The frozen aggregate was run with:

```sh
ROOT=$PWD
cd .fractal/main.collatz.verify_pinch_bridge/tmp/frozen/lot1_58_1/math/spine_potential/L528_g2_prime_top_density_kill/routes/band_escape_entropy_pinch/evidence
/usr/bin/time -p "$ROOT/.fractal/main.collatz.verify_pinch_bridge/tmp/venv_lot1_58_1/bin/python" main.py
```

It printed `ALL LEGS GREEN` and `real 13.83`. Each leg was then rerun with the
aggregate's explicit bounds and its output read:

```sh
PY=.fractal/main.collatz.verify_pinch_bridge/tmp/venv_lot1_58_1/bin/python
E=.fractal/main.collatz.verify_pinch_bridge/tmp/frozen/lot1_58_1/math/spine_potential/L528_g2_prime_top_density_kill/routes/band_escape_entropy_pinch/evidence

/usr/bin/time -p "$PY" "$E/util/band_probe.py" \
  --anchors 60000 --complexity-lengths 8,16,32,64,128 \
  --balance-lengths 32,64,128,256,512 --orbit-seed-max 500 \
  --orbit-step-cap 5000 --orbit-n-max 16 \
  --output "$E/output/band_probe_result.json"
/usr/bin/time -p "$PY" "$E/util/constant_interval_check.py" \
  --terms 120 --output "$E/output/constant_interval_result.json"
/usr/bin/time -p "$PY" "$E/util/counting_parser_check.py" \
  --anchors 12 --max-factor 24 \
  --output "$E/output/counting_parser_result.json"
/usr/bin/time -p "$PY" "$E/util/greedy_polynomial_complexity_check.py" \
  --anchors 60000 --lengths 4,8,12,16,20,24 --precision 100 \
  --output "$E/output/greedy_poly_result.json"
```

```text
band_probe.py:
anchors=60000 T_letters=162625 band_failures=0 balance_failures=0
T_complexities={8:9,16:26,32:91,64:309,128:1136}
anchor_complexities={8:20,16:61,32:215,64:688,128:1832}
survey_fixture_stream_mislabeled=True
Theorem_A_nonvacuous=1008 violations=0
all-depth2 balance=False
tau+1={seed:55,N:8,tau:18,earlier_position:4,factor:01111010}
x0=27 repeat_index=69 first_non_gap_one=6
real 1.20

constant_interval_check.py --terms 120:
verdict=PASS
h0=[0.32085184879403549670213333419242916436987091177083,
    0.32085184879403549670213333419242916436987091177083]
cstar=[3.1167032502964638887717857377401454151837375728330,
       3.1167032502964638887717857377401454151837375728330]
c2_strict_margin_certified=true
real 7.97

counting_parser_check.py --anchors 12 --max-factor 24:
verdict=PASS anchor_words=4096 factor_occurrences_checked=1351680
max_boundary_letters=4
witness={depths:111111111212,N:6,start:19,factor:101011,
         left:10,internal_depths:1,right:11}
real 1.70

greedy_polynomial_complexity_check.py
  --anchors 60000 --lengths 4,8,12,16,20,24 --precision 100:
verdict=PASS floor_formula_checks=59925 failures=0
minimum_Decimal_margin=
0.000003712441015700615251487729943672471079599248601046793721410305339611797854487389397365551728
late_rotation_language_sizes=5,9,13,17,21,25
wrong_slope_plus_0.05_mutation_misses=84
limitation="Finite high-precision diagnostic only"
real 2.92
```

A recursive comparison with the committed frozen output snapshots printed
`BYTE_DIFF_EMPTY`. Full outputs are
`.fractal/main.collatz.verify_pinch_bridge/tmp/execute/author_{main_full,band_probe,constant_interval,counting_parser,greedy_poly,output_diff}.txt`.
The reruns therefore reproduce the bytes but also exhibit the exact-arithmetic
descriptor defect: the greedy output itself says “high-precision diagnostic.”

#### The card's three titled contacts

**Height/Liouville zero-margin fence.** The cited identity
\(I_N=m_0P_N+C_N=Q_Nm_N\) indeed leaves zero margin:
\(I_N/2^{H_N}=m_N\ge1\). This route never bounds \(I_N\) or \(m_N\), so it
evades that exact fence. The card's phrase “or any height” is literally too
broad because chain (I) does bound the actual orbit height \(x_t+1\); the
important distinction is that this is an Archimedean state-height cap composed
with residue injectivity, not an attempted Liouville bound on \(I_N\).
The input that would make the contact fail is a step deriving an upper bound
on \(I_N\) and comparing it with \(2^{H_N}\); no such step occurs.

**Exponential-upper-bound fence.** This contact is where the strongest attack
bites. The frozen \(O_c(N)\) ramp inventory is false uniformly over the
family, as the exact de Bruijn construction proves. After changing it to
\(O_{c,J}(N)\) or \(O_w(N)\), the per-word binomial entropy cap survives.
The greedy polynomial cap also survives after changing “equals” to
“is contained in.” Thus the route does supply the missing subexponential
upper-bound shape after repair, but not with all the uniformity and equality
language printed on the frozen card.

**Twin answer.** No counterexample was found. A plus- or minus-side cycle
fails L29(i)'s pairwise-distinct divergent-state input; this is the exact leg
on which the escape injection stops. L34's abstract ghost fails L260(T1)'s
integer word-to-residue cylinder input. On the \(3n-1\) twin, both
\(x+1=2^dm\) and the positive carry in
\(2^{1+d'}m'=3^dm+1\) change sign, so it fails the plus-lane telescope input.
These are three named failing inputs, not a sign analogy.

### (e) Dependency check

The sanctioned live-ledger command was run against parent commit
`77fe4b8304f45bb94eb23b21da2a21d18b096cc3`:

```sh
git show main.collatz:math/lemmas.md |
  rg -n '^\| L(29|34|260|261|325|379|528|683)\b'
```

Its complete output is
`.fractal/main.collatz.verify_pinch_bridge/tmp/execute/live_ledger_rows.txt`.

| Row/source | Role in this lot | Live standing |
|---|---|---|
| L260(T1) | integer parity-word/residue bijection in escape injection | proved, tier 2, no stale mark |
| L29(i) | divergent actual-orbit states are pairwise distinct | proved, tier 1, no stale mark |
| L683 (FLOOR) | actual divergent-orbit reciprocal-sum convergence | proved, tier 1, no stale mark |
| L261 | band/CF terminology and map convention only | proved, tier 2; not a premise |
| L34 | ghost adversarial control only | proved, tier 1; not a premise |
| L325, L379 | context inside the broader source lead | proved, tier 1; their relevant algebra was re-derived, so neither is needed as a premise |
| L528 | open identification target | open; expressly not adjudicated |
| Matveev Corollary 2.3 | external fixed-\((2,3)\) Diophantine lower bound | primary-source hypotheses checked above |

The frozen route metadata also calls two **tier-0 lead pages** “consumed.”
Those pages have no ledger ids. I file the required dual reading:

- **Proof-fragment reading:** the exact gap-one telescope, the T-clock height
  cap, the escape-time injection, and the FLOOR-to-band-series implication
  were re-derived in part (c), rather than accepted from those leads. On this
  reading the external premise rows are L260, L29, and L683, all at tier at
  least 1, so (e) passes.
- **Literal wholesale-citation reading:** if either tier-0 lead page is treated
  as an external premise whose whole standing must satisfy (e), the frozen
  card fails (e) immediately. The commissioner must classify this metadata
  reading; it does not change the present refutation, which already has an
  exact false uniformity sentence.

### Standing-order flag (CV1)

**CV1 STANDING-ORDER FLAG — DO NOT ADJUDICATE HERE.** Chain (II)'s polynomial
complexity proof depends on Matveev's effective lower bound anchored at the
fixed logarithms \(\log2,\log3\). Its exact hypotheses as consumed are:
the field \(\mathbb Q\) of degree \(1\); the positive algebraic numbers
\(2,3\); their real logarithms and absolute logarithmic heights; nonzero
integer coefficients; and nonvanishing by prime valuations. This is an
anchored effective-engine import of the class covered by standing order CV1.
The literature quotation is faithful, but CV1 remains loudly flagged for the
fleet.

### Independence

The four PREPARE isolation checks, copied from command output, were:

```text
$ git status --short
?? .fractal/main.collatz.verify_pinch_bridge/plans/2026-07-30T19:12:03.920Z-58.1-lot1_band_escape_entropy_pinch_audit.md
$ git rev-parse -q --verify MERGE_HEAD
MERGE_HEAD absent
$ git log --merges main.collatz..HEAD --oneline
(no merge commits)
$ git merge-base HEAD main.collatz
363fde285d4b853069cfe1c820ea5d7b50278498
$ git cat-file -e 363fde285d4b853069cfe1c820ea5d7b50278498^{commit}
PIN_RESOLVES yes
```

Thus there were no tracked worktree changes and no merge commit at PREPARE;
the only status row was this node's current untracked plan. The first-iteration
merge-base was the pin and had not moved. The pin still resolved. The artifact
was extracted with:

```sh
git archive 363fde285d4b853069cfe1c820ea5d7b50278498 \
  math/spine_potential/L528_g2_prime_top_density_kill/routes/band_escape_entropy_pinch |
  tar -x -C .fractal/main.collatz.verify_pinch_bridge/tmp/frozen/lot1_58_1
```

The printed manifest contained fourteen files; no lot byte was read from a
working tree.

PREPARE found two auto-wired subscriptions and removed both before any feed
read. No message was consumed through them. The fresh subscription command
then printed only its header, and the inbox command printed:

```text
$ fractal radio messages --json
[]
```

There were no arrivals or UUIDs to log and no KILL/STOP. No `.fractal`
directory other than this verifier's was read. The frozen lot contains no
`audit.md`, so the attack list was fixed before any author audit surface could
be opened.

### Verdict

The exact \(c\)-uniform ramp assertion is false, the boundary-order argument
proves containment rather than the printed equality, and the exact-arithmetic
evidence descriptor contradicts the frozen code. These are auditable claim
surfaces, with an exact counterexample family and precise local repairs.

The repaired **per-word** entropy pinch and greedy all-target exclusion
survived the attacks in this pass, subject to the loud CV1 flag and the
dependency dual reading. That fragment survival does not rescue the frozen
whole statement and does not close or adjudicate L528.

**Verdict: refuted-as-stated.**

## Lot 2 — tape_anchor_bridge_package

### (a) Restatement

The frozen route is a tier-0, author-recorded package about three exact
surfaces. Let
\[
W=((d_0,g_0),(d_1,g_1),\ldots)
\]
be an infinite anchor word. In the cited anchor convention, all \(d_j,g_j\)
are positive integers: \(d_j\) is an odd-run depth and \(g_j\) is the
following positive even gap. Its shortcut-parity word is
\[
w=1^{d_0}0^{g_0}1^{d_1}0^{g_1}\cdots .
\]
For \(N\geq1\), put
\[
\begin{aligned}
H_N&=\sum_{j<N}(g_j+d_{j+1}),&
D_N&=\sum_{j<N}d_j,\\
C_0&=0,&
C_{j+1}&=3^{d_j}C_j+2^{H_j}(2^{g_j}-1).
\end{aligned}
\]
The anchor recurrence is
\[
2^{H_N}m_N=3^{D_N}m_0+C_N.
\]
The nested exact prefix cylinders determine one \(m_*(W)\in\mathbb Z_2\);
membership in \(\mathbb Z_{>0}\) is a separate realization demand, not part of
the symbolic construction. The tape functional \(\nu(w)\in\mathbb Z_2\) is
L601's unique 2-adic shortcut seed for \(w\).

The first claimed identity is, for every such infinite \(W\),
\[
\nu(w)=2^{d_0}m_*(W)-1. \tag{B}
\]
For every \(N\geq1\), define the finite-prefix closure rational
\[
m_N^\dagger=\frac{C_N}{2^{H_N}-3^{D_N}}
\]
and
\[
b_N\equiv C_N2^{-H_N}\pmod {3^{D_N}},\qquad
0\leq b_N<3^{D_N}.
\]
The second claimed package is
\[
\begin{aligned}
m_N^\dagger&\equiv m_*(W)\pmod {2^{H_N}},\\
m_N^\dagger&\equiv b_N\pmod {3^{D_N}},
\end{aligned} \tag{L}
\]
followed, without a prime qualifier, by “the rungs nest.” At its strongest
two-prime reading this says that the increasing dyadic and ternary reductions
are both coherent.

The repaired semantics is itself part of the statement. \(m_N^\dagger\) is a
closure of the finite anchor recurrence, not automatically the fixed point of
the literal repetition of the first \(N\) pairs. Literal repetition restarts
at \(d_0\), whereas the finite recurrence terminates at \(d_N\). It returns
exactly when \(d_N=d_0\), and never when \(d_N\ne d_0\). Thus downstream use is
restricted either to closure rationals at arbitrary \(N\), or to literal
periodic approximants only at return indices. In particular, the periodic sign
criterion may not be invoked at a non-return index.

The smallest displayed mismatch has
\((d_0,d_1,g_0)=(1,2,1)\): \(m^\dagger=1/5\),
\(x=2m^\dagger-1=-3/5\), and the literal block \(10\) sends \(x\) to
\(-1/5\); the genuinely periodic pair \((d,g)=(1,1)\) instead has \(m=1\).
The frozen finite evidence exhausts \(d_j,g_j\in\{1,2\}\) at pair periods
\(1\leq n\leq4\): \(\sum_{n=1}^4 4^n=340\) boundary-matched periodic words
and \(680\) terminal-boundary cases, split as \(340\) matched and \(340\)
mismatched. Its “64 structured prefixes” are the first 64 prefixes of one
greedy sequence; because the generator fixes \(d_j=2\) for \(j<74\), all 64
are prefixes of the constant word \(d=2,g=1\).

The route's fences are load-bearing. It claims coordinate transport, never
standing or an exclusion instrument; it consumes the tier-0 demand-law
assertion that the conductor coordinate is lossless and that another
coordinate change is not progress. It neither closes nor adjudicates L528,
and it supplies no new bound on L528's open exclusion demand. The card also
prints consequence sentences: transport to L568's coset vocabulary, exact
twin negation \(C\mapsto-C\), \(\nu^-= -\nu\), and the twin realization
\(5\to7\to10\to5\). Those consequence sentences are independently auditable.

### (b) Checklist verdicts

The following applies every bullet of the live
`wiki/nodes/verify.md` checklist.

- **“Almost all” upgraded to “all” — no separate instance.** The card does
  not use an almost-all premise. The return biconditional is universal but has
  a direct algebraic proof below. The false universal nesting gloss is charged
  under finite-overreach and uniformity, not hidden exceptional-set language.
- **Induction presupposing termination — not applicable.** The finite
  recurrences are indexed identities; no orbit-termination induction occurs.
- **Probabilistic or averaging heuristic as proof — not applicable.** Counts
  are exhaustive finite counts, and no probability statement supports a
  theorem.
- **Circular use of a Collatz-equivalent statement — no such use in the
  surviving algebra.** The bridge and per-rung congruences are coordinate
  identities. The route explicitly does not infer L528. The separate
  tier-0 dependency failure is filed in (e).
- **Exceptional sets dropped from density arguments — not applicable.** No
  density conclusion is made in this package.
- **2-adic conjugacy misuse — passed for the stated bridge.** The card keeps
  \(m_*(W)\in\mathbb Z_2\) distinct from positive-integer realization and does
  not infer an integer orbit from a symbolic word. The repaired non-return
  fence also blocks use of a periodic sign theorem where there is no literal
  periodic orbit.
- **Finite verification presented as more than finite coverage — failed.**
  Frozen card lines 32–34 call all three universal surfaces
  “machine-verified,” but the machine scope is 340 period-\(\leq4\) words and
  64 prefixes of a single constant word. More decisively, the advertised
  nesting coverage omits the ternary comparison, and the strongest
  two-prime nesting statement is false on a two-hop prefix. The finite return
  count is valid evidence, not a proof of “never otherwise”; the proof below
  is what establishes that clause.
- **Relaxed/averaged convergence in place of an actual orbit — not
  applicable.** No convergence experiment is used to infer realization.

Named patterns:

- **Model-class transport instead of entailment — not applicable as an
  axiom-extension claim.** No model class or formal extension is classified.
  The analogous overreach from coordinate transport to L568 entailment is
  nevertheless a failed consequence sentence below.
- **Finite instances asserted uniformly over an infinite family — failed.**
  The unqualified nesting clause follows two prime-power congruences but the
  only nesting loop compares dyadic residues, on 64 constant-word prefixes.
  The valid prefix \(d=(1,2,1),g=(1,1)\) refutes ternary coherence.
- **Consequence sentences — failed.** Frozen card lines 98–104 say that every
  statement moves “verbatim,” that L568 gains “direct purchase,” and that the
  integrality question “reduces” to L568's missing windowed bound. Frozen
  L568 lines 31–45 and 95–112 make that transfer conditional on an unproved
  exhaustive bidirectional inventory carrying the integer lift, window
  anchor, and both-prime identification. The package does not supply that
  inventory. Repair “reduces” to “would reduce, conditional on that inventory
  and the windowed bound.” The twin-cycle consequence, by contrast, checks
  exactly.
- **Sequence quantifiers and inventory bounds — passed under the cited anchor
  convention.** \(W\) ranges over positive run/gap letters, every \(N\geq1\)
  is explicit, and the finite evidence is fenced to
  \(d,g\in\{1,2\}\), period at most 4. No claim is made that a symbolic
  infinite word has a positive-integer realizer.
- **Reproducibility notes — failed in one clause, passed numerically in the
  rest.** The frozen command reran in \(0.11\) seconds, reproduced
  \(340,64,680,340,340,0\), and matched both committed output files byte for
  byte. Both mutations were detected. But “both two-prime ladder congruences
  and nesting” overstates what the code does: it checks both congruences
  pointwise and only the dyadic nesting.
- **Verdict words spelled in full — not applicable to the frozen route's
  author probe.** Its `FALSIFIED_AS_PROBED` field describes the superseded
  periodization gloss, not a verify-charter adjudication. This report uses
  only `refuted-as-stated` for its adjudicative verdict.
- **Certified-bracket failure — not applicable.** No iterative enclosure or
  capped certification routine occurs.
- **Harness leg with no failing input — passed for the legs that exist.** The
  two author mutations and every verifier leg below name exact inputs that
  would make them red. The defect is a missing ternary-nesting leg, not a
  tautological existing leg.

The neighboring ensemble-deduplication discipline is not applicable: there is
no orbit statistic. The evidence-tests-its-own-clauses discipline fails where
the frozen evidence text claims nesting without a ternary coherence leg, and
where the L568 consequence has no inventory leg.

### (c) Weakest steps re-derived

**Contact 1 — affine bridge, including both constants.** At anchor \(j\),
\[
x_j+1=2^{d_j}m_j.
\]
During an odd shortcut step, \(T(x)+1=3(x+1)/2\). After \(d_j\) odd
steps the value is \(3^{d_j}m_j-1\). Its exact even gap \(g_j\), followed
by the next anchor decomposition, gives
\[
2^{g_j+d_{j+1}}m_{j+1}
 =3^{d_j}m_j+(2^{g_j}-1). \tag{1}
\]
Consequently \(x=2^{d_0}m-1\) maps every anchor prefix cylinder to the
corresponding tape prefix cylinder. Passing to their nested intersection,
\(2^{d_0}m_*(W)-1\) realizes every prefix of \(w\). L601's tape cylinder
has a unique 2-adic point, so it is \(\nu(w)\), proving (B). For the constant
word \(d=2,g=1\), (1) is \(8m'=9m+1\), whose closure is
\[
m=\frac1{8-9}=-1,\qquad \nu=4m-1=-5.
\]
On the minus-sign twin the recurrence is \(8m'=9m-1\), so \(m=1\) and
\(\nu^-=5=-\nu\). Directly,
\[
5\mapsto(15-1)/2=7\mapsto(21-1)/2=10\mapsto10/2=5.
\]

**Contact 2 — both congruences, units, and the exact nesting boundary.**
Iterating (1) gives
\[
Q_Nm_N=P_Nm_0+C_N,\qquad
Q_N=2^{H_N},\quad P_N=3^{D_N}.
\]
Closing with \(m_N=m_0\) gives
\(m_N^\dagger=C_N/(Q_N-P_N)\). The denominator is odd, hence a unit
modulo \(Q_N\); modulo \(P_N\) it is \(Q_N\), also a unit. Therefore
\[
m_N^\dagger\equiv-C_NP_N^{-1}\pmod {Q_N},
\qquad
m_N^\dagger\equiv C_NQ_N^{-1}=b_N\pmod {P_N}.
\]
The first residue is exactly the anchor cylinder truncation of \(m_*(W)\).
Moreover,
\[
C_{N+1}=3^{d_N}C_N+2^{H_N}(2^{g_N}-1)
\]
implies
\[
-C_{N+1}3^{-D_{N+1}}
\equiv-C_N3^{-D_N}\pmod {2^{H_N}},
\]
so the dyadic rungs nest as \(H_N\) strictly increases. There is no analogous
identity for \(b_N\), because \(b_N\) is an endpoint coordinate whose index
changes with \(N\).

The smallest counterexample found is already two hops:
\[
\begin{array}{c|rrrrrr}
N&H_N&D_N&C_N&m_N^\dagger&r_N\bmod 2^{H_N}&b_N\bmod3^{D_N}\\
\hline
1&3&1&1&1/5&5&2\\
2&5&3&17&17/5&29&25.
\end{array}
\]
Here \(29\bmod8=5\), but \(25\bmod3=1\ne2\). Thus only the dyadic
cylinders nest. The prefix is in the quantified infinite-word domain: extend
it by \(d_j=g_j=1\) for every \(j\geq2\). This refutes the unqualified
strongest form of the frozen nesting sentence.

**Contact 3 — repaired semantics, both directions.** For an \(N\)-pair
prefix, the closure equation makes \(m_N=m_0=m_N^\dagger\). Applying the
literal parity block starts at
\[
x_{\rm in}=2^{d_0}m_N^\dagger-1
\]
and ends at
\[
x_{\rm out}=2^{d_N}m_N^\dagger-1.
\]
If \(d_N=d_0\), the two are equal, proving return. Conversely,
\[
x_{\rm out}=x_{\rm in}
\quad\Longrightarrow\quad
(2^{d_N}-2^{d_0})m_N^\dagger=0.
\]
For \(N\geq1\), positive \(g_j\) makes \(C_N>0\), while
\(2^{H_N}\ne3^{D_N}\); hence \(m_N^\dagger\ne0\). Return therefore forces
\(d_N=d_0\). This proves “never otherwise” for the whole positive-letter
inventory rather than extrapolating the 0/340 experiment.

For \((d_0,d_1,g_0)=(1,2,1)\),
\[
H_1=3,\quad D_1=1,\quad C_1=1,\quad m^\dagger=\frac1{8-3}=\frac15,
\quad x=-\frac35.
\]
Exact shortcut iteration gives
\[
-\frac35\stackrel1\longmapsto-\frac25
\stackrel0\longmapsto-\frac15.
\]
The true repeated pair has \(d_1=d_0=1\), hence \(H=2\) and
\(m=1/(4-3)=1\). All four frozen numbers are correct.

### (d) Strongest attack

The attack list was fixed in
`.fractal/main.collatz.verify_pinch_bridge/tmp/lot2_draft.md` before the
evidence utility or any dependency audit surface was opened. The frozen lot
has no `audit.md`.

**Author evidence rerun.** From frozen committed bytes, the exact command was:

```sh
cd .fractal/main.collatz.verify_pinch_bridge/tmp/frozen/lot2_58_2/math/spine_potential/L528_g2_prime_top_density_kill/routes/tape_anchor_bridge_package/evidence
/usr/bin/time -p python3 main.py
```

It printed:

```text
BRIDGE_PACKAGE_PROBE PASS
periodic_bridge_cases=340; prefix_congruences=64; periodization_cases=680
boundary matched failures=0; mismatched total=340; accidental returns=0
hand witness: d=(1,2),g=(1), closure m=1/5, literal 10 sends x=-3/5 to -1/5
verdict=FALSIFIED_AS_PROBED

ALL LEGS GREEN
real 0.11
user 0.05
sys 0.01
```

Fresh `bridge_probe.log` and `bridge_result.json` were byte-identical to the
committed snapshots. The result recorded zero escaped matches for both bad
formulas and set
`bridge_minus_one_to_plus_one_fired=true` and
`closure_denominator_minus_to_plus_fired=true`. AST inspection of the two
frozen source files found no float literals and no `float` or `Decimal` names;
the exact-arithmetic descriptor is true.

The strongest mathematical attack is the exact two-hop ternary-nonnesting
counterexample in (c). Every one of its inputs is a positive anchor letter,
so it is within the universal domain, not a boundary relaxation. It also
exposes the author coverage gap: frozen utility lines 146–175 compare only
`cylinder_residue` modulo the preceding power of two. Furthermore, the
supposed 64-prefix diversity is one constant-word chain:
`structured_prefixes=64; distinct_closure_rationals=1`.

**Structurally disjoint reproduction.** The keeper is
`.fractal/main.collatz.verify_pinch_bridge/harness/lot2/verify_lot2.py`,
documented by the adjacent `README.md`. The author recurs on \((H,D,C)\),
enumerates with `itertools.product`, substitutes the displayed bridge, and
then simulates. The verifier instead radix-decodes populations in reverse
order, composes literal bit maps and anchor-pair maps as separate homogeneous
matrices, solves both fixed points directly, and iterates exact rational maps.
Thus carry-recurrence, terminal-index, tuple-generator, and bridge-substitution
bugs are not shared.

The exact rerun command

```sh
cd .fractal/main.collatz.verify_pinch_bridge
python3 harness/lot2/verify_lot2.py
```

printed:

```text
LOT2_DISJOINT_REPRO PASS
periodic_bridge_cases=340; constant_word_m=-1; constant_word_nu=-5
structured_prefixes=64; distinct_closure_rationals=1
three_adic_nesting_counterexample: rung1=(H=3,D=1,C=1,m=1/5,r2=5,b3=2); rung2=(H=5,D=3,C=17,m=17/5,r2=29,b3=25); dyadic_reduction=29 mod 8=5; ternary_reduction=25 mod 3=1
semantics_cases=199287; matched_returns=66429; mismatched_nonreturns=132858
hand_witness: m=1/5; x=-3/5; bits=10; after=-1/5; true_pair_period_m=1
twin_cycle=5->7->10->5
would_fail[bridge]: period=1 ds=(1) gs=(1) under -1->+1 has true x=1 but mutant x=3
would_fail[ladder]: ds=(1,2),gs=(1) under Q-P->Q+P has correct dyadic residue 5 but mutant residue 3 mod 8
would_fail[nesting]: ds=(1,2,1),gs=(1,1) makes the claimed 3-adic nesting fail: 25 mod 3=1, preceding residue=2
would_fail[semantics]: (d0,d1,g0)=(1,2,1) would contradict the biconditional if its literal block returned; it sends -3/5 to -1/5
would_fail[counts]: omitting periodic code=255 at period=4 ds=(2,2,2,2),gs=(2,2,2,2) makes 339; omitting semantics N=5 depth_code=728 gap_code=242 makes 199286
would_fail[twin]: any of T_-(5),T_-(7),T_-(10) differing from 7,10,5 respectively
real 5.16
user 5.08
sys 0.03
exit_status=0
```

The broad semantics hunt exhausts \(d_j,g_j\in\{1,2,3\}\) through
\(N=5\), beyond both the author's alphabet and period cap. It cannot prove the
universal statement, but it would have printed the first exact falsifier; the
algebraic biconditional proof above supplies universality.

Both verifier mutations fired on named inputs:

```text
$ python3 harness/lot2/verify_lot2.py --mutation bridge-plus
MUTATION bridge-plus DETECTED: period=1 ds=(1) gs=(1) anchor_m=1 true_tape_x=1 mutant_x=3
exit_status=3 (expected 3: mutation detected)

$ python3 harness/lot2/verify_lot2.py --mutation denominator-plus
MUTATION denominator-plus DETECTED: ds=(1,2) gs=(1) P=3 Q=8 C=1 correct=1/5 mutant=1/11 dyadic_expected=5 dyadic_mutant=3
exit_status=3 (expected 3: mutation detected)
```

The remaining strongest attack was the no-standing fence. The frozen card
does not claim to close L528, and the identities themselves do not advance an
exclusion bound. But “What the transport buys” upgrades the honest conditional
to “direct purchase” and “reduces” without L568's missing inventory
hypothesis. This is a consequence-sentence defect. Its repair is local:
retain coordinate identification, say that a reduction *would* follow from
the named inventory plus windowed-minimum bound, and continue to state that
neither exists here.

### (e) Dependency check

The dependency order is external rows/leads first, then this route; there is no
lot-1-to-lot-2 citation and no batch cycle. At verdict filing the parent branch
resolved to `77fe4b8304f45bb94eb23b21da2a21d18b096cc3`. The live
`math/lemmas.md` rows were:

| Input | Live status/tier | Use and clause-(e) verdict |
|---|---:|---|
| L10(a′) | proved, tier 1 | Finite-prefix realization/lifting; passes. |
| L115(i) | proved, tier 1 | Local parity-residue encoding; passes. |
| L268(a) | proved, tier 1 | Periodic sign/cycle criterion; passes within its fence. |
| L16 | proved, tier 1 | Sign-twin transport; passes, though the simple carry negation was also re-derived. |
| L260, L261 | proved, tier 2 | Shortcut/periodic and band conventions; pass. |
| L601 | proved, tier 0 | Tape functional and uniqueness are consumed as a premise; fails clause (e). |
| L577 | proved, tier 0 | Anchor/run setting cited on the tape side; fails clause (e) as consumed. |
| L568 | proved, tier 0 | Conditional coset reduction used by a consequence sentence; cannot carry that consequence at tier 1. |
| `floor_forced_word_law` | open lead, tier 0 | Supplies the anchor point/cylinder and corner setting; load-bearing author-recorded lead, so fails. |
| `dual_completion_demand_law` | open lead, tier 0 | The card expressly calls this consumption **load-bearing**; this alone fails clause (e) outright. |
| L528 | open target | The shell being attacked, never a premise; not charged under (e). |

No cited ledger row has `standing: stale`; the Lean identifiers on L260/L261
and L528 are not stale marks. Status `proved` does not upgrade a tier-0 row:
the charter requires every load-bearing premise to stand at tier at least 1.
The lead pages are not promoted ledger claims and explicitly label themselves
tier 0. Thus clause (e) fails independently of the ternary counterexample.
A repair requires either (i) removing the tier-0 consequences and presenting
only the independently proved elementary identities, or (ii) minting and
independently verifying the tier-0 dependency chain before consuming it.

### Standing-order flag (CV1)

**No anchored effective-engine import is consumed by lot 2.** The bounded scan
covered the frozen card, both evidence sources, and every consumed statement
page. L568's lead index mentions a Stewart two-base route among possible
published-engine approaches to its still-missing windowed bound. That is a
non-consumed lead, not a premise of the affine bridge, congruences, return
biconditional, or twin cycle. No Stewart/Yu/Bugeaud/Matveev-type hypothesis or
bound enters a step of this package, so CV1 is reported but not triggered.

### Independence

The iteration-58.2 PREPARE results, copied from command output in
`.fractal/main.collatz.verify_pinch_bridge/memory/isolation.md`, were:

```text
$ git status --porcelain
(no output)
$ git rev-parse -q --verify MERGE_HEAD
MERGE_HEAD absent
$ git log --merges main.collatz..HEAD --oneline
(no output)
$ git merge-base HEAD main.collatz
363fde285d4b853069cfe1c820ea5d7b50278498
$ git cat-file -e 363fde285d4b853069cfe1c820ea5d7b50278498^{commit}
PIN_RESOLVES yes
```

Thus PREPARE was committed-clean, no merge was active or present on this
branch, the merge-base literally matched the first-iteration pin, and the pin
resolved. The frozen lot was then extracted only by:

```sh
git archive 363fde285d4b853069cfe1c820ea5d7b50278498 \
  math/spine_potential/L528_g2_prime_top_density_kill/routes/tape_anchor_bridge_package |
  tar -x -C .fractal/main.collatz.verify_pinch_bridge/tmp/frozen/lot2_58_2
```

The printed manifest contained exactly seven files: the card, evidence index,
driver, utility, two committed outputs, and no `audit.md`. No lot byte was read
from a working tree.

`fractal radio subs` printed only its empty header. The required inbox check
printed:

```text
$ fractal radio messages --channel=inbox --json
0 unread (0 total; --all shows everything)
[]
```

There were no arrivals or UUIDs, and no KILL/STOP. No subscription was added,
no feed was read, no merge occurred, and no `.fractal` directory other than
this verifier's own was read. The attack list was fixed before the author
evidence utility and dependency surfaces were opened.

### Verdict

The affine bridge, both pointwise congruences, **dyadic** cylinder nesting,
the full return-index biconditional, the hand witness, the exact finite counts,
and the twin cycle survived independent re-derivation and a disjoint exact
reproduction.

The frozen whole nevertheless falls in three independent ways:

1. the unqualified two-prime nesting sentence is false on
   \(d=(1,2,1),g=(1,1)\);
2. the L568 consequence drops that row's missing inventory hypothesis and
   breaches the route's own transport-never-standing fence; and
3. the explicitly load-bearing tier-0 demand-law consumption fails contract
   (e), with further tier-0 premises.

None of these findings closes or adjudicates L528. The surviving elementary
fragment can be repaired by restricting “nest” to the dyadic cylinders,
restoring L568's conditional inventory fence, and removing or promoting the
tier-0 dependency chain.

**Verdict: refuted-as-stated.**
