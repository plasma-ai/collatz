# Pooled G0 corner verification report

**Pre-adjudication lot-1 verdict: refuted-as-stated.** The repaired canonical
frontmatter proposition survived every independent attack in this pass. The
frozen claim page nevertheless falsely says its plus-map orbit laws “hold
verbatim” on the positive \(3x-1\) twin: the exact twin cycle
\(5\xrightarrow{a=1}7\xrightarrow{a=2}5\) refutes both the stated residue and
\(v_2(x+1)\) laws. Separately, the primary entry-point documentation inventories
15 checks plus 12 checks, while the repaired second utility contains and
freshly prints 13 checks, for exactly 28 PASS rows overall. These are report
findings only; no tier motion is asserted.

## Vehicle and frozen artifact

- Verify vehicle: `main.collatz.g0.verify_corner_pool4`.
- Verifier branch: `main.collatz.g0.verify_corner_pool4`.
- Author branch at freeze: `main.collatz.g0`.
- Pinned commit:
  `42d65f4366d45736499f7c469a453643ab532b87`.
- Frozen paths read from committed bytes:
  - `math/g0_cycles/L575_corner_deviation_gap_fence/_index.md`
  - `math/g0_cycles/L575_corner_deviation_gap_fence/_proof.md`
  - `math/g0_cycles/L575_corner_deviation_gap_fence/_refutation.md`
  - `math/g0_cycles/L575_corner_deviation_gap_fence/evidence/_index.md`
  - `math/g0_cycles/L575_corner_deviation_gap_fence/evidence/main.py`
  - `math/g0_cycles/L575_corner_deviation_gap_fence/evidence/util/gap_bound.py`
  - `math/g0_cycles/L575_corner_deviation_gap_fence/evidence/util/independent_caps.py`
  - `math/g0_cycles/L575_corner_deviation_gap_fence/evidence/first_deviation_cap/_index.md`
  - `math/g0_cycles/L575_corner_deviation_gap_fence/evidence/first_deviation_cap/main.py`
  - `math/g0_cycles/L575_corner_deviation_gap_fence/evidence/first_deviation_cap/strip_narrowing.py`
  - `math/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/README.md`
  - `math/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/main.py`
  - `math/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/report.md`
  - `math/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/statement_strength_attack.py`
  - `math/lemmas.md`
  - `wiki/nodes/verify.md`
- Preserved verifier code:
  `harness/lot1_l575/verify.py` and
  `harness/lot1_l575/reproducibility_attack.py` and
  `harness/lot1_l575/twin_consequence_attack.py`.

## Independence

All facts below were read from command output.

1. **Committed-clean/no-merge state.** At the boundary,
   `git status --short --branch` printed only
   `?? .fractal/main.collatz.g0.verify_corner_pool4/` below the branch line:
   no tracked residue and no path outside this vehicle’s own seed. There was no
   `MERGE_HEAD`; `git log --merges --oneline main.collatz.g0..HEAD` printed no
   row. The same checks after frozen extraction gave the same result.
2. **Invariant merge base.**
   `git merge-base HEAD main.collatz.g0` printed
   `75ea091a412e9ef7a95d7db48bf0936c161fa989`, exactly the baseline recorded
   by PREPARE. No upstream merge was performed.
3. **Resolving pin.**
   `git cat-file -t 42d65f4366d45736499f7c469a453643ab532b87`
   printed `commit`.
4. **Committed-byte extraction.** The command

   ```sh
   git archive 42d65f4366d45736499f7c469a453643ab532b87 \
     math/g0_cycles/L575_corner_deviation_gap_fence math/lemmas.md \
     | tar -xv -C .fractal/main.collatz.g0.verify_corner_pool4/tmp/frozen
   ```

   printed the complete L575 inventory listed above and `math/lemmas.md`.
   A second `git archive` extraction printed `wiki/nodes/verify.md`.
   SHA-256 was printed for every extracted file; the claim card began
   `f56510dc…a57`, the proof `b5a6280b…452`, the primary entry point
   `b09bf5f0…bb2`, and the frozen ledger `f58e8557…a59`. No lot byte was read
   from the working-tree `math/` path.
