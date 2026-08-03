# Survey 20.14 / angle 5 — Yu's p-adic Baker bounds, citable

Retrieval-only report; everything below is lead language (tier 0); no tier is asserted and
nothing is promoted. Every transcribed statement carries an access status:
**PRIMARY-OPENED** (I read the source text itself) or **UNVERIFIED-IMPORT** (primary text not
opened; statement witnessed through independently published transcriptions, named per print).
Citation honesty: no reference below is embellished; where witnesses disagree or OCR was
ambiguous, the discrepancy is stated.

Valuation conventions used throughout this report: `v_2` is the 2-adic valuation on `Q_2`
normalized `v_2(2) = 1`; all prints below use natural-log heights (absolute logarithmic Weil
height `h`); bits = nats / log 2. Each print's own normalization is restated in its section.

---

## 0. The exact target, and the frame the audits answer to

Target (as posed, restated for audit): `q = 2/3`, `z = 2 q^{d0}` (integer `d0 >= 1`), working
place `p = 2`, `|q|_2 = 1/2 < 1`;

```
Theta_q(z) = sum_{i>=0} q^{i(i-1)/2} z^i ,   term_i = 2^{D_i + i} * 3^{-D_i},
D_i = i*d0 + i(i-1)/2   (exactly linear-plus-triangular),
v_2(term_i) = V_i := D_i + i   (V_0 = 0, V_{i+1} - V_i = d0 + i + 1),
```

so the series converges in `Q_2`. Exclusion target: `nu = -(1 + Theta_q(2 q^{d0}))/2 not in
Z_{>=0}`. Since `v_2(term_1) = d0+1 >= 2`, `v_2(1+Theta) = 1` exactly, so `nu` is a 2-adic
unit; even candidates `M` (and `M = 0`) die at digit 0, and `nu = M` forces `v_2(M+1) = d0`
at the first stratum. Excluding nonnegative-integer values suffices (full irrationality is
stronger and also fine).

Frame arithmetic (author-recorded audit arithmetic, tier 0; used to grade every print below).
Fix `M in Z_{>=0}` and suppose `nu = M`, i.e. `Xi_M := 1 + 2M + Theta = 0` in `Q_2`. With
`T_N` the `N`-th truncation, define the integer

```
A_N := 3^{D_N} (1 + 2M + T_N) = (2M+2) 3^{D_N} + sum_{i=1}^{N} 2^{V_i} 3^{D_N - D_i}  in Z.
```

* All summands are positive: `A_N > 0` for every `N` — approximant nonvanishing is free.
* Hypothesis `Xi_M = 0` forces `v_2(A_N) = V_{N+1}` exactly, for every `N`.
* Archimedean size: `|A_N| <= (2M + 7) 3^{D_N}` (the real theta tail sums to `O(1)`).
* Trivial (product-formula) cap: `V_{N+1} <= D_N log_2 3 + log_2(2M+7)`. The ratio
  `V_{N+1} / (D_N log_2 3) -> 1/log_2 3 = 0.63093...` — exactly the naive-approximant
  boundary exponent in the pose. No contradiction: the truncation family runs at exponent
  0.63093 < 1, short of the product-formula bar by the factor `log_2 3`.
* Two-term pairing (the only reduction that puts the deficit into a Yu-shaped form):
  `A_N = 3^{c_N} A_{N-1} + 2^{V_N}` with `c_N = d0 + N - 1`. Under the hypothesis,
  `a_{N-1} := A_{N-1} / 2^{V_N}` is a positive odd integer and

  ```
  v_2( 3^{c_N} a_{N-1} + 1 ) = V_{N+1} - V_N = d0 + N + 1     ("the demand"),
  h(a_{N-1}) = log a_{N-1} = (log 3 - log 2) D_{N-1} - O(d0 + N + log(M+2))
             ~ 0.405465 * D_N    (forced two-sidedly, by positivity + the size bound).
  ```

  The cofactor height is FORCED quadratic in `N` (`D_N ~ N^2/2 + N d0`); the demand is
  linear in `N`. This single fact decides the applicability of every print below on the
  Theta side.

The consumed interface, as posed for this angle: the digit-forcing door's vacuity pricing
consumes an effective, citable cap of the corpus shape

```
v_2(3^a * m - 2^b * m')  <=  F(h(m), h(m')) * (log a)^{kappa},   kappa in {1, 2},
```

i.e. `o(a)` uniformly over a window of bounded cofactors `m, m'`, with explicit constants and
explicit height dependence so the window can be integrated. (I did not open the door's file;
the interface is as posed in the tasking.) Nontrivial normalization of the corpus shape: for
`b >= 1` and odd `m, m'` the difference is odd and `v_2 = 0`; the nontrivial stratum is
`v_2(3^a m - m')` with `m, m'` odd, equivalently `v_2((3^a m/m') - 1)` since `m'` is a
2-adic unit — precisely the group-form `alpha_1^{b_1} alpha_2^{b_2} - 1` with
`alpha_1 = 3, b_1 = a, alpha_2 = m/m', b_2 = 1`, both `alpha_i` 2-adic units.

Lens (L601 completion pair): word-side completion = the theta value `Theta_q` on the exactly
linear ray; realizer-side completion = `M in Z_{>=0}` through the cylinder identity
`x_r = P_r(M + S_r)`, `nu(w) = -S_infty`. The pinch a print must serve: bound 2-adic
approximability / exclude integrality of the series value, so the integer completion dies on
the stratum. Every audit below answers to this pose.

---

## 1. LOCATED PRINTS

### Print P1 — Yu 1989 (the first fully explicit p-adic Baker bound; PRIMARY-OPENED)

**Citation.** Kunrui Yu, *Linear forms in p-adic logarithms*, Acta Arithmetica **53** (1989),
107–186. DOI 10.4064/aa-53-2-107-186. Free CC-BY PDF from IMPAN
(`impan.pl/.../acta-arithmetica/all/53/2/106168/...`, downloaded and read; local copy
`/tmp/yusurvey/yu1989.pdf`). Status: **PRIMARY-OPENED** (pp. 107–121 read; Theorems 1, 2 and
the corollary transcribed from the journal text).

