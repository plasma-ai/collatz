# Independent verification report: Tschakaloff AP-ramp seed irrationality

**Outcome label: Candidate proof.**

- **Verify vehicle:** `main.collatz.verify_tschakaloff`, a non-author,
  fresh-context verify steward commissioned directly by `main.collatz`.
- **Frozen branch:** `main.collatz`.
- **Pinned commit:** `9aa42d28895e4c5b6217a0f5689aece0578e8624`.
- **Pinned claim card:**
  `math/spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/_index.md`.
- **Pinned proof page:**
  `math/spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/derivation.md`.
- **Pinned author-chain audit, opened only after the independent attack list
  was frozen:**
  `math/spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/audit.md`.
- **Pinned literature page and source assets:**
  `math/spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/literature.md`
  and
  `math/spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/evidence/assets/`.
- **Pinned code tree:**
  `math/spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/evidence/`.
- **Independent keeper leg:** `.fractal/main.collatz.verify_tschakaloff/harness/verify_tschakaloff.py`.

Every lot artifact was extracted with a path-scoped `git archive` from the
pinned commit. No mathematical artifact was read from a working tree.

## (a) Restatement

### Named check 1 — whole statement, quantifiers, family, and fences

For every triple of positive integers \(a,b,g\), index blocks by
\(i=0,1,2,\ldots\) and form the infinite binary word

\[
w_{a,b,g}=\prod_{i\ge0}1^{\,2ai+b}0^g.
\]

Thus the one-run lengths are the arithmetic progression
\(b,b+2a,b+4a,\ldots\), whose common difference is even, and every one-run is
followed by exactly \(g\) zeros. For a binary word \(w=(w_k)_{k\ge0}\), put
\[
O_N=\sum_{k<N}w_k,\qquad
\nu(w)=-\sum_{\substack{k\ge0\\w_k=1}}2^k3^{-O_{k+1}}\in\mathbb Z_2.
\]

The candidate theorem says:

1. for every \(a,b,g\in\mathbb Z_{\ge1}\),
   \(\nu(w_{a,b,g})\notin\mathbb Q\); and
2. for all \(s,H\ge0\) and every binary word \(v\) satisfying
   \(\sigma^H v=\sigma^s w_{a,b,g}\), one also has
   \(\nu(v)\notin\mathbb Q\).

Equivalently, every nonnegative shift and every finite-prefix replacement of
such a shift has irrational 2-adic seed. The exact intermediate identity is
\[
\nu(w_{a,b,g})
=-1-\left(\frac23\right)^b(2^g-1)T_Q(z_2),
\quad
Q=\left(\frac32\right)^{2a},
\quad
z_2=\frac{2^{b+2a+g}}{3^{b+2a}},
\]
where
\[
T_Q(z)=\sum_{i\ge0}z^iQ^{-i(i-1)/2}.
\]

The statement carries the following fences, all retained here.

- It is an **open lead**, tier 0, and an author-recorded candidate proof, not a
  minted claim.
- It proves nothing about arbitrary DIV\(*\)-and-H1 words and does not prove
  L527. The transfer from eventual even-AP schedules to arbitrary schedules is
  an explicit open gap.
- The minting of the AP-ramp theorem as a claim is an explicit open gap.
- L601 and L577 are tier-0 held links in the lead's navigation chain, not
  independently verified premises of the number-theoretic irrationality
  argument.
- The positional calculation places the AP words in the DIV\(*\)-and-H1
  quarry only at the provisional standing of the L577 link; this audit does
  not adjudicate L577.
- Novelty is unresolved. The report verifies validity and source fidelity, not
  priority.

## (b) Checklist verdicts

1. **“Almost all” upgraded to “all”: pass.** The proof is symbolic for an
   arbitrary fixed \(a,b,g\ge1\). No density-one parameter set or discarded
   parameter exception is used.
2. **Induction presupposing termination: not applicable.** There is no orbit
   induction and no termination premise.