5. **Subscription self-check.** At first PREPARE the table contained exactly
   two auto-wired parent subscriptions, `main.collatz.g0` channels `public`
   and `outbox`, sub-ids 156 and 155. Both were removed before any feed read;
   the inbox then printed 0 unread and 0 total. The EXECUTE re-check
   `fractal radio subs --json` printed `[]`. No subscription has been created.
6. **Inbox arrivals.** Every metadata listing through verdict filing printed
   `0 unread (0 total; --all shows everything)` and `[]`. No message body was
   opened, and there is no arrival UUID to log. The KILL/STOP exception was
   unexercised.

## Lot 1 — L575

### (a) Restatement

For an odd Syracuse orbit
\[
x_{i+1}=\frac{3x_i+1}{2^{a_i}},\qquad a_i=v_2(3x_i+1),
\]
write \(s_1<s_2<\cdots\) for the positions at which \(a_i\ge2\).
The claim says, unconditionally for every odd orbit, that \(a_i=1\) exactly
when \(x_i\equiv3\pmod4\), and that a state with
\(v_2(x+1)=k\) supplies exactly \(k-1\) consecutive one-letters before
the next deviation. Hence
\[
s_1=v_2(n+1),\qquad
s_{m+1}-s_m=v_2(x_{s_m+1}+1).
\]
The first carry is \(3^t-2^t\), \(t=s_1\), and after \(m\) deviations
\[
x_{s_m+1}<\frac{3^{s_m}(n+2^m)}{2^{s_m+m}},\qquad
2^{s_{m+1}-s_m}\le x_{s_m+1}+1.
\]

Separately, at a cell \((K,A)\), \(\Delta=2^A-3^K\), the valuation
translation
\[
v_2(n\Delta-3^K)=v_2(n+1)
\]
is asserted only under \(v_2(n+1)<A\). The stronger size condition
\(n+1<2^A\) is sufficient, not necessary.

At the stated corner cell, for an integer cycle minimum
\(t_0<n\le X^*\), the claim gives
\[
s_1\le72,\qquad
s_1\le26\Longrightarrow s_2\le114,\qquad
s_2\le186,
\]
with \(s_1=72\) possible only at
\(n=3\cdot2^{72}-1=14167099448608935641087\), and with
\(s_2\ge150\) forcing \(s_1\ge49\). An L573 sparse-comb candidate
therefore has \(r\le114\), \(h\le138\), and at most
\(2397\cdot137=328389\) parameter triples. More generally, violation of
\[
2^{s_{m+1}+m}
 <3^{s_m}(X^*+2^m)+2^{s_m+m}
\]
makes a word family candidate-vacuous. This is a word-design fence, not a
cycle exclusion by itself.

**Verdict: refuted-as-stated**, on the exact twin-duty consequence and
reproducibility surfaces identified in part (d). The canonical frontmatter
statement restated above was not refuted.

### (b) Audit-checklist verdicts

- **“Almost all” upgraded to “all”: survived.** The universal clauses have
  algebraic proofs; finite sweeps are not used to obtain their quantifiers.
- **Induction presupposing termination: not applicable.** The only induction
  decreases the finite integer \(v_2(x+1)\) strictly to 1.
- **Probabilistic or averaging heuristic presented as proof: not applicable.**
  Every load-bearing comparison is exact.
- **Circular use of a Collatz-equivalent statement: not applicable.** No
  no-cycle or all-orbits-home assertion is assumed.
- **Exceptional sets dropped from a density argument: not applicable.** There
  is no density argument; the valuation fence is explicit.
- **2-adic conjugacy misuse: survived in the canonical proof.** Its valuation
  calculation is directly on ordinary integers. A separate, false
  negation-transport consequence is refuted below rather than excused as
  context.