**Normalizations (exact).** `K = Q(alpha_1,...,alpha_n)`, degree `D` over `Q`; `p` a prime
ideal of `O_K` over the rational prime `p`; `e_p` = ramification index, `f_p` = residue class
degree, `Np = p^{f_p}`; `g_p = [1/2 + e_p/(p-1)]`, `G_p = Np^{g_p}(Np - 1)`. For `alpha in K`,
`ord_p alpha` = order to which `p` divides the fractional ideal `(alpha)`; `ord_p 0 = infty`.
On `C_p`, `ord_p` is the additive valuation with `ord_p p = 1`, and `ord_p beta = e_p ord_p
beta` for `beta in K_p`. `h(alpha)` = logarithmic absolute height. For `K = Q`, `p = 2`:
`D = 1`, `e_p = f_p = 1`, and `ord_p = ord_p = v_2`.

**Hypothesis package (exact).**
(0.1) `q` a rational prime with `q not| p (p^{f_p} - 1)`.
(0.2) `V_j >= max(h(alpha_j), f_p log p / D)` `(1 <= j <= n)`; `V_1 <= ... <= V_{n-1}`;
`V_{n-1}^+ = max(1, V_{n-1})`.
(0.3) `B_0 >= min_{b_j != 0} |b_j|`; `B_n >= |b_n|`; `B' >= max_{1<=j<n} |b_j|`;
`B >= max{|b_1|, ..., |b_n|, 2}`.
(0.4) `W >= max{ log(1 + (3 f_p log p / (8 n D)) (B_n/V_1 + B'/V_n)), log B_0,
f_p log p / D }` if `min_j ord_p b_j > 0`, and the same without the `log B_0` entry if
`min_j ord_p b_j = 0` (implied by `W >= max{log(1 + 3B/(4n)), log B_0, f_p log p / D}`
resp. without `log B_0`).
(0.5) `ord_p alpha_j = 0` `(1 <= j <= n)`  [p-adic units].
(0.6) `[K(alpha_1^{1/q}, ..., alpha_n^{1/q}) : K] = q^n`  [Kummer condition].
(0.7) `ord_p b_n <= ord_p b_j` `(1 <= j <= n-1)`.
(0.8) `alpha_1^{b_1} ... alpha_n^{b_n} != 1`.

**Theorem 1 (Yu 1989, exact).** Under (0.1)–(0.8),

```
ord_p(alpha_1^{b_1} ... alpha_n^{b_n} - 1)
  < C_1(p,n) a_1^n n^{n+5/2} q^{2n} (q-1) log^2(nq) (p^{f_p}-1)
    * ((2 + 1/(p-1))^n / (f_p log p)^{n+2})
    * D^{n+2} V_1 ... V_n (W/(6n) + log(4D)) (log(4 D V_{n-1}^+) + f_p log p/(8n)),
```

with `a_1 = (56/15) e` for `2 <= n <= 7`, `a_1 = (8/3) e` for `n >= 8`; `C_1(2,2) = 768523`,
`C_1(2,3) = 476217`, ..., `C_1(2, n>=8) = 2770008`; `C_1(3,2) = 167881`; for `p >= 5`,
`C_1(p,n) = C_1'(p,n) (2 + 1/(p-1))^2` with tabulated `C_1'`. Yu's remark:
`C_1(2,n) a_1^n <= 2770008 ((8/3) e)^n` for all `n >= 2`.

**Theorem 2 (Yu 1989, exact shape).** Under (0.5)–(0.8) with `W` per (0.9),
`ord_p(...) < C_2(p,n) a_2^n n^{n+7/2} q^{2n}(q-1) log^2(nq) e_p (p^{f_p}-1)
((2+1/(p-1))^n/(f_p log p)^{n+2}) D^{n+2} V_1...V_n (W/(6n) + log(4D))^2`;
`C_2(2,2) = 338071`; `a_2(2, n<=17) = (8/3) e`. Corollary of Theorem 2: hypothesis (0.7) may
be removed if (0.9) is replaced by (0.10) (`W >= max{log(1 + 4B/(5n)), log B_0,
f_p log p/D}` resp. without `log B_0`).

**Dictionary fact (Yu 1989, (1.1)–(1.2), exact).** For `beta_j in C_p` with
`ord_p(beta_j - 1) > 1/(p-1)` and integral `z_j`:
`ord_p(beta_1^{z_1} ... beta_m^{z_m} - 1) = ord_p(z_1 log beta_1 + ... + z_m log beta_m)`.
At `p = 2` the entry condition is `v_2(beta - 1) >= 2`, i.e. `beta ≡ 1 (mod 4)`; note
`3 ≡ 3 (mod 4)`, so the log-form dictionary needs squaring at `p = 2` — the group-form
bounds above need no such step and are the ones to cite.