3. **Probabilistic or averaging heuristic presented as proof: not
   applicable.** The only asymptotics are deterministic height and valuation
   bounds.
4. **Circular use of a Collatz-equivalent statement: pass.** The
   irrationality lemma is an integer-linear-form argument independent of
   L527. L601 identifies the target and L577 classifies the quarry only in the
   lead chain.
5. **Exceptional sets dropped from a density argument: pass.** The elementary
   density computation \(O_N/N\to1\) is pointwise for every AP word, including
   positions inside one-runs and zero-gaps.
6. **2-adic conjugacy misuse: pass.** No shift-system assertion is transported
   to positive integers. Shift invariance is proved directly from the prefix
   identity for \(\nu\).
7. **Finite verification used as more than base-case coverage: pass.** The
   4096-bit, 1024-bit, finite-grid, and finite-form checks are explicitly
   supporting probes. Uniform irrationality comes from the asymptotic proof.
8. **Relaxed or averaged dynamics substituted for the actual object: not
   applicable.** The proof works with the exact tape seed and exact AP word.
9. **Model-class transport instead of entailment: not applicable.** No
   axiom-system or model-class classification appears.
10. **Uniformity over an infinite family inferred from finitely many
    instances: pass.** Constants in the real tail bound may depend on the
    fixed \(q,z\), hence on \(a,b,g\). The theorem is pointwise for every
    triple and claims no parameter-uniform rate.
11. **Consequence sentences: pass.** Irrationality implies nontermination of
    the binary expansion, but the card does not promote this family to an
    L527 proof. The mint and transfer gaps remain explicit.
12. **Sequence quantifiers and inventory bounds: pass.** The quantified
    inventory is exactly the even-AP run family plus eventual tails. H1 is used
    in its eventually-always/tending form, not weakened to unbounded depth.
13. **Reproducibility notes: pass on all stated outputs, with one
    non-load-bearing wording correction recommended.** The four documented
    legs reproduced at their stated scopes. The broad parenthetical “exact
    integer/fraction arithmetic” in pinned `evidence/main.py:23` is imprecise:
    `deep_probe.py:188,220` uses `math.log2` for reported/sensitivity margins
    and `literature_window.py:16-32` uses 80-digit `Decimal`. Neither
    approximate comparison carries the theorem, and both decisions have exact
    replacements. The repair is either to narrow the parenthetical or replace
    the two sign decisions by exact integer inequalities.
14. **Verdict spelling: pass.** The closing verdict uses one unabbreviated
    contract word.
15. **Certified-bracket routines: not applicable.** No routine returns a
    capped bracket as a certificate. The AMV diagnostic is openly a
    one-parameter decimal check; its inequality was independently proved
    exactly below.
16. **Harness leg with no failing input: pass.** Every frozen leg and the
    keeper leg was made to fail on a named, executed mutation; the inputs and
    printed failures appear in part (d).

## (c) Weakest steps re-derived

### Named check 2 — weakest step 1: seed-collapse regrouping

The start of block \(i\) and its number of earlier one-letters are
\[
r_i=\sum_{h<i}(2ah+b+g)=ai(i-1)+(b+g)i,
\qquad
D_i=\sum_{h<i}(2ah+b)=ai(i-1)+bi.
\]
Because the current one at position \(r_i+j\) has
\(O_{r_i+j+1}=D_i+j+1\), the contribution of block \(i\) is
\[
\begin{aligned}
-\sum_{j=0}^{2ai+b-1}2^{r_i+j}3^{-(D_i+j+1)}
&=-2^{r_i}3^{-D_i}
  +2^{r_i+2ai+b}3^{-(D_i+2ai+b)}.
\end{aligned}
\]
The sign and the \(+1\) in \(O_{k+1}\) are both used in this geometric sum.