- **Finite verification cited beyond base-case coverage: survived for the
  theorem.** Symbolic derivations carry the universal claims. The executed
  finite sweeps are reported at their actual ranges.
- **Relaxed or averaged convergence substituted for the orbit: not
  applicable.** No convergence argument occurs.
- **Model-class transport instead of entailment: not applicable.** No
  axiom-system extension is classified.
- **Infinite-family uniformity inferred from finitely many instances:
  survived.** Uniformity follows from formulas in \(s_m,m,n\), with the
  corner specialization inserting the fixed \(X^*\).
- **Consequence sentences are claim surfaces: refuted.** Frozen
  `_index.md:135–137` says the laws in (i) “hold verbatim on the 3x-1 twin.”
  On the positive twin, \(5\mapsto7\mapsto5\) has letters \(1,2\):
  \(a=1\) occurs at \(5\equiv1\pmod4\), not \(3\pmod4\), and its first
  deviation is 2 while \(v_2(5+1)=1\). The correct transported law uses
  \(v_2(x-1)\) and residue \(1\bmod4\). The repaired threshold wording itself
  correctly separates exact 139 from sufficient \(P_2=150\); 74/190 is a
  weaker true over-cap.
- **Sequence quantifiers carry inventory bounds: survived.** The universal
  orbit law is genuinely per orbit; candidate claims explicitly carry the
  corner window and parameter ranges.
- **Reproducibility notes are claims: refuted.** Frozen
  `evidence/main.py:12,18`, `_index.md:105–108`, and
  `evidence/_index.md:11–14` advertise 15 checks plus 12 checks. A fresh run
  printed 15 plus 13, exactly 28. The added 4c site is the thirteenth second-leg
  check.
- **Verdict words spelled in full: survived.** This report uses
  `refuted-as-stated` and never an abbreviation.
- **Certified-bracket functions fail loudly: not applicable.** No capped
  iterative bracket routine supplies a warrant. The two relevant endpoint
  signs were compared directly as integers.
- **A harness leg with no failing input: survived.** The control run printed
  five `CONTROL FLIPPED` lines: threshold 140; reinstated stale
  \(+2^{s+m}\) shift; one tampered PASS row; removed window floor; and
  \(X^*\mapsto\lfloor X^*/2\rfloor\).

The neighboring evidence-clause discipline finds one further structural
defect: the top-level `evidence/main.py` does not aggregate
`evidence/first_deviation_cap/`, the subleg that checks the repaired 72/186
clauses. Those scripts ran successfully in this pass, and the independent
harness re-derived the clauses, so this is not a mathematical counterexample.
The merged-orbit deduplication discipline is not triggered because no ensemble
statistic is used.

### (c) Weakest steps re-derived

1. **Run law and closed element bound.** If
   \(x=2^ku-1\), \(u\) odd and \(k\ge2\), then
   \[
   \frac{3x+1}{2}=3\cdot2^{k-1}u-1.
   \]
   Thus the next letter is 1 and successor-plus-one has valuation \(k-1\);
   at \(k=1\), \(x\equiv1\pmod4\) and the current letter is at least 2.
   At \(s=s_m\), let total excess be \(d\ge m\) and prefix excesses
   \(d_j\le d\). Then
   \[
   \rho_s=\sum_{j<s}3^{s-1-j}2^{j+d_j}
      \le2^d(3^s-2^s),
   \]
   whence
   \[
   x_{s+1}
   \le\frac{3^sn}{2^{s+d}}+\frac{3^s-2^s}{2^s}
   <\frac{3^s(n+2^m)}{2^{s+m}}.
   \]