**Applicability audit against the corpus shape (p = 2, K = Q, n = 2).** Hypotheses (0.5),
(0.8) hold after the standard normalization (odd cofactors are 2-adic units). (0.1) forces
`q = 3` (least prime not dividing `2 * (2^1 - 1) = 2`). (0.6) becomes
`[Q(alpha_1^{1/3}, alpha_2^{1/3}) : Q] = 9` — a genuine per-instance condition (fails e.g.
when a cofactor is a perfect cube times a power of 3). Assembled numeric prefactor at
`(p, n) = (2, 2)`: `C_1(2,2) a_1^2 2^{4.5} 3^4 * 2 * log^2 6 * (2^1-1) * 3^2 / (log 2)^4
≈ 3.63 * 10^13`, times `V_1 V_2 (W/12 + log 4)(log(4 V_1^+) + (log 2)/16)`, `W ~ log B`.
Verdict: covers the door's interface (cap `~ 10^13 * h(3) h(m/m') log a` = `o(a)`), but is
dominated for every purpose by P2/P3 below (smaller constants, no Kummer condition). Kept as
the historical anchor and as the only fully-opened PRIMARY in the family.

**Sign-site.** The inhomogeneity slot in this print is the `- 1` of the group form
`alpha_1^{b_1} ... alpha_n^{b_n} - 1` (equivalently: the form is homogeneous in the
logarithms; there is no `lambda_0` slot). See Section 3 for where the target's `+1` lands.

---

### Print P2 — Yu 2007 (the standard modern citation; primary paywalled, two agreeing published transcriptions)

**Citation.** Kunrui Yu, *p-adic logarithmic forms and group varieties III*, Forum
Mathematicum **19** (2007), no. 2, 187–280. DOI 10.1515/FORUM.2007.009. Primary text:
**UNVERIFIED-IMPORT** (De Gruyter paywall; fetch attempts returned 405/403). The Main
Theorem's content is witnessed here through two independent published/deposited
transcriptions, opened and read in full, which agree exactly where they overlap (see
cross-check below):

* **Witness W2a (PRIMARY-OPENED).** N. Palojärvi and L. Seppälä, *A p-adic lower bound for a
  linear form in logarithms*, Int. J. Number Theory **19** (2023), no. 2, 261–291, DOI
  10.1142/S1793042123500136; arXiv:2107.00971v2 (read in full). Their **Theorem A.2**
  states verbatim, citing [26] = Yu 2007:

  > Let `p` be a prime number and `m >= 2` an integer. Let `x_1/y_1, ..., x_m/y_m` be
  > non-zero rational numbers and `A_1, ..., A_m` real numbers such that
  > `A_i >= max{|x_i|, |y_i|, e}`, `1 <= i <= m`. Let `b_1, ..., b_m` be non-zero integers
  > such that `(x_1/y_1)^{b_1} ... (x_m/y_m)^{b_m} != 1`. Let `B` and `B_m` be real numbers
  > such that `B >= max{|b_1|, ..., |b_m|, 3}`, `B >= B_m >= |b_m|`. Suppose that
  > `v_p(b_m) <= v_p(b_i)` for all `1 <= i <= m`. Let `delta` be a real number with
  > `0 < delta <= 1/2`. Then
  >
  > ```
  > v_p( (x_1/y_1)^{b_1} ... (x_m/y_m)^{b_m} - 1 )
  >   < (16 e)^{2(m+1)} m^{3/2} (log 2m)^2 * (p / (log p)^2)
  >     * max{ (log A_1) ... (log A_m) (log T),  delta B / B_m },
  > where  T = (2 B_m / delta) * e^{(m+1)(6m+5)} p^{m+1} (log A_1) ... (log A_{m-1}).
  > ```
  >
  > (In the printed appendix the minimality condition reads `v_p(b_n)`; `n` is Yu's index
  > for the last term, `= m` here.) They add, quoting Yu [1989, Section 1.1]: the group form
  > equals the log form `v_p(b_1 log(x_1/y_1) + ... + b_m log(x_m/y_m))` whenever
  > `v_p(x_i/y_i - 1) > 1/(p-1)` for all `i`.

* **Witness W2b (OPENED; thesis).** Kwok Chi Chim, MPhil/doctoral thesis, TU Graz (diglib
  download id `5d4a778d7ca77`), Section 1.4.1, **Theorem 1.15 "(Yu [102] p. 190)"**, stated
  as "a consequence of the Main Theorem in Yu [102]" for algebraic numbers: `alpha_1, ...,
  alpha_n` `(n >= 2)` nonzero algebraic, `K` a number field containing them, `d = [K : Q]`,
  `p` over `p` with ramification `e_p <= d` and residue degree `f_p <= d`; `h_0` = absolute
  logarithmic Weil height; `h_j = max( h_0(alpha_j), 1/(16 e^2 d^2) )`;
  `B >= max{|b_1|, ..., |b_n|, 3}`; `b_j` rational integers not all zero; the power product
  `!= 1`. Then
  >
  > ```
  > ord_p( alpha_1^{b_1} ... alpha_n^{b_n} - 1 ) < n C(n,d,p) h_1 ... h_n log B,
  > C(n,d,p) = (16 e d)^{2(n+1)} n^{3/2} log(2nd) log(2d) e_p^n * p^{f_p} / (f_p log p)^2 .
  > ```
  >
  > (Transcription note: the thesis's display writes `Xi = alpha_1^{b_1}...alpha_n^{b_n} - 1`
  > and then `ord_p(Xi - 1)` — one `-1` is redundant; the reading consistent with W2a and
  > with the quantity Yu bounds is `ord_p(prod - 1)` as displayed above. Flagged, not
  > repaired silently. The height floor `1/(16 e^2 d^2)` was verified visually against the
  > thesis PDF page, not OCR.)

**Cross-check (done here, arithmetic only).** At `(n, d, p) = (2, 1, 2)` the two witnesses
coincide exactly: `n * log(2nd) * log(2d) = 2 log 4 log 2 = (log 4)^2 = m^{} (log 2m)^2`
and both prefactors evaluate to `1.5315 * 10^11`. Two independently sourced corollaries of
the same Main Theorem agreeing to all displayed digits is the strongest confirmation
available short of the paywalled primary.

**No Kummer condition, no p-parity condition.** Neither witness carries condition
(0.6)-type Kummer hypotheses or any `p > 2` restriction; De Gruyter's abstract (search
snippet) confirms the paper's point: it "removes the cost `n!/2^{n-1}` of the classical
Kummer descent." `p = 2` is admissible with `p^{f_p}/(f_p log p)^2 = 2/(log 2)^2 = 4.1627`.

**Instantiation at the corpus shape (`p = 2`, rationals, `m = 2`).**
`alpha_1 = 3, b_1 = a; alpha_2 = m/m' (odd, coprime), b_2 = 1` (so the minimality condition
`v_2(b_2) = 0 <= v_2(b_1)` holds with the last index = 2). W2a gives, with
`A_1 = max{3, e}, A_2 = max{|m|, |m'|, e}`, `B = max{a, 3}`, `B_2 = 1`, `delta = 1/2`:

```
v_2(3^a (m/m')^{±1} - 1) < 1.5315e11 * max{ (log A_1)(log A_2) log T, a/2 },
T = 4 e^{51} * 8 * log A_1 = 32 e^{51} log A_1,  log T ~ 55.6 + log log A_1.
```

For window-bounded cofactors this is `<= C_w log a` in the regime where the first entry of
the max dominates; the second entry `delta B / B_m = a/2` caps nothing by itself — one takes
`delta` small (`delta ~ (log A_1)(log A_2)(log T) B_m / B` down to the floor) or cites W2b's
plain-`log B` form: `v_2 <= 1.5315e11 * h_1 h_2 log B` with `h_1 = log 3`,
`h_2 = max(h(m/m'), 0.008458)`. Both meet the door's interface with `kappa = 1`.