With
\[
z_1=2^{b+g}3^{-b},\qquad
z_2=2^{b+2a+g}3^{-(b+2a)},\qquad
Q=(3/2)^{2a},
\]
the first endpoint sums to \(-T_Q(z_1)\), the second to
\((2/3)^bT_Q(z_2)\), and \(z_2=z_1/Q\). Termwise shifting gives
\[
T_Q(z)=1+zT_Q(z/Q).
\]
Consequently
\[
\begin{aligned}
\nu
&=(2/3)^bT_Q(z_2)-T_Q(z_1)\\
&=-1+\bigl((2/3)^b-z_1\bigr)T_Q(z_2)\\
&=-1-(2/3)^b(2^g-1)T_Q(z_2).
\end{aligned}
\]
Every displayed series converges in \(\mathbb Q_2\), and the final coefficient
is nonzero because \(b,g\ge1\). The keeper leg reproduced both finite
block regrouping and the infinite identity modulo \(2^{257}\) on five new
parameter seeds.

### Named check 3(i) — weakest step 2a: denominator clearing

Let \(q=q_1/q_2=3^{2a}/2^{2a}\), \(z=u/v\) in lowest terms,
\(s=v_2(z)>0\), \(\beta=3/5\), and \(m=\lfloor\beta n\rfloor\). Expanding
\[
R_n(T;q)=\prod_{j=1}^n(1-q^jT)=\sum_{k=0}^nC_k(q)T^k
\]
and substituting \(\ell=k+t+m\) gives
\[
\frac{B_n}{D_n}
=\sum_{k=0}^nz^{-k}C_k(q)q^{k(k-1)/2+km}
\]
and
\[
\frac{A_n}{D_n}
=\sum_{k=0}^nC_k(q)\sum_{\ell=0}^{k+m}
z^{\ell-k}q^{k(k-1)/2+km-\ell(\ell-1)/2}.
\]
Here
\[
-n\le\ell-k\le m
\]
and, with
\[
E_{k,\ell}
=k(k-1)/2+km-\ell(\ell-1)/2,
\]
\[
-m(m-1)/2\le E_{k,\ell}\le n(n-1)/2+nm.
\]
Also
\[
q_2^{n(n+1)/2}C_k(q_1/q_2)\in\mathbb Z.
\]
Thus
\[
D_n=u^nv^m q_1^{m(m-1)/2}q_2^{n^2+nm}
\]
clears all \(z\)- and \(q\)-denominators, so \(A_n,B_n\in\mathbb Z\).
The derivation does not need the published irrationality theorem for this
step.

### Named check 3(ii) — height bound and exact certificate

Subset expansion gives
\[
|C_k(q)|\le {n\choose k}q^{k(2n-k+1)/2}.
\]
It follows that the uncleared \(B\)-coefficient is at most
\[
\bigl(1+|z|^{-1}q^{n+m}\bigr)^n.
\]
After multiplying by \(D_n\),
\[
\limsup_{n\to\infty}
\frac{\log_2\max(1,|B_n|)}{n^2}
\le
\left(1+\beta+\frac{\beta^2}{2}\right)\log_2q_1.
\]

At the real place, \(0<R_n(q^{-t};q)<1\) for \(t>n\). After factoring the
raw first scale, successive raw-term ratios begin at
\(zq^{-(n+m+1)}\) and decrease. Hence, for all sufficiently large \(n\),
the real \(I_n\)-tail is at most twice that raw scale. Its quadratic
coefficient after clearing is below the displayed \(B_n\) coefficient by
\[
\left((1+\beta)+\frac{(1+\beta)^2}{2}\right)\log_2q>0.
\]
The real identity \(A_n=B_nT_q(z)-\widetilde I_n\) therefore gives the same
height exponent for \(A_n\). This uses the real series only to bound the
integer coefficients; it never identifies the real and 2-adic series values.

