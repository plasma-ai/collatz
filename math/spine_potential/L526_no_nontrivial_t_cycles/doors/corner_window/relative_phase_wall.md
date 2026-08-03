---
name: spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/relative_phase_wall
title: The relative-phase wall at the corner's full modulus
desc: |
  The corner's closure demand is a membership question for a single
  residue, and the whole translation-invariant instrument family cannot
  answer it. The corner carry set S(A,K) has at most C(A,K) residues
  modulo Delta and C(A,K) < 2^(A-74) < Delta, so both a hit phase and an
  avoiding phase exist with every phase-blind summary held fixed. Walls
  the phase-blind CVP / covering-radius / transference class at the full
  modulus (strictly upgrading the recorded (7,5) covering-radius
  vacuity), and -- by the same token -- the absolute-value circle
  method, for which the exact constant is sum_{xi != 0} |f(xi)| >=
  Delta - |S|, so the triangle-inequality count bound is never below 1.
  Survives the all-block-profiles union (Vandermonde) and the
  non-wrapping restriction (an m = 2 split closes that crack; the
  canonical 92-block partition does not). Carries a one-sided
  translation-invariance pre-filter. Tier 1: survived independent
  fresh-context adversarial verification whole (isolated verify
  steward, refutation-failed); the tier-1 standing rests on the
  parent countersign; rungs per result.
tags: []
sources: []
created: 2026-07-31T10:40:54Z
updated: 2026-07-31T10:40:54Z
---

# The relative-phase wall at the corner's full modulus

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/_index|..]]

***

**Tier: 1 (survived independent fresh-context adversarial
verification; the standing rests on the parent countersign).** The
whole page — the determinant/containment argument, the strengthened
epsilon certificate Delta > 2^(A-74) + 2^(A-100) with
w < A - 100 closing the W6 non-wrapping crack, the Fourier
normalization, and the (7,5) exemplar figures — survived an isolated
verify steward's refutation attempt whole (refutation-failed; the
report re-established the load-bearing inequalities with a fourth log
decomposition and exact rational tails, reproduced the 32,444
signed-state triples / 31,939 residues / zero in-window residue count
directly modulo the quoted prime by a different algorithm, and
confirmed the modulus-fidelity sensitivity leg). The steward noted the
older W6f evidence leg is insufficient IN ISOLATION — the strengthened
certificate, separately stated on this page, is the load-bearing leg.
The two graders, named: (1) the isolated verify steward
`main.collatz.g0.verify_pool9` (Lot 2 of its pooled docket — the
refutation-failed-whole verdict above); (2) the countersigning parent
`main.collatz`, whose non-author countersign (its audits ledger,
"Countersign — g0's relative_phase_wall tier-1 booking (pool9 Lot 2)")
is the act the tier-1 assertion rests on — the assertion is never the
author's. Durable attribution: the verified page state is frozen pin
`fcd08fb40b8834aa267eda51b37269f495dc6fba`; the verification vehicle is
`main.collatz.g0.verify_pool9` (report
`.fractal/main.collatz.g0.verify_pool9/report/report.md`, Lot 2;
decisive harness
`.fractal/main.collatz.g0.verify_pool9/harness/lot2_relative_phase_wall/audit.py`).
Evidence-coverage note, per the countersign: the steward harness's only
negative control acts on the hit side and never exercises the
avoid-side epsilon leg the booking leans on; the countersign's disjoint
epsilon re-derivation is adopted as the keeper leg
`evidence/verify/relative_phase_wall_epsilon_keeper.py` (terminal
`RPW_EPSILON_KEEPER_OK`, exit 0; discriminating control
`--control eps73` exits 1).
Rungs are stated per result below. Results 1–3 are the 2.15 ATTACK's,
re-derived independently at CONVERGE; results 4–7 are CONVERGE's own
extensions. Every result on this page is *elementary* — the value is
that the demand's whole instrument family is closed exactly, at the
corner's own constants, rather than heuristically at a toy prime.

## Setting

Fix the corner cell

\[
 K=205632218873398596256,\qquad
 A=325919355854421968365,\qquad
 \Delta=2^A-3^K>0 .
\]

For a cell \((a,k)\) the exact carry set is

\[
 C(a,k)=\Bigl\{\textstyle\sum_{j=1}^{k}3^{k-j}2^{q_j}\;:\;
      0\le q_1<\cdots<q_k\le a-1\Bigr\},
\]

and \(S:=C(A,K)\) is the corner census: by L2's closure identity a word
of the cell closes exactly when \(\Delta\mid S(w)\), i.e. when
\(0\in S \bmod \Delta\). The carry map is injective (successive least
\(2\)-adic valuations recover \(q_1,q_2,\dots\) in order), so
\(|S|=\binom{A}{K}\).