**Verdict for the door.** COVERED (see Section 2 for the full checklist and the LTE escape
hatch). This is the citable statement the door's vacuity pricing was waiting on, in the
rational, `p = 2` case, with all constants explicit.

**Sign-site.** Same as P1: the only inhomogeneity slot is the group form's `- 1`; the
form of the logarithmic side is homogeneous (`lambda_0 = 0`).

---

### Print P3 — Bugeaud–Laurent 1996 (two p-adic logarithms; the small-constant workhorse at n = 2)

**Citation.** Y. Bugeaud and M. Laurent, *Minoration effective de la distance p-adique entre
puissances de nombres algébriques*, J. Number Theory **61** (1996), no. 2, 311–342. DOI
10.1006/jnth.1996.0152 (confirmed via Crossref). Primary text: **UNVERIFIED-IMPORT**
(Elsevier; not opened). Witnessed through two independent published transcriptions that
agree, plus one arXiv note documenting the internal Théorème 1:

* **Witness W3a (OPENED; thesis, checked visually).** Chim thesis, **Theorem 1.16
  "(Bugeaud and Laurent [33], Corollary 2)"**, with setup transcribed exactly: `p` prime;
  `Q_p`-bar carries `|x|_p = p^{-v_p(x)}`, `v_p` normalized `v_p(p) = 1`; `alpha_1, alpha_2`
  algebraic over `Q`, regarded in `Q_p`-bar; `K_v = Q_p(alpha_1, alpha_2)`; `e` = ramification
  index and `f` = residue degree of `K_v / Q_p`; `D = [Q(alpha_1, alpha_2) : Q] / f`.

  > **Corollaire 2.** Let `alpha_1, alpha_2` be multiplicatively independent with
  > `v_p(alpha_1) = v_p(alpha_2) = 0`. Let `A_1, A_2` be real with
  > `log A_i >= max{ h(alpha_i), (log p)/D }`, `i = 1, 2`. Let `b_1, b_2` be positive
  > integers, and
  > `H = max{ log( b_1/(D log A_2) + b_2/(D log A_1) ) + log log p + 0.4, 10 (log p)/D, 10 }`.
  > Then
  >
  > ```
  > v_p( alpha_1^{b_1} - alpha_2^{b_2} )
  >    <=  ( 24 p (p^f - 1) / ((p-1) (log p)^4) ) * D^4 * (log A_1)(log A_2) * H^2 .
  > ```

* **Witness W3b (PRIMARY-OPENED for the witness).** I. Pink and V. Ziegler, *Effective
  resolution of Diophantine equations of the form `u_n + u_m = w p_1^{z_1} ... p_s^{z_s}`*,
  Monatsh. Math. **185** (2018), 103–131, DOI 10.1007/s00605-017-1121-3; arXiv:1604.04720
  (read). Their **Theorem 2 "(BL Corollary 1)"**: same normalization (`nu_p(p) = 1`,
  `nu_p(delta) = ord_p(N_{L/Q_p}(delta))/d_L`), `b' := b_1/(D h'(alpha_2)) +
  b_2/(D h'(alpha_1))`, `h'(alpha_i) >= max{h(alpha_i), (log p)/D}`, and
  `nu_p(alpha_1^{b_1} alpha_2^{b_2} - 1) <= (24 p (p^f - 1) D^4 / ((p-1)(log p)^4)) * B^2
  h'(alpha_1) h'(alpha_2)` with `B := max{ log b' + log log p + 0.4, 10, 10 (log p)/D }`.
  They also record the p-adic-log dictionary `nu_p(log_p xi) = nu_p(xi - 1)` for
  `|xi - 1|_p < p^{-1/(p-1)}` (at `p = 2`: `xi ≡ 1 mod 4`).

* **Witness W3c (PRIMARY-OPENED for the witness).** T. Yamada, arXiv:math/0607072v3 (read;
  published as J. Number Theory 130 (2010) 1889–1897, DOI 10.1016/j.jnt.2010.02.018, per
  Crossref): documents that BL96's **Théorème 1** carries constants `gamma_j` and the entry
  condition `log A_i >= (log p)/D`, that this floor "renders the estimate trivial" for
  Fermat-quotient-type applications, and proves the variant
  `v_p(x^{p-1} - 1) <= floor( 283 (p-1) (log y / log p)(log xy / log p) ) + 4` — a
  fixed-exponent two-log bound with no `log B` factor. (Not needed for the door; recorded
  because it is the only opened source describing BL96's internal Théorème 1/Lemme 10-13
  structure: parameters `K, L, R_1, R_2, S_1, S_2`, the amplification condition
  `K(L-1) log p > 3 log N + (K-1) log b + L((R-1) log alpha_1 + (S-1) log alpha_2)`, output
  `v_p(Lambda) <= KL - 1`.)

**Consistency.** W3a and W3b give the identical constant
`24 p (p^f - 1) D^4 / ((p-1)(log p)^4)` with identical floors; they are Corollaries 2 and 1
respectively of the same paper (forms `alpha_1^{b_1} - alpha_2^{b_2}` vs
`alpha_1^{b_1} alpha_2^{b_2} - 1`).

**Instantiation at the corpus shape (`p = 2`, rationals: `f = 1`, `D = 1`).** Constant
`= 48/(log 2)^4 = 207.94`; `log log 2 + 0.4 = +0.0335`; so

```
v_2(alpha_1^{b_1} alpha_2^{b_2} - 1) <= 207.95 * h'(alpha_1) h'(alpha_2) * H^2,
h'(alpha_i) >= max{h(alpha_i), log 2},   H = max{ log b' + 0.0335, 10 },
```

