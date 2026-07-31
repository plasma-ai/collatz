---
name: g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/delta_adjacent_window
title: 'The adjacent-depth analytic window: DE(a)'
desc: |
  Candidate proof (tier 0): consuming L328 at its live tier and
  candidate Corollary D of s1_size_lemma at its recorded author
  standing, for every j >= 28 the adjacent depth r = j−2 has
  Delta(j−2, j) > 20000, with explicit integer seam thresholds
  2 <= A < C <= q_j − 3 for which both raw F_0 and F_3 base
  inequalities hold and C − A > 9996 — DE(a) closes conditionally with
  j_0 = 28, c_sel = 20000, w_min = 9996, r(j) = j − 2. Carries the
  self-contained (S2) conductor-size leg with exact constants
  (p_j − log2(q_j + q_{j+1}) − 103/100 < log2|D_j| <
  p_j − log2 q_{j+1} − 3/100, four-line proof from the classical CF
  bracket), so the window conditions only on (S1) + L328 + the
  displayed (S2) proof. Archimedean size leg only, sign-blind by
  itself. Checkers: evidence/depth_free/delta_bound_check.py,
  evidence/depth_free/s2_exact_check.py.
tags: []
sources: []
created: 2026-07-30T17:33:52Z
updated: 2026-07-30T17:33:52Z
---

# The adjacent-depth analytic window: DE(a)