**Standing scarcity certificate.** \(\Delta\) is odd and \(\equiv2\pmod3\)
(\(A\) is odd), and

\[
 \prod_i|C_i|\;\le\;\binom{A}{K}\;\le\;\frac{2^{3A}}{3^{A-K}5^{K}}
 \;<\;2^{A-74}\;<\;\Delta ,
\]

the middle strict inequality reducing exactly to \(3^{12}>2^{19}\),
\(5^{16}>2^{37}\) and

\[
 35K-20A-3552=678740543480511498108>0 .
\]

## 1. The wall — rung: candidate proof awaiting adversarial audit

Fix an admissible block-cell partition \((A_i,K_i)_{i\le m}\), \(m\ge2\),
\(1\le K_i\le A_i-2\). Concatenation gives the closure form
\(L(X)=\sum_iu_iX_i\) with
\(u_i=2^{A_1+\cdots+A_{i-1}}3^{K_{i+1}+\cdots+K_m}\); every \(u_i\) is a
unit mod \(\Delta\), so the closure congruence is equivalent to the single
pivot congruence \(\phi(x')\in C_m\) with
\(\phi(z)=\sum_{i<m}a_iz_i\), \(a_i\equiv-u_m^{-1}u_i\).
Put \(\Lambda=\ker\phi\), \(P=\prod_{i<m}C_i\), and let \(d(t)\) be the
integral \(\ell^\infty\) distance from \(P\) to \(\phi^{-1}(C_m+t)\).

> **Theorem 1.** \(\det\Lambda=\Delta\) and
> \(\Lambda^*=\mathbb Z^{m-1}+\mathbb Z\,a/\Delta\). At least one phase has
> \(d(t)=0\); at most \(\prod_i|C_i|\) do; hence at least
> \(\Delta-\prod_i|C_i|>0\) phases have \(d(t)\ge1\). Consequently any
> phase-blind uniform upper bound is \(\ge1\) and cannot certify
> containment via \(d(0)<1\), and any phase-blind uniform lower bound is
> \(\le0\) and cannot certify separation via \(d(0)>0\) — even given the
> complete \(\Lambda,\Lambda^*\) and every covering radius, successive
> minimum and short-vector statistic attached to them.

The hit phases are exactly \(\mathcal T=\phi(P)-C_m\), so
\(|\mathcal T|\le|P||C_m|=\prod_i|C_i|\); off \(\mathcal T\) the two sets
are disjoint subsets of \(\mathbb Z^{m-1}\), so their \(\ell^\infty\)
distance is at least \(1\). The scarcity certificate supplies
\(\prod_i|C_i|<\Delta\).

## 2. The canonical instantiation — rung: candidate proof awaiting audit

\(A=92\cdot3542601694069804003+89\) and
\(K=92\cdot2235132813841289089+68\); the canonical balanced partition has
dimension \(91\), determinant \(\Delta\), cyclic dual as above, and pivot
cell \((A_{92},K_{92})=(3542601694069804003,2235132813841289089)\), whose
target is the literal set \(C(A_{92},K_{92})\subset[0,\Delta)\). Every
balanced block at every \(m\ge2\) is no-wrap: using \(3^{200}<2^{317}\),

\[
 200\lceil A/2\rceil+117\lceil K/2\rceil<200(A-74),
\]

with exact scaled margin \(20562450781348378940624\).

## 3. Exact improvement over the recorded (7,5) baseline — same rung

At the linear_form_kernel lead's exemplar (modulus \(44835377399\),
dimension \(46\), \(31939\) source residues, \(W=203490\) target cosets),
the same union bound leaves at least

\[
 44835377399-31939\cdot203490=38336110289
\]

avoiding phases — more than \(85.5\%\) — while a hit phase exists, with
identical determinant, dual, covering radius and short-vector data. The
recorded observation was that the *naive* covering-radius comparison is
vacuous there; this is stronger, and it holds at the corner's own
modulus rather than at a fixed prime divisor.

## 4. Partition-free form — rung: proved (elementary)

> **Theorem 4.** \(|S\bmod\Delta|\le\binom{A}{K}<2^{A-74}<\Delta\), so the
> corner admits both a hit phase and an avoiding phase. No rule invariant
> under \(S\mapsto S+t\) can decide whether \(0\in S\).

No partition, no kernel lattice, no dual and no balancedness enter. The
lattice apparatus of §1–§2 is *packaging* for the branch-(a) instrument;
it is not load-bearing for the wall.

## 5. All block profiles at once — rung: proved (elementary)

Fix a composition \((A_1,\dots,A_m)\) of \(A\). Summing the per-profile
bound over every \(K\)-profile and applying Vandermonde,

\[
 \Bigl|\bigcup_{\kappa}\mathcal T_\kappa\Bigr|
 \;\le\;\sum_{\kappa}\prod_i\binom{A_i}{K_i}
 \;=\;\binom{A}{K}\;<\;\Delta ,
\]

so a single phase is avoided by **every** profile simultaneously. An
instrument that sees all block profiles at once, phase-blindly, is walled
too. The hit phases have relative density below \(2^{-1.6\times10^{19}}\)
in \(\mathbb Z/\Delta\): the heuristic verdict at the corner is "miss" by
about \(1.6\times10^{19}\) bits, and the wall is exactly the statement
that this margin cannot be cashed phase-blindly.

## 6. The Fourier form — rung: proved (elementary; folklore in general form)

Write \(f(\xi)=\sum_{s\in S}e_\Delta(\xi s)\). Then
\(|f_{S+t}(\xi)|=|f_S(\xi)|\): **Fourier magnitudes are phase-blind data**,
so the absolute-value circle method lies inside the walled class. The
exact constant:

> **Theorem 6.** For any nonempty \(S\subseteq\mathbb Z/N\) with \(|S|<N\),
> \(\sum_{\xi\ne0}|f(\xi)|\ge N-|S|\). Hence for every residue \(t\) the
> triangle-inequality bound
> \(\#\{s=t\}\le|S|/N+N^{-1}\sum_{\xi\ne0}|f(\xi)|\) is at least \(1\), and
> can never establish \(\#\{s=t\}=0\).

*Proof.* \(\sum_\xi|f|^2=N|S|\) (Parseval / pair counting), so
\(\sum_{\xi\ne0}|f|^2=N|S|-|S|^2\); each \(|f(\xi)|\le|S|\), whence
\(\sum_{\xi\ne0}|f|\ge(N|S|-|S|^2)/|S|=N-|S|\). \(\square\)

At the corner this closes the entire absolute-value exponential-sum
route — **including perfect square-root cancellation in every individual
sum**. The general lemma is folklore in analytic number theory; what is
recorded here is that it applies verbatim to the corner demand and that
it is the *same* wall as §1 seen in the Fourier basis.

## 7. The non-wrapping crack, and its closure — rung: proved (elementary)

Corollary C's no-wrap hypothesis is a **phase-sensitive** datum: the
translates \(C_m+t\) that straddle \(0\) are exactly
\(t\in[\Delta-\max C_m,\Delta)\), so an instrument entitled to assume "my
target does not wrap" is not phase-blind, and §1's hit-phase witness is
not controlled to lie outside that window. The crack is structural, not
an artefact of one partition: \(|C_m|\le2^{A_m}<2^{A_m+(\log_23-1)K_m}\),
so the guaranteed size of \(\mathcal T\) from one source point never
exceeds the wrapping window at any cell — the canonical 92-block
partition of §2 does **not** close it.

> **Theorem 7.** Take \(m=2\) with
> \((A_1,K_1)=(\lfloor2A/3\rfloor,\lfloor2K/3\rfloor)\). Both blocks are
> no-wrap, so \(\phi(x)=a_1x\) is injective on \(C_1\) and
> \(|\mathcal T|\ge|C_1|=\binom{A_1}{K_1}\), which exceeds the wrapping
> window by more than \(5.6\times10^{19}\) bits. Hence a **non-wrapping**
> hit phase exists, and non-wrapping avoiding phases exist a fortiori:
> the wall survives restriction to the non-wrapping subfamily.

The a-fortiori count is exact, not just positive: the strengthened
certificate \(\Delta>2^{A-74}+2^{A-100}\) (same series machinery, one
extra binary digit of demand) gives, with the window exponent
\(w:=A_2+(\log_23-1)K_2<A-100\), at least
\(\Delta-2^{A-74}-2^{w}>2^{A-100}-2^{w}>0\) non-wrapping avoiding
phases.

## 8. The pre-filter (one-sided kill test)

Implement a candidate instrument as \(I(P,C,\Lambda,N)\). **If
\(I(P,C+t,\Lambda,N)=I(P,C,\Lambda,N)\) for all \(t\), it is PRE-KILLED**
— no derivation needed. Verified PRE-KILLED on the named slate:
determinant; dimension; source/target cardinalities; the
Gaussian-heuristic count \(|P||C|/N\); \(\lambda_1(\Lambda)\); the
covering radius \(\mu(\Lambda)\); target shape up to translation; the
Fourier magnitude spectrum. Verified SURVIVING (controls): the actual hit
predicate; the least residue of \(C\); the \(2\)-adic valuation profile of
\(C\); the representative span \(\max C-\min C\) (the §7 crack). Passing
the filter is necessary, never sufficient.

## 9. Scope — what this page does NOT say

- It does not determine \(d(0)\), exclude any corner word, or prove L526.
- Translated targets need not be carry sets; they are affine
  counterinstances to a metric theorem claimed phase-invariant. A theorem
  that uses the **absolute arithmetic origin** of \(C_m\) is outside the
  wall — that is the surviving branch-(a) object.
- The surviving obligation, exactly: construct a quantity that changes
  under \(C_m\mapsto C_m+t\) and prove its value at \(t=0\), consuming the
  geometric-progression kernel together with the literal sparse carry
  values. §6 sharpens this: in the Fourier basis the surviving datum is
  the **phase** \(\arg f(\xi)\), never the magnitude.

## 10. Fences and sign

No factor of \(\Delta\) is selected (the fixed-conductor fence is not
touched — full modulus only). Cardinality is used only to prove method
indistinguishability, never as an actual-phase exclusion. No new
\(\mathbb Z\)-linear carry functional is constructed, so the carry_collapse
one-sided pre-filter is respected; the existing unique linear pivot is
accepted and a class of ways to ignore its phase is closed. No complement
or run-law identity, and no \(m=2\) kill is claimed (Theorem 7 uses an
\(m=2\) split only to exhibit phases). The \(+1\) sign-site is the absolute
affine phase itself: every element of every \(C_i\) is a sum of odd-step
\(+1\) monomials and closure places the target at \(t=0\). Being a wall,
the page excludes no word and owes no twin exclusion (L5, L118, L167 are
untouched: no Archimedean-only exclusion, no orbit-profile consequence,
no descent certificate).

## 11. Evidence

All engines live in `evidence/relative_phase_wall/` and are
standard-library only; `main.py` orchestrates the full battery into a
temporary directory and prints per-engine lines. Expected terminal
line: `status=pass`.

- `evidence/relative_phase_wall/phase_wall.py` with `run_all.py` —
  §1–§3's primary engine: 23 exact checks plus four verdict-flipping
  controls (`delta_sign`, `count_power`, `saturate_target`,
  `exemplar_count`), all rejected (`controls_rejected=4/4`).
- `evidence/relative_phase_wall/independent_wall_check.py` — 11 checks:
  the entropy count route at pivot \(1261/2000\), Hermite bases and
  exhaustive phase models at 17 small moduli.
- `evidence/relative_phase_wall/rerun_exemplar_75.py` — re-runs the
  tracked (7,5) orbit enumerator (§3's data: 32,444 realized triples,
  31,939 distinct residues, 0 actual-window hits) from the repo tree.
- `evidence/relative_phase_wall/converge_independent.py` — 17 checks,
  0 failures. The corner certificate re-derived on an independent log
  decomposition
  (\(\ln2=2\operatorname{atanh}\frac15+2\operatorname{atanh}\frac17\),
  \(\ln3=4\operatorname{atanh}\frac15+2\operatorname{atanh}\frac17\)), an
  independent entropy pivot \(63/100\), and a libmpdec cross-check.
- `evidence/relative_phase_wall/phase_wall_extension.py` — 19 checks,
  0 failures. §4–§8, including the exhaustive Vandermonde verification,
  the exact integer Parseval identity, and the pre-filter slate with
  its controls.
- `evidence/relative_phase_wall/resolve_independent.py` — 19 checks,
  0 failures, plus four verdict-flipping controls of its own
  (`truncated_log`, `weak_power`, `saturate_model`, `bad_window`), all
  rejected. A third fully independent implementation: log constants via
  \(\ln2=4\operatorname{atanh}\frac16+2\operatorname{atanh}\frac1{99}\),
  \(\ln3=6\operatorname{atanh}\frac16+3\operatorname{atanh}\frac1{99}+\operatorname{atanh}\frac1{17}\)
  (both validated exactly as rational identities), power certificates
  \(3^{53}>2^{84}\), \(5^{28}>2^{65}\) with exact margin
  \(1093K-616A-109816>0\), the strengthened certificate
  \(\Delta>2^{A-74}+2^{A-100}\) (§7's exact a-fortiori count), and
  full-brute-force wall models at corner-format moduli
  \(2^7-3^3=101\), \(2^9-3^4=431\), \(2^{11}-3^4=1967\) (m = 3) —
  at the first, the actual phase misses by exact distance 3 while
  phase 1 hits, with identical phase-blind data.