with `b_1, b_2 > 0`, `alpha_i` odd rationals, multiplicatively independent. For the door's
shape (`alpha_1 = 3, b_1 = a; alpha_2 = odd cofactor ratio, b_2 = 1`): cap
`~ 208 * log 3 * h(m/m') * max{10, log a - log h(m/m')}^2` — `kappa = 2` (quadratic in
`log a`), constants tiny. Conditions to check per instance: multiplicative independence
(else the LTE escape hatch of Section 2), positivity of `b_i` (arrange the form's side),
unit condition (odd cofactors).

**Verdict for the door.** COVERED, with the smallest constants in the family; pay `(log)^2`
in the exponent variable versus P2's `(log)^1`. Both are `o(a)`: either consumes the
interface.

**Sign-site.** As P1/P2: the `- 1` (or the two-power difference) is the only inhomogeneity
slot; no `lambda_0`.

---

### Print P4 — Yu 2013 (the sharpest p-dependence; primary paywalled, three consistent witnesses)

**Citation.** Kunrui Yu, *p-adic logarithmic forms and a problem of Erdős*, Acta Mathematica
**211** (2013), no. 2, 315–382. DOI 10.1007/s11511-013-0106-x. Zbl 1362.11071. Primary text:
**UNVERIFIED-IMPORT** (Springer/Euclid/IntlPress all paywalled to this session). Witnesses,
all opened:

* **W4a (zbMATH review, Peter Bundschuh; retrieved via api.zbmath.org).** The paper's three
  refinements over Yu 2007: (1) removal of the Vahlen–Capelli device from the p-adic theory
  of logarithmic forms of length `l`, avoiding a quadratic extension of the ground field for
  `p > 2` and gaining the factor `2^l` in applications (used essentially by Stewart, Acta
  Math 211 (2013) 291–314, Zbl 1362.11070); (2) improved dependence on `p`: reduction from
  `p^2` to `p` when `[Q(alpha/beta) : Q] = 2` and `p (> 2)` is inert in it; (3) improved
  numerical constants.
* **W4b (PRIMARY-OPENED witness).** Yu. Bilu, S. Gun, H. Hong, *Uniform explicit Stewart
  theorem on prime factors of linear recurrences*, Acta Arith. **206** (2022), 223–243, DOI
  10.4064/aa211116-13-11; arXiv:2108.09857 (read). Their **Theorem 3.1**, presented as a
  simplification (via Stewart 2013, Lemma 3.1) of the Main Theorem of Yu 2013, stated for
  `K` of degree `d`, `p | p` with `p >= 5`, `zeta` a primitive `2^u`-th root of unity in `K`
  (`u` maximal), `alpha_1, ..., alpha_k` multiplicatively independent p-adic units:
  with
  `delta <= [F_p^x : <zeta-bar, alpha_1-bar, ..., alpha_k-bar>]` if
  `[K(alpha_1^{1/2}, ..., alpha_k^{1/2}) : K] = 2^k`, else `delta <= 1`, and
  `Omega = max{ (Np/delta) (k / log Np)^k, e^k log Np }`, `B = max |b_i|`:
  >
  > ```
  > nu_p( alpha_1^{b_1} ... alpha_k^{b_k} - 1 )
  >   <= 10^5 d^{k+2} (log* d)^3 * 30^k k^{5/2} (log* k) h(alpha_1) ... h(alpha_k)
  >      * Omega * log* B .
  > ```
  >
  > Height normalization written out: `h(alpha) = (1/d)( sum_sigma -log^- |alpha^sigma| +
  > sum_p max{0, nu_p(alpha)} log Np )`.
* **W4c (PRIMARY-OPENED witness).** H. Hong, *On big primitive divisors of Fibonacci
  numbers*, arXiv:2312.04354 (read). Section 3 "The Theorem of Yu": an adaptation of a
  special case of the Main Theorem of Yu 2013 for real quadratic `K` (`d = 2`), norm-1
  multiplicatively independent p-adic units, Kummer condition
  `[K(sqrt(alpha_1), ..., sqrt(alpha_k)) : K] = 2^k`, `p >= e^{3k} k^3`:
  `nu_p(prod - 1) <= C_0 max{log B, (k+1) f_p log p} h(alpha_1) ... h(alpha_k)` with
  `C_0 = 3588.1 * (14k)^k (k+1)^{k+1} / k! * p / (f_p log p)^{k+1}`. The proof paragraph
  documents Yu 2013's internal objects: `omega(d)` (eq. (1.15); `= 1/(2 (log 6)^3)` at
  `d = 2`), `q^u` (between eqs. (1.3) and (1.4); `= 2` there), parameters
  `a^{(1)}, c^{(1)} = 1794, a_0^{(1)} = 2 + log 7, a_1^{(1)} = 4.71, a_2^{(1)} = 4.71 + log 2`
  (Section 1.3), `delta` (eq. (1.8), tied to the Kummer condition), `C_1` (eq. (1.9)),
  `h^{(1)}` (eq. (1.13)) containing
  `max{ log(B°/(2 (log 6)^3)), log B', (k+1)(k' + log k'), (k+1) f_p log p }` with
  `B' = max_j | b_n/h(alpha_j) + b_j/h(alpha_n) |`, `B° = min_j |b_j|`.

**Applicability audit at the target place `p = 2`.** The clean Stewart-lane simplifications
(W4b, W4c) are stated for `p >= 5` (resp. `p >= e^{3k} k^3`); the Vahlen–Capelli and
inert-quadratic refinements (W4a) explicitly concern `p > 2`. Yu 2013's Main Theorem itself
covers `p = 2` (it subsumes Yu 2007), but no opened witness states its `p = 2` form; for the
corpus place the citable instruments therefore remain P2/P3 (and P1). P4's improvements buy
nothing extra at `p = 2` for the door's interface: its gains are in the `p`-aspect
(`Np/delta`-type dependence, `2^l` Kummer gain for `p > 2`), which is immaterial at fixed
`p = 2`. Verdict: located and documented, NOT the instrument for this door; primary retrieval
of its `p = 2` Main Theorem remains an open debt if anyone later needs Yu-2013-strength
constants at `p = 2`.

---

### Print P5 — Palojärvi–Seppälä 2023 (adjacent print: inhomogeneous p-adic lower bounds with best-possible exponent; NOT a Yu bound)

**Citation.** Neea Palojärvi and Louna Seppälä, *A p-adic lower bound for a linear form in
logarithms*, Int. J. Number Theory **19** (2023), no. 2, 261–291, DOI
10.1142/S1793042123500136; arXiv:2107.00971v2. Status: **PRIMARY-OPENED** (arXiv v2 read in
full). Method: Padé approximations of the second kind + product formula (a two-form
construction, hence NOT walled by the cut_criterion fence; reported against its terms in
Section 3).