With \(e=v_2(q_2)=2a\) and \(\beta=3/5\), the valuation coefficient is
\[
P=e\frac{72}{25},
\]
while the height coefficient is
\[
H=e\frac{89}{50}\log_2 3.
\]
The strict inequality \(P>H\) is exactly
\[
3^{89}<2^{144}.
\]
The verifier recomputed
\[
\begin{aligned}
3^{89}&=2909321189362570808630465826492242446680483,\\
2^{144}&=22300745198530623141535718272648361505980416,\\
2^{144}-3^{89}
&=19391424009168052332905252446156119059299933>0.
\end{aligned}
\]
The short certificate is
\((3^5)^{17}3^4<(2^8)^{17}2^8\), since \(243<256\) and \(81<256\).

### Named check 3(iii) — exact 2-adic nonvanishing

For \(1\le t\le n\), one factor of \(R_n(q^{-t};q)\) is zero. For
\(t\ge n+1\),
\[
q^{j-t}=(q_2/q_1)^{t-j}
\]
has positive 2-adic valuation, so every \(1-q^{j-t}\) is a 2-adic unit.
The raw term valuation increases from \(t\) to \(t+1\) by
\[
s+e(t+m)>0.
\]
Thus the \(t=n+1\) term is the unique least-valuation term; cancellation is
impossible and \(I_n\ne0\). Since \(v_2(D_n)=sn+e(n^2+nm)\),
\[
\begin{aligned}
v_2(\widetilde I_n)
={}&sn+e(n^2+nm)+s(n+m+1)\\
&+e\frac{(n+m)(n+m+1)}2.
\end{aligned}
\]

If the 2-adic \(T_q(z)\) were \(p/d\in\mathbb Q\), then
\[
N_n=pB_n-dA_n=d\widetilde I_n
\]
would be a nonzero integer. Its exact 2-adic divisibility has coefficient
\(P\), while its ordinary height has coefficient at most \(H<P\), contradicting
\(v_2(N)\le\log_2|N|\) for nonzero integers.

### Named check 3(iv) — weakest step 3: eventual-tail shifts

For every word and cutoff \(H\), direct separation of the prefix gives
\[
\nu(w)=P_H(w)+2^H3^{-O_H(w)}\nu(\sigma^Hw),
\]
where \(P_H(w)\in\mathbb Q\) and the multiplier is nonzero rational. Hence
\(\nu(w)\) is rational if and only if \(\nu(\sigma^Hw)\) is rational.

If two words have a common tail after possibly different prefixes, eliminate
that tail from the two prefix identities. One seed is then a rational-affine
function of the other with nonzero rational multiplier. This proves both
shift invariance and arbitrary finite-prefix replacement, including shifts
that cut through a run. The keeper leg verified three such transports with
different prefix lengths and different prefix-one counts.

## (d) Strongest attack

The independent attack inventory below is copied verbatim from
`attack_list.md`. It was frozen at `2026-07-30T13:59:36Z`, with SHA-256
`185752f1eff857c8c1a64984a163e42a8aa81b46b2538d5b6e560eb0f0bb0883`,
and committed as `b0b38b50` before the pinned `audit.md` was opened.

