---
name: notes_l196_l200
desc: |
  Current adversarial leads for the dependency-ordered L196 and L200
  continuation; no verdict is filed here.
created: 2026-07-29T11:38:41Z
updated: 2026-07-29T11:38:41Z
---

# notes_l196_l200

## 7.3 live-ledger readiness snapshot

This is a readiness observation only, not the eventual dependency check. The
sanctioned read-only command was exactly:

```sh
git show main.collatz:math/lemmas.md
```

The selected live rows printed:

- L167: status `proved`, tier 1, no `standing: stale` mark;
- L195: status `proved`, tier 0, no `standing: stale` mark;
- L196: status `proved`, tier 0, no `standing: stale` mark;
- L199: status `proved`, tier 1, no `standing: stale` mark;
- L200: status `proved`, tier 0, no `standing: stale` mark.

Thus the one out-of-batch dependency named for this docket, L199, currently
meets the stated tier-at-least-1/no-stale readiness condition. L167, the
canonical-evaluator source named by L195, also currently stands at tier 1.
The ledger must be read again at actual filing time; this snapshot cannot be
used in its place. The parsed command output was preserved and re-read at
`tmp/execute/live_ledger_readiness_7.3.txt`.

## L196

The four asymptotic rows were re-derived manually from the frozen proof:

- anchor \(2^t-1\): \(D_{x+1}=-k\), all other primary reads constant,
  and both residues are \(-1\bmod 2^m\) once \(t-k\ge m\);
- jump-x1 \(2(2^t-1)\): \(D_{x+1}=t-k+1\), other reads bounded;
- descent \(2^t\): exact \(\Delta R=-k(\alpha+B_0)\);
- jump-x: after the `01` prefix the endpoint is
  \(2^{t-k+2}w_t\), hence \(D_x=t-k+1\).

The two Farkas substitutions are algebraically sound and in fact give strict
\(\alpha<0\) from the first pair and \(\alpha>0\) from the second. The next
attack should focus on realization for every rational \(c\), especially the
simultaneous floor-period and residue constraints, rather than rechecking the
one-line closure. Regardless of its mathematical truth, L196's batch-internal
(e) check must confront L195's failed whole-statement verdict.

## L200

There is a concrete candidate counterexample to both claimed vacuity
consequences. For every odd \(t\ge5\), take
\[
x_t=2^t,\qquad k(x_t)=\lfloor2\log_2x_t\rfloor=2t,\qquad
C_t=\{x:x\equiv2^t\pmod {2^{2t}}\}.
\]
The class \(C_t\) pins all \(2t\) scheduled letters by the same residue-word
bijection L200 invokes. Its intersection with the scale block
\([2^t,2^{t+1})\) is exactly the singleton \(2^t\): this is the sporadic
one-member behavior that L199 explicitly permits beyond its every-class
budget.

The scheduled word and response are symbolic:
\[
0^t(10)^{(t-1)/2}1,\qquad x_{2t}=2,\qquad
o=(t+1)/2,
\]
and over \(U_{\rm PRIMARY}\),
\[
D_x=1-t,\qquad D_{x+1}=D_{x-1}=D_{x+3}=D_{3x+1}=0.
\]
For \(m\in\{2,4\}\), \((h_0,h_1)=(0,2)\), while for \(m=0\) both are
0. Thus this is one residue class per scale with a class-forced, exact
kill-direction response \(D_x\to-\infty\), and it is also a
symbolic-in-\(t\) response. Unless “L7-style” has an unstated rule excluding
the singleton classes that L199 itself highlights, it directly contradicts
L200 consequences (i) and (ii). `memory/harness/verify_l200_singletons.py`
checks the formulas and scale membership exactly.