**Statement shape (exact, from Section 2).** Boldface `log` = p-adic logarithm,
`log(1+t) = sum (-1)^n t^{n+1}/(n+1)`, convergent for `|t|_p < 1`; plain `log` = real
natural log. For rational `alpha_1, ..., alpha_m` and integers `lambda_0, lambda_1, ...,
lambda_m` (some `lambda_i != 0`, `alpha_i` pairwise distinct and nonzero):

```
Lambda_p := lambda_0 + lambda_1 log(1 + alpha_1) + ... + lambda_m log(1 + alpha_m),
M := max |alpha_i|_infty,  alpha := max |alpha_i|_p < 1,  H := max |lambda_i|,
Q := a positive integer with Q alpha_i in Z for all i,
f(m, M, Q, alpha) := 2^{-1} 3^{-m} e^{-1.03883 m} Q^{-m} M^{-m} alpha^{-m-1}.
```

**Theorem 2.1** (case `M > 1`; hypotheses `f(m,M,Q,alpha) > 1` and an explicit inequality
(5) relating `e^{R_1} H` and `-log f`): `|Lambda_p|_p > c_1(m,M,Q,alpha) *
H^{-omega_1(m,M,Q,alpha,H)}`, with `R_1, c_1, omega_1` fully explicit (eqs. (3)); as
`H -> infty`, `omega_1 -> ((m+1) log alpha / log f - 1)(1 + o(1)) + 1`. **Corollary 2.3**:
under `(m+1) log alpha / log f >= -m - 1 - eps/3` and an explicit `H`-floor,
`|Lambda_p|_p > H^{-m-1-eps}` — the best possible exponent (`-m-1-eps`). **Theorem 2.8 /
2.10** (case `M < 1`): same conclusion with constants `c_2, omega_2` and `R_2`. Example 9.2
(`p >= 149`, `m = 2`) gives fully numeric instances.

**Why it is in this report.** (a) It is the only located p-adic lower-bound print with an
EXPLICIT inhomogeneous slot `lambda_0` — the structural analogue of the target's `+1`
telescope constant. (b) Appendix A.2 is witness W2a for Yu 2007. (c) Appendix A.1 transcribes
Väänänen–Xu (Acta Arith. 50 (1988), 251–263, Corollary 2), the G-function p-adic linear-form
print — the nearest print-family on the function side.

**Applicability audit against the target.** Fails on the function class: `Theta_q` is a
q-series (Tschakaloff type, `Theta_q(z) = T_Q(z)` with `Q = q^{-1} = 3/2` in the classical
normalization), not a value of `log(1 + alpha_i)` and not a `Q`-G-function; no finite
`Lambda_p` of P5's shape equals `1 + 2M + Theta`. The convergence hypothesis structure
(`alpha = max |alpha_i|_p < 1`) is the analogue of `|q|_2 = 1/2 < 1` — met in spirit — but
the print's Padé machinery is built for the logarithm's linear functional equation, not the
q-difference equation `Theta(qz)`-vs-`Theta(z)` that governs the target ray. Verdict: does
not consume the target; it is the existence proof that best-possible-exponent inhomogeneous
p-adic lower bounds are achievable by two-form Padé at rational points — the exact
technology profile the q-difference lane (other angles; AMV debt D2/D3) would need on the
theta side.

---

## 2. The door's vacuity pricing: coverage verdict (two-monomial stratum)

What the pricing consumes (as posed): an effective cap `v_2(3^a m - 2^b m') = o(a)` with
explicit constants and height dependence over a bounded-cofactor window. Located coverage:

* **P2 (Yu 2007 via W2a/W2b), `kappa = 1`:** `v_2(3^a (m/m')^{±1} - 1) <
  1.5315e11 * max(h(m/m'), 0.008458) * log 3 * log max(a,3)` (W2b form), rationals, `p = 2`,
  no Kummer condition, no independence condition beyond `prod != 1`.
* **P3 (BL96 via W3a/W3b), `kappa = 2`, small constants:** `<= 207.95 * h'(3) h'(m/m') *
  max{log b' + 0.0335, 10}^2` under multiplicative independence, positivity of `b_i`, unit
  condition.
* **Degenerate escape hatch (multiplicative dependence, `m/m' = ±3^t`):** classical 2-adic
  lifting-the-exponent identities close the ray exactly:
  `v_2(3^s - 1) = 1` (`s` odd), `= 2 + v_2(s)` (`s` even); `v_2(3^s + 1) = 2` (`s` odd),
  `= 1` (`s` even) — a cap `O(log s)`, stronger than either print. (Elementary; stated for
  completeness of the coverage claim, not as a located print.)

**Verdict: the interface is COVERED, citable, with two independent print routes and an
elementary escape hatch for the degenerate ray.** The remaining weld work (matching the
door's actual window parameters, sign arrangements, and `B`-floors against the hypothesis
lists above) is captain-side and not performed here. Until that weld, the pricing remains
UNVERIFIED-IMPORT in the corpus's sense — but the import now has exact named statements to
verify against, which is what this angle was tasked to land.

Strength-bar check on this stratum: the demand side of any vacuity use is linear in `a`
(`theta * a` bits); the located caps are `O(log a)` resp. `O((log a)^2)` — approximation
exponent 0 (polylog) against the exponent-1 product-formula bar, i.e. far beyond the
`1/log_2 3 = 0.63093` bar. On this stratum the lane over-delivers.

---

## 3. Applicability against the Theta-target itself (the pinch)

**Direct application: structurally impossible.** Every Yu/BL print bounds
`v_p(alpha_1^{b_1} ... alpha_n^{b_n} - 1)` for a FIXED number `n` of algebraic monomials,
with constants growing at least like `(16 e d)^{2(n+1)} n^{3/2}` (P2), `30^n` (W4b), or
`n^{n+5/2} C(p,n)` (P1). `Theta` is an infinite sum of monomials `2^{V_i} 3^{-D_i}`; no
finite power product equals `1 + 2M + Theta`. Truncating at depth `N` produces an
`(N+2)`-term S-unit sum, which is not a group form `prod - 1`; Yu-type prints do not price
multi-term sums (that is S-unit-equation / subspace territory — a different, ineffective
print family, and fence (3) names S-unit finiteness as admissible injected content for some
other lead).