```markdown
# Independent attack list

This list was fixed before the verifier opened the pinned `audit.md`. It was
constructed only from the pinned claim card, derivation, literature page,
source assets, evidence code, and committed evidence-output descriptions.

1. **Whole-surface quantifiers and fences.** Parse whether the theorem really
   quantifies over every \(a,b,g\in\mathbb Z_{\ge1}\), every shift, and every
   finite-prefix modification of such a shift; test the boundary
   \(a=b=g=1\). Check that no sentence upgrades this countable family to all
   DIV\(*\)-and-H1 words, promotes a lead to a claim, resolves novelty, or
   strengthens tier 0.
2. **Tape indexing and signs.** Recompute the block starts \(r_i\), prior-one
   counts \(D_i\), and the geometric sum with the \(O_{k+1}\) convention.
   Attack the sign of both endpoint terms, the use of \(D_i+j+1\), and the
   all-ones tail convention.
3. **The one-value collapse.** Derive the two exact \(q\)-ladders without
   copying the displayed result; check whether \(z_2=z_1/Q\) or \(Qz_1\), the
   direction of the functional equation, and the coefficient
   \(-(2/3)^b(2^g-1)\). Search exact finite block sums at independently chosen
   parameter seeds for an index or Mersenne-factor counterexample.
4. **Convergence and place changes.** Verify 2-adic convergence for every
   permitted parameter and justify every finite-sum/infinite-series
   interchange. Check that a real inequality is never silently reused
   2-adically, and that the same rational \(A_n,B_n\) identity is valid at
   both places.
5. **Denominator clearing.** Expand \(R_n\) independently, derive both formulas
   in (6a), and track separately the denominators from \(C_k(q)\),
   \(z^{\ell-k}\), and positive/negative powers of \(q\). Attack the extrema
   of \(E_{k,\ell}\), the floor \(m=\lfloor3n/5\rfloor\), lowest terms for
   \(z=u/v\), and the claim that the single \(D_n\) clears \(A_n\) and \(B_n\)
   for every \(n\).
6. **Exact 2-adic nonvanishing and valuation.** Check the zeros for
   \(1\le t\le n\), unit status for all \(t\ge n+1\), uniqueness of the
   least-valuation \(t=n+1\) term, and strict growth afterward. Recompute
   \(v_2(D_nI_n)\), including the \(sn\) contribution from \(u^n\), and hunt
   cancellation or an off-by-one in (7).
7. **Archimedean height.** Re-derive the coefficient bound for \(B_n\), the
   real tail bound for \(\widetilde I_n\), and the deduction for \(A_n\).
   Track all \(q_1,q_2,z\) factors, constants depending on fixed parameters,
   floors, limsups, and the comparison of the tail exponent with (9). Look
   especially for a missing denominator term large enough to erase the
   \(72/25\) versus \((89/50)\log_2 3\) gap.
8. **Certificate and rational contradiction.** Compute \(3^{89}\) and
   \(2^{144}\) as exact integers and derive the inequality without decimals.
   If \(T_q(z)\) is rational, verify that \(N_n\) is a nonzero integer for
   every \(n\), that both its valuation and height bounds concern the same
   integer, and that \(v_2(N)\le\log_2|N|\) applies without a zero or
   quantifier exception.
9. **Tail transport.** Derive the prefix identity with differing prefix-one
   counts, prove the affine multiplier is rational and nonzero in both
   directions, and distinguish “a shift” from “eventual agreement with a
   shift.” Search finite-prefix and positive-shift edge cases.
10. **Quarry and chain fidelity.** Separate the self-contained irrationality
    proof from the L577 positional classification. Read L601, L577, L527, and
    L260 only at their live ledger tiers; do not adjudicate them. Attack every
    “hence” sentence for an illicit claim that the AP family proves L527, that
    the mint gap is closed, or that the transfer gap is in sight.
11. **Literature fidelity and self-containedness.** Compare the imported
    polynomial algebra, equation numbering, hypotheses, and clearing
    multiplier against the preserved Zudilin primary. Check that the source's
    Archimedean theorem is not misquoted as a 2-adic theorem, that the claimed
    parameter exclusion is correct, and that the Väänänen/AMV statements are
    scoped exactly as their preserved evidence permits. Identify any
    unstated published theorem needed by the proof.
12. **Evidence and anti-decoration.** Rerun all four frozen legs and inspect
    newly printed/generated content. For each leg, identify and where possible
    execute an exact mutation that makes it fail. Build a structurally disjoint
    verifier leg using explicit subset enumeration for \(C_k(q)\), modular
    term recurrences, new parameter seeds, and exact integer comparisons;
    expose named failing mutations for the collapse, valuation, and
    certificate checks.

The audit checklist is also applied item by item: almost-all/all drift,
termination-dependent induction, probabilistic proof, Collatz circularity,
exceptional-set loss, 2-adic conjugacy transport, finite-verification
overreach, relaxed-system substitution, model-class transport, infinite-family
uniformity, consequence-sentence strength, inventory bounds, reproducibility,
full verdict spelling, capped-bracket failure, and legs with no failing input.
```