2. **Cell translation and floor-dependent first cap.** Put
   \(t=v_2(n+1)\). In
   \[
   n\Delta-3^K=n2^A-(n+1)3^K
   \]
   the terms have distinct valuations \(A\) and \(t\) when \(t<A\);
   their difference therefore has valuation \(t\). At the corner,
   \(y=n+1\) lies in
   \([t_0+2,X^*+1]\). Intersecting this interval with
   \(y=u2^h\), \(u\) odd, gives no \(h=73\) class and exactly \(u=3\)
   at \(h=72\). Without the lower endpoint,
   \(n=2^{73}-1=9444732965739290427391\) satisfies the ceiling and has
   \(s_1=73\), so \(t_0<n\) is load-bearing.

3. **Cap and Theorem-G endpoints.** For fixed \(t=s_1\),
   \[
   2^{s_2+1}\le3^t(X^*+1)+2^t.
   \]
   Exact bisection of this monotone integer inequality, enumerating \(t\)
   downward, gives maxima \(114\) at \(t=26\) and \(186\) at \(t=72\);
   the first cap reaching 150 occurs at \(t=49\). At \(m=2,r=114\),
   the strict design inequality gives \(h\le138\).
   For Theorem G with \(J=2\), (G2) is
   \(200T2^s<3^s\). The exact margins are
   \[
   3^{138}-200t_0\,2^{138}
   =-86766734675758543140970492632954058928464630185289246245817978711,
   \]
   and
   \[
   3^{139}-200(t_0+1)2^{139}
   =522665139779368511413055656670148880438068857702513596900018115067.
   \]
   Since \(t_0<T<t_0+1\), \(s_2=138\) fails even at the lower endpoint
   and \(s_2=139\) succeeds even at the upper endpoint. Hence 139 is exact;
   \(P_2=150\) is only sufficient.

### (d) Strongest attack and outcome

The attacks on the canonical frontmatter proposition failed. The repaired
\(t<A\) cell identity follows from unequal valuations; the exact endpoint
signs give threshold 139; the strict 4c predicate detects \(144\ge135\)
whereas the stale shifted predicate would compare 144 with 151; and the
reverse/bisection route independently reproduced every repaired cap and count.

The strongest whole-card attack **succeeded mathematically**. Frozen
`_index.md:135–137` says the plus-map laws in (i) “hold verbatim on the 3x-1
twin.” For the standard positive odd twin map
\(x\mapsto(3x-1)/2^{v_2(3x-1)}\),
\[
5\xrightarrow{a=1}7\xrightarrow{a=2}5.
\]
Thus the first letter is 1 although \(5\equiv1\pmod4\), and the first
deviation has position 2 although \(v_2(5+1)=1\). Negation transport does not
preserve L575(i) verbatim: it changes \(x+1\) to \(x-1\) and residue
\(3\bmod4\) to \(1\bmod4\).

Runnable witness:

```sh
.fractal/main.collatz.g0.verify_corner_pool4/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_corner_pool4/harness/lot1_l575/twin_consequence_attack.py \
  --repo-root .
```

It printed the two exact steps, both failed plus-law predicates, both successful
transported predicates, and `TWIN VERBATIM ATTACK HIT True`. Its `--controls`
run corrected the transport dictionary in memory and printed
`CONTROL FLIPPED twin_consequence_attack`.

A second statement-surface attack succeeded. At frozen
`evidence/main.py:12,18`, the entry-point docstring says its two utilities
contain 15 and 12 checks, advertising 27. Fresh execution from a new
`git archive` extraction printed 28 PASS rows: 15 in `gap_bound.py` and 13 in
`independent_caps.py`, whose repaired 4c is the added check. The same false
“12 checks” description occurs on `_index.md:108` and
`evidence/_index.md:14`.

Runnable exhibit:

```sh
.fractal/main.collatz.g0.verify_corner_pool4/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_corner_pool4/harness/lot1_l575/reproducibility_attack.py \
  --repo-root .
```

It printed `[15, 12] -> total 27`, fresh return code 0, fresh PASS rows 28,
and `REPRODUCIBILITY MISMATCH FOUND True`. Its control:

```sh
.fractal/main.collatz.g0.verify_corner_pool4/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_corner_pool4/harness/lot1_l575/reproducibility_attack.py \
  --repo-root . --controls
```

printed that correcting 12 to 13 in memory makes the advertised total 28 and
removes the mismatch. The refutation is therefore sensitized, exact, and
specific to the frozen bytes.

The disjoint reproduction leg is structurally separate from the authors’
routes. Author leg 1 uses `Fraction` and upward one-step power searches; author
leg 2 uses integer upward one-step searches. This verifier imports neither,
enumerates parameter ranges downward, and locates power thresholds by monotone
bisection. It also does not use pool 3’s bit-length cap primitive. Its normal
and control commands are the first two commands in
`harness/lot1_l575/README.md`.

### (e) Dependency check

The sanctioned verdict-time read was
`git show main.collatz.g0:math/lemmas.md`. The parent branch resolved to
`88a7966938475d1a5adb3c57bcbbafb88436a75a`; the ledger bytes had SHA-256
`94858031974c82a4cafe1c8cfedd6f6b60ee9e532475c86349028d04bb89b165`.

| Row | Actual use | Live tier | `standing: stale` |
| --- | --- | ---: | --- |
| L2 | cycle/minimum-word framework; declared | 2 | absent |
| L45 | drop identity named under the run law; declared | 1 | absent |
| L229 | corner cell, \(X^*\), and retained W92 hypotheses; declared | 1 | absent |
| L370 | certified integer floor \(t_0\), load-bearing for \(s_1\le72\) | 1 | absent |
| L119 | conservative direct reading of repeated C8 hypothesis | 1 | absent |
| L183 | conservative direct reading of repeated Theorem \(21'\) hypothesis | 1 | absent |
| L230 | conservative reading of the statement’s L229/L230 window attribution | 1 | absent |

Every external premise stands at tier at least 1 with no stale mark, so the
standing component of part (e) passes. The frontmatter
`depends_on: [L2, L45, L229]` nevertheless omits load-bearing L370; that is a
dependency-metadata defect under the corpus law.

L619 is tier-0 parallel context (“as on L619”), not support: L575 itself assumes
\(t_0<n\). L573 supplies quoted sparse-comb definitions and is a downstream
identification target; L574 is likewise a downstream consequence target.
Both are used only at candidate standing. L369 is explanatory context. Thus no
batch-internal tier-0 row supports this proof, and this lot’s
`refuted-as-stated` verdict only informs lots 2 and 3.

## Lot 2 — L573

**NOT YET VERIFIED — pending.**

### (a) Restatement

Pending.

### (b) Audit-checklist verdicts

Pending.

### (c) Weakest steps re-derived

Pending.

### (d) Strongest attack and outcome

Pending.

### (e) Dependency check

Pending.

## Lot 3 — L574

**NOT YET VERIFIED — pending.**

### (a) Restatement

Pending.

### (b) Audit-checklist verdicts

Pending.

### (c) Weakest steps re-derived

Pending.

### (d) Strongest attack and outcome

Pending.

### (e) Dependency check

Pending.

## Lot 4 — L618

**NOT YET VERIFIED — pending.**

### (a) Restatement

Pending.

### (b) Audit-checklist verdicts

Pending.

### (c) Weakest steps re-derived

Pending.

### (d) Strongest attack and outcome

Pending.

### (e) Dependency check

Pending.

## Lot 5 — L619

**NOT YET VERIFIED — pending.**

### (a) Restatement

Pending.

### (b) Audit-checklist verdicts

Pending.

### (c) Weakest steps re-derived

Pending.

### (d) Strongest attack and outcome

Pending.

### (e) Dependency check

Pending.

## Lot 6 — M21-X mixed-rung dossier

**NOT YET VERIFIED — pending.**

### (a) Restatement

Pending.

### (b) Audit-checklist verdicts

Pending.

### (c) Weakest steps re-derived

Pending.

### (d) Strongest attack and outcome

Pending.

### (e) Dependency check

Pending.