**The forced two-monomial reduction and its priced failure.** The only way to hand the
deficit to a Yu print is the pairing of Section 0: under `nu = M`, for every `N`,

```
v_2( 3^{c_N} a_{N-1} + 1 ) = d0 + N + 1    (demand),   c_N = d0 + N - 1,
```

a genuine two-monomial form (`alpha_1 = 3, b_1 = c_N; alpha_2 = -a_{N-1}, b_2 = 1`; both
2-adic units; independence fails only if `a_{N-1}` is a power of 3, which the LTE hatch
covers). Now grade the caps against the demand:

* P3 cap: `207.95 * h'(3) * h'(a_{N-1}) * H^2 >= 207.95 * log 3 * 0.405 D_{N-1} * 100
  ~ 9.26e3 * D_{N-1}` — versus demand `d0 + N + 1 ~ sqrt(2 D_N)`. Cap/demand
  `~ 9.3e3 * sqrt(D_N/2) -> infty`.
* P2 cap: `1.53e11 * log 3 * 0.405 D_{N-1} * log c_N` — worse.
* Both regimes of `d0` (either `N << d0` or `N >> d0`) give cap >> demand for all
  `N >= 1`; there is no window, early or late, where the print bites.

The failure driver is not the constants: even a conjecturally optimal two-log cap
`c_0 * h(3) h(a) log c_N` with `c_0 = 1` sits at `~ 0.45 * D_N log N` versus demand
`~ sqrt(2 D_N)`. The driver is the FORCED cofactor height `h(a_{N-1}) ~ 0.405465 * D_N`
(nats), pinned two-sidedly by positivity of `A_{N-1}` and the size bound — no
constant-improvement, and no "global cofactor law", can lower it ON THIS APPROXIMANT
FAMILY. Fence (3) grading: the natural bridge obligation for this lane ("prove
`h(a_N) = o(N / log N)` on the hypothesis stratum") is a named admissible content class
(global cofactor law), and it is REFUTED for truncation approximants by the positivity
computation above. Any future lead claiming a cofactor law on truncations is dead on
arrival; a lead must first change the approximant family.

**What WOULD consume these prints (the priced bridge, stated exactly).** For each
`(d0, M)`, an infinite family of rational approximants `P_N / Q_N -> 1 + 2M + Theta`
(2-adically), NOT the truncations, such that after clearing denominators and extracting the
common 2-power the deficit is a two-monomial form `3^{x_N} u_N ± 2^{y_N} w_N` with
(a) forced valuation `>= demand_N` under the hypothesis, (b) cofactor heights
`h(u_N), h(w_N) = o( demand_N / log demand_N )`, (c) nonvanishing. Then P2/P3 finish
immediately and effectively (finite check per `(d0, M)` beyond an explicit `N_0`). Two
honest riders: (i) if the family achieves gap-exponent `> 1` against height, the product
formula alone finishes and Yu adds nothing — the Yu lane's marginal value is exactly the
strata with bounded cofactors and unbounded exponents; (ii) the construction of such a
family is the two-form Padé / q-difference lane (fence (2): not walled), i.e. the AMV /
Tschakaloff-measure territory, not this angle. The needed object there, in this angle's
vocabulary, is a p-adic INTEGRALITY/IRRATIONALITY MEASURE for `Theta_q(2 q^{d0})`: a cap
`v_2(1 + 2M + Theta) <= G(log(M+2))` for all `M in Z_{>=0}` — which is precisely a bound on
how long `nu`'s 2-adic digits can agree with a terminating expansion. No Yu-type print
supplies measures for series values; P5 supplies them for logarithm values only.

**qdifference_window_correction fence terms, reported explicitly.**
(a) *Ladder-exactness:* the located prints carry NO ladder hypothesis at all — they price a
single monomial form at one exponent vector; the exactly-linear ray (`D_i` exactly
linear-plus-triangular) enters only through my reduction (it fixes `V_i = D_i + i`, the
demand `d0 + N + 1`, and the forced cofactor sizes). So the fence term is met vacuously by
the prints and is load-bearing only in the audit arithmetic, which uses exactness, not
approximate linearity. Nothing here weakens if the ray is perturbed; nothing exploits
exactness either.
(b) *Absent-+1 site:* answered next.

**Sign-site (the standing objection, answered print-by-print).** In every located Yu/BL
print the unique inhomogeneity site is the `- 1` of the group form `prod alpha^b - 1`
(the log-side form is homogeneous; P5 is the lone print with an explicit `lambda_0`). Where
does the target's `+1` (the telescope constant, the leading `1 +` of `1 + Theta`) enter
these prints' arithmetic? Under the forced reduction it is welded — together with `2M` and
all earlier ladder terms — into the odd cofactor `a_{N-1} = ((2M+2) 3^{D_{N-1}} + ...) /
2^{V_N}`; the prints see it ONLY through the height `h(a_{N-1})`, never as a valuation
site. The identification is exact and it is exactly the obstruction: the inhomogeneity
lands in the height slot, and the height slot is what blows up. The q-factorial carriers
`3^i - 2^i` never appear in this lane at all — the valuation sites on the ray are the pure
2-powers `2^{V_i}` and the group form's `- 1`; consistent with the carriers being 2-adic
units, no `v_2(x + 1)` site ever forms on them. So: the prints are not pre-killed for an
unanswerable sign-site — the site is located (group-form `- 1`; cofactor height slot), and
locating it is what proves the direct route dead.

**H2-overlap flag discipline.** The kill target's horn is depths TENDING to infinity. All
negative verdicts above are uniform in `(d0, M, N)` — no weakening, no flag needed for
them. Conversely, the only positive residue this lane yields at finite range — per-`M`
digit checks (e.g. `v_2(M+1) = d0` at `N = 0`; `u = 1`, i.e. `M = 2^{d0} - 1`, killed at
`N = 1` by the LTE identity `v_2(3^{d0} + 1) = 2` or `1 < d0 + 2` for every `d0 >= 1`) —
is per-site, bounded-depth material: any lead built from it MUST carry an explicit
H2-overlap flag, since per-site exclusion at bounded `d0` does not meet the horn. Recorded
here so the flag travels with the lead.

**break_ledger_rate check on this report's own leads.** The only lead-shaped outputs here
are (i) the door coverage (Section 2; injected content = the located effective caps
themselves — Diophantine, global over the window, not per-hop accounting), and (ii) the
priced bridge above (whose open half is an approximant construction, i.e. arithmetic
content, not an `(E, Δlog₂ m)` cost law). No per-hop functional is proposed. Fences (4),
(5), (6), (7), (9), (10): not touched by any sentence of this report; the tracking, Sturmian,
automatic-slice, and fenced-row territories are not entered; no small-V firing hunt was
performed; the corrected tail law was not needed (no designed-chain content here).

---

## 4. ABSENCE statement (the series-value gap, documented)

**No Baker-method p-adic print — Yu's series (1989–2013), Bugeaud–Laurent 1996, or any
located descendant — states a bound on, or exclusion of, values of `Theta_q` /
Tschakaloff-type series at rational points.** The Baker/Yu hypothesis class is: finitely
many algebraic numbers, integer exponents, one group-form `- 1`; constants super-exponential
in the number of terms. The exact gaps to the target, per nearest print:

* **Nearest by place and shape (P2/P3):** hypothesis gap = "fixed finite `n`" + "cofactor
  heights enter linearly in the cap". The target needs unbounded `N` with cofactor heights
  forced `~ 0.405 D_N`; the caps then exceed the forced valuation `d0 + N + 1` by the factor
  `~ 9.3e3 sqrt(D_N)` (P3) at every stratum. Gap is structural, not numerical.
* **Nearest by inhomogeneity (P5):** has the `lambda_0` slot and best-possible exponent
  `m + 1 + eps`, but for LOGARITHM values only; `Theta_q` satisfies a q-difference equation,
  not the logarithm's differential/functional equation; no reduction of `1 + 2M + Theta` to
  `lambda_0 + sum lambda_i log(1 + alpha_i)` exists.
* **Nearest by function class (Väänänen–Xu, Acta Arith. 50 (1988) 251–263, Corollary 2, as
  transcribed in P5 Appendix A.1 — witness opened, primary not):** p-adic linear forms in
  values of `Q`-G-functions at rational points near 0, exponent `m + 1 + eps`, needing the
  differential system's denominators. Gap: `Theta_q` is not a G-function (its Taylor
  coefficients `q^{i(i-1)/2}` decay/grow super-geometrically; it satisfies a q-difference,
  not a Fuchsian differential, equation). The print family that DOES address Tschakaloff
  values p-adically is the q-series/Padé lane (Amou–Matala-aho–Väänänen line and
  Bundschuh–Väänänen-type p-adic results) — that is the adjacent angle's territory; its
  primary-source debts D2/D3 are unretired and are NOT retired by anything in this report;
  this angle's verdict (the Yu lane cannot substitute for it) sharpens that debt rather than
  discharging it.