### Strongest analytic attack — the two-place bridge

The highest-risk step was not the finite collapse but the claim that the same
integer forms can be simultaneously very 2-adically divisible and
Archimedean-small enough to force a contradiction. I attacked it by:

1. rebuilding \(A_n,B_n\) from explicit subset sums rather than the author's
   coefficient recurrence;
2. checking every denominator exponent at its negative and positive extreme;
3. separating the real and 2-adic values of \(T_q(z)\), using only the common
   rational coefficients;
4. trying to make \(I_n\) vanish by cancellation after its first nonzero term;
5. repricing every \(q_1,q_2,z\) factor in both asymptotic coefficients; and
6. reversing the final power inequality as a failing control.

The attack failed because the \(t=n+1\) term is a unique 2-adic minimum,
whereas the real tail has a decreasing raw-term ratio; the two estimates act
on the same integer \(pB_n-dA_n\), and their strict coefficient gap is the
positive integer difference printed above.

### Named check 4 — literature fidelity and self-containedness

**Zudilin import.** Decompressing
`evidence/assets/literature/zudilin_math0506086_source` and comparing it with
the pinned `.tex` printed identical SHA-256
`08728aeec3c85b21044891726e5bf3f7c5382ae27dd1f982bb38389f24475717`
and `byte_equal=true`. The preserved primary's equations (3), (6)--(10)
are exactly the polynomial expansion, shifted series, clearing multiplier,
and integer-form identity used in `derivation.md:145-202`. The source fixes a
different optimizing \(\beta\), but its finite algebra is valid for every
nonnegative integer \(m\); the candidate independently sets
\(m=\lfloor3n/5\rfloor\) and reproves the place-specific bounds.