**Standing: tier 0; one independent fresh-context adversarial verification
cycle survived.** The pooled DE-docket verification returned
**refutation-failed** for the page's explicitly conditional theorem
(conditioning on candidate Corollary D but using only L328's denominator
interface and the page's self-contained S2 proof, the disjoint exact
reproduction confirmed the displayed inequality chain; the verdict report
lives with the verifying steward's records). Candidate proof, conditional
on its stated imports; composable at that standing.

## Statement

Consuming L328 at its live tier and candidate Corollary D of `s1_size_lemma`
at its recorded author standing: for every j >= 28 the adjacent depth r = j−2
has Delta(j−2, j) > 20000, and there are explicit integer seam thresholds
2 <= A < C <= q_j − 3 for which both raw F_0 and F_3 base inequalities hold,
with C − A > 9996. Hence DE(a) closes with

    j_0 = 28,   c_sel = 20000,   w_min = 9996,   r(j) = j − 2.

Constants verified exactly: 18919/100, 2516227/1000, 10153/5, 203863/100,
F_27 = 196418 > 2^17, monotonicity certificate 4c < 2^17, and
f(2^17) = 20721511/1000 > 20000.

## Conditionality

DE(a) closes **conditionally**: Corollary D and the (S1)/(S2) package are
own-chain tier-0 candidates, so this is not an unconditional theorem. The
(S2) conductor-size input is proved self-contained below with exact
constants, so the window conditions only on (S1) + L328 + the displayed
(S2) proof — no silent dependency on the whole `s1_size_lemma` package for
the conductor-size input. The statement of record for the shared (S2)
content remains `s1_size_lemma.md`'s Candidate Lemma S2; this page cites
that statement of record and never forks it.

## (S2), self-contained

### Statement (S2, exact constants)

For every convergent level j ≥ 2 of α = log₂3, with θ_j = q_jα − p_j and
D_j = 2^{p_j} − 3^{q_j}:

    p_j − log₂(q_j + q_{j+1}) − 103/100  <  log₂|D_j|  <  p_j − log₂ q_{j+1} − 3/100.

### Proof (self-contained, four lines)

1. **Factor the conductor.** 3^{q_j} = 2^{αq_j} = 2^{p_j + θ_j}, so
   |D_j| = 2^{p_j}|2^{θ_j} − 1|.
2. **The classical bracket.** θ_j = (−1)^j/(β_{j+1}q_j + q_{j−1}) with
   β_{j+1} = [a_{j+1}; a_{j+2}, …] ∈ [a_{j+1}, a_{j+1}+1), hence
   q_{j+1} < β_{j+1}q_j + q_{j−1} < q_{j+1} + q_j, i.e.
   1/(q_j + q_{j+1}) < |θ_j| < 1/q_{j+1} ≤ 1/q_3 = 1/5 for j ≥ 2.
3. **The exponential bracket.** For 0 < |t| ≤ 1/2:
   |t|·ln2·2^{−|t|} < |2^t − 1| < |t|·ln2·2^{|t|}
   (from x e^{−x} < 1 − e^{−x} and e^x − 1 < x e^x on x = |t| ln 2).
4. **Assemble.** log₂|D_j| = p_j + log₂|θ_j| + log₂ln2 ± |θ_j| with
   log₂ln2 = −0.5288…, |θ_j| ≤ 1/5; both edges follow with room:
   −0.5288 + 0.2 = −0.3288 < −3/100 and −0.5288 − 0.2 = −0.7288 > −103/100. ∎

### Machine check (fresh, exact, no floats)

`evidence/depth_free/s2_exact_check.py`: CF digits of log₂3 derived by exact
integer power comparison on exponent-pair states (derived head
[1,1,1,2,2,3,1,5,2,23,2,2,1,1] = the corpus head); each edge decided at
100× exponent scale by a directed 1200-bit-mantissa bracket whose
pass/fail verdicts are separated by a ~2^{−1192} relative band (an
undecided row is an error, never a pass). Result: **11/11 rows pass both
edges (j = 2..12)**; controls `upper_too_strong` (offset 3/100 → 1) and
`lower_too_strong` (offset 103/100 → 2/5) both exit 1, failing at
{2..10,12} and {4,6,8,11} respectively — the lower control's failing set
is exactly the large-next-digit rows, as the bracket predicts.

Re-run:

    python3 evidence/depth_free/s2_exact_check.py
    python3 evidence/depth_free/s2_exact_check.py --mutation upper_too_strong   # must exit 1
    python3 evidence/depth_free/s2_exact_check.py --mutation lower_too_strong   # must exit 1

Fences for this leg: no tier asserted; the statement of record for the
shared content remains `s1_size_lemma.md`'s Candidate Lemma S2; L328
untouched (nothing here consumes the effective measure — the bracket is
Dirichlet/CF-classical); L5/L118/L167 untouched (a size statement, no
census, no descent, no counting claim).

## Precise result

Let \(\alpha=\log_2 3\), let \(p_n/q_n\) be its convergents, and retain
the notation of the candidate S1/S2 package:
\[
 \Delta(r,j)=\log_2|D_j|-\log_2K_{r,j}
             -\frac{p_{r+1}+p_r-2}{2}.
\]
Assume:

1. L328's live tier-1 denominator interface
   \[
   q_{n+1}<360q_n^{133/10};
   \]
2. candidate Corollary D in `s1_size_lemma.md`, at its recorded
   author-standing.

Then for every \(j\ge28\), the adjacent depth \(r=j-2\) satisfies
\[
 \Delta(j-2,j)>20000.
\]
Moreover there are explicit integer seam thresholds \(2\le A<C\le q_j-3\)
for which the raw \(F_0\) and \(F_3\) base inequalities both hold, with
\[
 C-A>9996.
\]
Thus Theorem DE's analytic part (a) closes, conditionally on the candidate
S1/S2 package, with
\[
 j_0=28,\qquad c_{\rm sel}=20000,\qquad w_{\min}=9996,
\qquad r(j)=j-2.
\]

This does **not** prove Theorem DE: the same depth need not satisfy selector
hypothesis (W1), and the separate obstruction is in
`selector_l328_obstruction.md`.

## Derivation

Put
\[
 d=p_{j-1}-p_{j-2},\qquad \gamma=\frac{133}{10}.
\]
Candidate Corollary D at \(r=j-2\), \(m=2\), gives
\[
 \Delta(j-2,j)\ge
 \frac d2-
 \log_2\!\left(\frac{q_j(q_j+q_{j+1})}{q_{j-1}}\right)
 -\epsilon_{j-2}-\frac3{100},                 \tag{1}
\]
where
\[
 \epsilon_{j-2}=\frac4{q_{j-1}}+\frac4{q_j}<8. \tag{2}
\]

### Bounding the logarithmic term

Write
\[
 L=\log_2\!\left(\frac{q_j(q_j+q_{j+1})}{q_{j-1}}\right).
\]
Since \(q_{j+1}>q_j\), two uses of L328 give
\[
\begin{aligned}
L
&<1+\log_2q_j+\log_2q_{j+1}-\log_2q_{j-1}\\
&<1+(2+\gamma)\log_2 360+
   \bigl(\gamma(1+\gamma)-1\bigr)\log_2q_{j-1}. \tag{3}
\end{aligned}
\]
The last coefficient is exactly
\[
\gamma(1+\gamma)-1=\frac{18919}{100}.          \tag{4}
\]
Next,
\[
 d=(a_{j-1}-1)p_{j-2}+p_{j-3}.                 \tag{5}
\]
If \(a_{j-1}\ge2\), then \(p_{j-2}\le d\), so
\[
q_{j-1}\le p_{j-1}=p_{j-2}+d\le2d.
\]
If \(a_{j-1}=1\), then \(d=p_{j-3}\); using
\(p_{j-2}<2q_{j-2}\), L328, and \(q_{j-3}\le p_{j-3}=d\),
\[
p_{j-1}=p_{j-2}+d<720d^\gamma+d\le721d^\gamma.
\]
Consequently, in both cases,
\[
 q_{j-1}<721d^\gamma.                           \tag{6}
\]

Using only \(360<2^9\) and \(721<2^{10}\), (3)--(6) yield
\[
 L<
 \frac{10153}{5}
 +\frac{2516227}{1000}\log_2d.                 \tag{7}
\]
Combining (1), (2), and (7),
\[
 \Delta(j-2,j)>
 f(d):=\frac d2-\frac{2516227}{1000}\log_2d
              -\frac{203863}{100}.             \tag{8}
\]

All partial quotients are positive, so the numerator recurrence dominates
Fibonacci:
\[
p_n\ge F_{n+2}.
\]
Equation (5) also gives \(d\ge p_{j-3}\). Hence for \(j\ge28\),
\[
d\ge F_{27}=196418>2^{17}.                      \tag{9}
\]
The function \(f\) is increasing for \(d\ge2^{17}\): since
\(\ln2>1/2\),
\[
f'(d)>\frac12-\frac{2(2516227/1000)}d>0;
\]
the last inequality is certified by
\[
4(2516227/1000)<2^{17}.
\]
Finally,
\[
f(2^{17})=
\frac{20721511}{1000}=20721.511>20000.          \tag{10}
\]
This proves the displayed \(\Delta\) bound.

### Explicit raw threshold window

Put \(b=p_{j-1}+p_{j-2}-2\) and \(\delta=\Delta(j-2,j)\). Define
\[
\begin{aligned}
x&=\frac{b/2+5-\alpha-\delta}{\alpha},&
A&=\max(2,\lceil x\rceil),\\
u&=\frac{b/2+\delta-2}{\alpha},&
C&=\lceil u\rceil-2.                            \tag{11}
\end{aligned}
\]
For standard-word heights,
\[
E_s=\lfloor\alpha(s+1)\rfloor-1
   >\alpha s+\alpha-2.
\]
Thus (11) gives
\[
 E_A>b/2+3-\delta
     =\log_2K_{j-2,j}+b+3-\log_2|D_j|,          \tag{12}
\]
which is the exact raw \(F_0\) base inequality: its normalized magnitude is
\(K2^{b-E_A+1}\), and comparison with \(|D_j|/4\) costs the displayed
three bits. Also
\[
\alpha(C+1)<b/2+\delta-2
  =\log_2|D_j|-\log_2K_{j-2,j}-2,               \tag{13}
\]
the raw \(F_3\) base inequality.

The thresholds lie in the seam range. Indeed
\(\log_2|D_j|<p_j\), \(\log_2K_{j-2,j}\ge0\), and the standard
convergent error \(|\theta_j|=|q_j\alpha-p_j|<1/q_{j+1}\le1/5\) for
\(j\ge2\) (so \(p_j<\alpha q_j+1/5\)) together with the certified bound
\(\alpha<8/5\) gives
\[
u<\frac{p_j-2}{\alpha}<q_j-\frac{9/5}{\alpha}<q_j-\frac98.
\]
Hence \(\lceil u\rceil\le q_j-1\) and \(C\le q_j-3\).

For the width, if \(x\ge1\), then \(A\le x+1\) and \(C\ge u-2\), whence
\[
C-A\ge u-x-3
     =\frac{2\delta}{\alpha}-2-\frac7\alpha
     >\delta-\frac{20}{3}>19993.
\]
If \(x<1\), then \(A=2\), and
\[
C-A\ge u-4>\frac{\delta}{2}-4>9996.
\]
This proves the uniform claimed width.

**Endpoint audit.** The raw \(F_0\) prose inequality has been printed with
\(+2\); the exact normalized family in `selector_theorem.md` is
\(K2^{b-E_A+1}<|D_j|/4\), which requires \(+3\). Equation (12) deliberately
proves the stronger, exact form; the one-bit prose discrepancy does not
affect the \(\Delta>20000\) result or \(w_{\min}=9996\), but any corpus
statement using the raw window must carry the \(+3\) form
(`selector_reduction.md`'s base inequality is the repaired site).

## Sign-site and fences

The \(+1\) enters the Böhm--Sontacchi numerator \(\rho\), and L618(i)
transports it to the base monomial
\[
(-1)^{r+1}2^{p_{r+1}+p_r-2}K_{r,j}.
\]
Inequalities (12)--(13) are precisely the \(F_0/F_3\) locations where that
base term is pinched against \(|D_j|\). The derivation above is only the
Archimedean size leg and is therefore sign-blind by itself: it makes no
divisibility exclusion, positivity inference, descent claim, census claim,
or universal gcd claim, and does not evade L5/L118/L167.

The result consumes the S1/S2 package at candidate author-standing, so this
dossier cannot carry a stronger label. It also says nothing about (W), (G),
(H4), or conductor coprimality.

## Exact arithmetic check

The checker verifies (4), (7)--(10), the Fibonacci index, the monotonicity
certificate, and the two width-case constants using `Fraction` only. It does
not re-prove the imported S1/S2 or L328 inequalities.

```sh
python3 evidence/depth_free/delta_bound_check.py \
  --output evidence/depth_free/output/delta_bound_output.json
```

Recorded output: `evidence/depth_free/output/delta_bound_output.json`;
transcript: `evidence/depth_free/output/delta_bound_run.log`.

Planted controls:

```sh
# Both must exit nonzero.
python3 evidence/depth_free/delta_bound_check.py \
  --mutation wrong_gamma --output /tmp/delta_wrong_gamma.json
python3 evidence/depth_free/delta_bound_check.py \
  --mutation j0_minus_one --output /tmp/delta_bad_j0.json
```