Honest summary of the absence: for the exclusion `nu not in Z_{>=0}` the Yu lane supplies a
finisher, never an opener. The opener (an approximant family with sub-forced cofactor
heights, equivalently a 2-adic integrality measure for the theta value) is absent from the
entire located Baker-method literature, and the truncation route to it is refuted by
positivity (Section 3). An honestly documented absence outranks a plausible unverified
reference: no reference claiming such a measure was found, and none is cited.

---

## 5. Access log and UNVERIFIED-IMPORT ledger

Opened and read (primary or witness text): Yu 1989 (IMPAN CC-BY PDF; `/tmp/yusurvey/yu1989.pdf`);
Palojärvi–Seppälä arXiv:2107.00971v2 (all 30 pp., incl. Appendices A.1–A.2);
Yamada arXiv:math/0607072v3; Pink–Ziegler arXiv:1604.04720; Bilu–Gun–Hong arXiv:2108.09857;
Hong arXiv:2312.04354; Chim thesis PDF (TU Graz diglib, pp. 11–12 read visually to resolve
OCR); zbMATH review Zbl 1362.11071 via api.zbmath.org; Crossref records for DOIs
10.1006/jnth.1996.0152, 10.1142/S1793042123500136, 10.1007/s00605-017-1121-3,
10.4064/aa211116-13-11.

UNVERIFIED-IMPORT (primary texts not opened; all statements above attributed to them are
carried only through the named opened witnesses): Yu, Forum Math. 19 (2007) 187–280
(De Gruyter 405/403); Yu, Acta Math. 211 (2013) 315–382 (Springer/Euclid/IntlPress
paywalls, scispace 403); Bugeaud–Laurent, J. Number Theory 61 (1996) 311–342 (Elsevier);
Stewart, Acta Math. 211 (2013) 291–314 (Lemma 3.1 cited via W4b); Győry–Yu, Acta Arith. 123
(2006) 9–41 (mentioned only); Evertse–Győry, *Unit Equations in Diophantine Number Theory*,
CUP 2015 (mentioned only; dokumen.pub mirror was down); Väänänen–Xu, Acta Arith. 50 (1988)
251–263 (via P5 Appendix A.1); Yu, Compositio Math. 74 (1990) 15–113 and 91 (1994) 241–276
(open at Numdam, `CM_1990__74_1_15_0` / `CM_1994__91_3_241_0`, located but not read —
superseded by P2 for every use here); Yu, J. reine angew. Math. 502 (1998) 29–92 and Acta
Arith. 89 (1999) 337–378 (not opened; superseded by P2).

Strongest residue for the campaign, in one paragraph: the door's two-monomial vacuity
pricing now has exact citable statements (P2 rational form with all constants; P3 with
constant 207.95 at `p = 2`; LTE hatch for the dependent ray) — the UNVERIFIED-IMPORT can be
welded against named hypotheses. Against the theta exclusion itself the whole Baker–Yu lane
is cap-side only: the truncation approximants run at the naive boundary exponent
`1/log_2 3 = 0.63093`, the pairing reduction's cofactor heights are FORCED to
`(log 3 - log 2) D_N` by positivity, and every located cap then exceeds the forced demand
`d0 + N + 1` at every stratum uniformly in `(d0, M)` — so the pinch must be closed on the
approximant side (two-form Padé / q-difference lane, AMV debt D2/D3), with the Yu prints
waiting as effective finishers on any bounded-cofactor reduction that lane produces.