The source's theorem assumes
\[
\gamma=\frac{\log|q_2|}{\log|q_1|}
<\frac{3-\sqrt5}{2}.
\]
For the ramp parameter, \(\gamma=\log2/\log3>1/2\) because \(4>3\), while
\((3-\sqrt5)/2<1/2\) because \(\sqrt5>2\). Thus the paper's theorem does not
cover this value, exactly as `literature.md` says. The paper is
[Zudilin, arXiv:math/0506086](https://arxiv.org/abs/math/0506086).

**Väänänen and AMV.** The preserved survey explicitly points to
Väänänen--Walliser, *J. Number Theory* 39 (1991), 225--236, as a p-adic case,
and its reference list carries the Koivula--Sankilampi--Väänänen 2006 item.
The publisher index confirms the cited 2006 title, volume, issue, and pages.
The official
[Amou--Matala-aho--Väänänen paper](https://www.impan.pl/shop/en/publication/transaction/download/product/83675)
states Theorem 5.1 with
\(-B(\varrho_0)/A(\varrho_0)<\lambda\le-1\).
For \(s=m=1,\delta=1/2\), direct specialization gives
\[
K=\frac{31}{24},\qquad
24\varrho_0^2-112\varrho_0-217=0.
\]
The cited instance fails exactly: \(B/A<3/2<\log_2 3=|\lambda|\). The page
does not claim an optimization over \(\delta\) and does not import this
theorem.

**Self-containedness.** After the finite Zudilin algebra is displayed, every
load-bearing fact is proved on the page: convergence, integrality,
nonvanishing, exact valuation, real coefficient/tail bounds, the power
certificate, and tail transport. No unstated published irrationality theorem
is needed. Novelty remains unresolved exactly as fenced.

### Named check 5 — chain fidelity

The card says precisely what its live rows permit:

- L601 is a proved tier-0 held link identifying L527 with TIF\(*\);
- minting the AP theorem is a gap;
- L577 is a proved tier-0 held link for the positional quarry calculation;
- transfer from eventual AP schedules to arbitrary DIV\(*\)-and-H1 words is a
  gap; and
- the contiguous held prefix is only link 1, at tier 0, so the chain warrants
  nothing about L527.

No sentence closes either gap, promotes the lead, or claims L527. The
irrationality proof itself does not consume L601 or L577.

### Named check 6 — frozen evidence, printed outputs, and failing inputs

The exact frozen aggregator rerun was:

```text
.fractal/main.collatz.verify_tschakaloff/tmp/venv_52_1/bin/python \
  .fractal/main.collatz.verify_tschakaloff/tmp/frozen_9aa42d_52_1/math/spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/evidence/main.py
```

Its printed output was:

```text
== probe.py
ok: probe.py -> probe.json
== deep_probe.py
ok: deep_probe.py -> deep_probe.json
== audit_forms.py
ok: audit_forms.py -> audit_forms.json
== literature_window.py
ok: literature_window.py -> literature_window.json
all legs green
```

Each leg was also run directly and its newly printed JSON was read.

**Frozen leg 1 — `probe.py`.** At 4096 bits it printed all four collapse and
\(q\)-difference identity Booleans true, all eight integrity assertions true,
three tail transports, and six \(z=1\) forms. A scratch mutation changing the
collapsed coefficient \(4/9\) to \(5/9\) printed
`nu_equals_collapsed_mod_2K False`. That coefficient mutation is the input
that makes this leg fail.

**Frozen leg 2 — `deep_probe.py`.** It printed the stated grid
\(1\le a,b,g\le4\), 64 collapse rows, 28 actual-ramp integer forms, six
beta-zero sensitivity rows, and all six integrity assertions true. A scratch
mutation replacing \(2^g-1\) by \(2^g+1\) printed
`all_64_collapses_exact False`. That Mersenne mutation is the input that makes
this leg fail.

**Frozen leg 3 — `audit_forms.py`.** It printed 15 direct-\(I_n\) forms, four
exact block regroupings, and all three checks true. A scratch mutation
replacing \(cT_2-T_1\) by \(cT_2+T_1\) printed
`all_4_block_regroupings_exact False`. That sign mutation is the input that
makes this leg fail.

**Frozen leg 4 — `literature_window.py`.** It printed
\[
B/A=
1.0676645313082771145707504825040157276230761163775754769743011177919495140967297
\]
and
\[
|\lambda|=
1.5849625007211561814537389439478165087598144076924810604557526545410982277943586,
\]
with its one-instance failure Boolean true and delta-only scope explicit. A
scratch mutation replacing the target by the exact integer \(1\) printed
`window_condition False`. That target mutation is the input that makes this
leg fail.

### Structurally disjoint reproduction leg

The keeper leg is
`.fractal/main.collatz.verify_tschakaloff/harness/verify_tschakaloff.py`.
It imports no artifact module. The author's main routes use forward tape/carry
generation, iterative polynomial multiplication, and direct Fraction powers.
The verifier route instead uses:

- explicit subset enumeration for every coefficient \(C_k(q)\);
- the modular recurrence
  \(\mathrm{term}_{i+1}=\mathrm{term}_i zq^{-i}\);
- one common denominator over a directly generated set of one-positions; and
- verifier-chosen parameter seeds absent from the author's form grids.

These routes cannot share an iterative-coefficient-recurrence bug or a
forward-carry bug. The exact rerun command was:

```text
.fractal/main.collatz.verify_tschakaloff/tmp/venv_52_1/bin/python \
  .fractal/main.collatz.verify_tschakaloff/harness/verify_tschakaloff.py
```

Its printed output was:

```text
route=subset-enumerated coefficients; modular term recurrence; common-denominator tape sum
mutation=none
collapse_seeds=((1, 1, 1, 7), (1, 5, 2, 6), (2, 3, 4, 5), (4, 2, 5, 4), (5, 7, 2, 4))
collapse_cases=5 collapse_failures=0
form_seeds=((1, 1, 1), (1, 4, 2), (2, 5, 3), (3, 2, 4), (4, 3, 1)) n_values=(1, 2, 3, 4, 5, 6)
form_cases=30 form_failures=0
sample_form=(2, 5, 3, 5) m=3 A=-318256473724826472853569054065795842062936539913084000288218343278650458664867283929897103707720534483684364064217361 B=-261568770285825733213372248765185306459420967423473571501467817128068404430606364704835901776139530118428474378397969 predicted_v2=472 actual_v2=472
tail_transport_cases=3 tail_transport_failures=0
3^89=2909321189362570808630465826492242446680483 2^144=22300745198530623141535718272648361505980416 difference=19391424009168052332905252446156119059299933 certificate=True
overall_pass=True
```

Its three deliberate failing inputs were also executed:

- `--mutation=wrong_mersenne` printed `collapse_failures=5` and
  `overall_pass=False`;
- `--mutation=wrong_valuation` printed `form_failures=1` and
  `overall_pass=False`;
- `--mutation=reverse_certificate` printed `certificate=False` and
  `overall_pass=False`.

The neighboring evidence-coverage discipline was also checked: the frozen
legs cover collapse, tail transport, integer forms, valuations, a losing
window, and the literature instance; the keeper leg reproduces collapse,
forms, valuation, nonvanishing-unit checks, certificate, and tail transport.
No orbit-ensemble statistic appears, so deduplication before significance
testing is inapplicable.

## (e) Dependency check

At verdict-filing time the parent branch resolved to
`03f53300604cf1b69159b0986fca492eecc746fc`. The sanctioned command

```text
git show main.collatz:math/lemmas.md |
  grep -E '^\| (L527|L601|L577|L260) \|'
```

printed the following live standings:

| Row | Status | Tier | Use in this lot |
| --- | --- | --- | --- |
| L527 | open | none | target kill shell; not adjudicated or consumed as a premise |
| L601 | proved | 0 | held link identifying TIF\(*\); not a premise of the irrationality proof |
| L577 | proved | 0 | held link for the positional DIV\(*\)-and-H1 classification; not a premise of the irrationality lemma |
| L260 | proved | 2 | word/map convention context; not re-proved |

No listed row carried a stale mark. The proof of
\(\nu(w_{a,b,g})\notin\mathbb Q\) and its eventual-tail extension consumes no
corpus claim as a premise: its only external construction is reproduced finite
algebra from the Zudilin primary. Thus the tier-0 held links do not fail the
dependency clause. They do keep every chain-level consequence provisional,
exactly as the card states.

## Independence

1. **Committed-clean/no-merge state.** PREPARE printed
   `## main.collatz.verify_tschakaloff` and only the node's own untracked seed
   directory; `MERGE_HEAD` was absent and
   `git log --merges main.collatz..HEAD` printed nothing. The final
   pre-verdict recheck printed only the verifier's own untracked `harness/`,
   `MERGE_HEAD <absent>`, and merge commits `<none>`. No corpus or foreign
   working-tree file was present.
2. **Invariant merge-base.** Both the first record and final pre-verdict
   recheck printed
   `9aa42d28895e4c5b6217a0f5689aece0578e8624` for
   `git merge-base HEAD main.collatz`. The parent branch moved outward while
   this pass ran, but no parent byte entered this branch.
3. **Resolving pin.** `git cat-file -t
   9aa42d28895e4c5b6217a0f5689aece0578e8624` printed `commit`.
4. **Pinned archive read.** The path-scoped archive command printed exactly
   the named lot and 18 files, then extracted it under the verifier's own
   `tmp/`. Every mathematical read came from that extraction. The final
   path-scoped archive recount again printed `18`.

The first subscription check found two auto-wired parent subscriptions but no
feed had ever been read and the inbox contained zero messages. PREPARE removed
both. The final table printed only
`sub_id,node,target,channel,created_at`; the passive inbox listing printed
`0 unread (0 total)` and `[]`. No inbox body or feed was consumed.

No `.fractal` directory other than this node's was read. Every corpus grep,
archive, or `git show` was path-scoped to the named lot, its named dependency
pages, or `math/lemmas.md`. The pinned author audit was opened only after
`attack_list.md` had been hashed and committed.

**Verdict: refutation-failed.**
