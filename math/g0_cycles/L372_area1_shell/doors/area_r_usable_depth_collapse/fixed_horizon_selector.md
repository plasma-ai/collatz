---
name: g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/fixed_horizon_selector
title: The renewal selector at adjacent, two-step, and fixed horizon
desc: |
  Candidate proofs (tier 0), one dossier: (adjacent, m = 2) for every
  j >= 28 with a_{j-1} >= 3 the depth r = j−2 satisfies (W) and (G)
  regardless of a_j, and with a_j in {1,2,3} the whole repaired package
  fires including gcd(D_{j-2}, D_j) = 1; (two-step, m = 3) for every
  j >= 36 with a_{j-2} >= 3 and a_{j-1}, a_j in {1,2} the depth
  r = j−3 supplies the full repaired selector; (fixed horizon, any
  m >= 2) effective k_m <= 4m+10 and J_m <= 7m+15 such that for
  j >= J_m a digit a_{j-m+1} >= 3 makes r = j−m satisfy (W), (G) and
  the repaired valuation conclusion, with conductor coprimality under
  the explicit tail-continuant gcd test. No fixed length of low digits
  obstructs the selector; no bound on actual run lengths is proved,
  and the tail-gcd condition is not automatic (41 of 62 short {1,2}
  tails pass). Checkers: evidence/depth_free/adjacent_selector_check.py,
  two_step_selector_check.py, fixed_horizon_selector_check.py.
tags: []
sources: []
created: 2026-07-30T17:33:52Z
updated: 2026-07-30T17:33:52Z
---

# The renewal selector at adjacent, two-step, and fixed horizon

**Standing: tier 0; one independent fresh-context adversarial verification
cycle survived** — the pooled DE-docket verification returned
**refutation-failed** for the page's three conditional selector
implications (m = 2 and m = 3 closures and the fixed-m k_m/J_m bounds,
confirmed by disjoint exact reproduction; the verdict report lives with
the verifying steward's records). Candidate proof awaiting
adversarial audit. Consumes L328 at its live tier and the (S1)/(S2)/L618/
selector package at their tier-0 candidate standing. This page carries the
adjacent, two-step, and fixed-horizon results as one dossier: they share
their method and their constants specialise into one another.

## Statements

- **Adjacent (m = 2).** For every j >= 28 with a_{j-1} >= 3, r = j−2 satisfies
  (W) and (G) regardless of a_j; with a_j in {1,2,3} the whole repaired package
  fires, including gcd(D_{j-2}, D_j) = 1. Endpoint margin 699092/125 > 0.
- **Two-step (m = 3).** For every j >= 36 with a_{j-2} >= 3 and a_{j-1}, a_j in
  {1,2}, the depth r = j−3 satisfies (W), (G), the repaired valuation
  conclusion, and gcd(D_r, D_j) = 1. Endpoint margin 1382635079/1250 > 0.
- **Fixed horizon (any m >= 2).** With T_m = gamma^(m-1) + gamma^m − 1,
  B_m = gamma T_m, C_m = 1 + 4(m−2) + 9(S_{m-1}+S_m) + 12 T_m, there are
  effective k_m <= 4m+10 and J_m <= 7m+15 such that for j >= J_m a digit
  a_{j-m+1} >= 3 makes r = j−m satisfy (W), (G) and the repaired valuation
  conclusion; conductor coprimality follows whenever
  gcd(2^d − 1, 3^d − 1) = 1 for d = K(a_{r+2}, ..., a_j).

**Therefore no *fixed* length of low continued-fraction digits obstructs the
selector.** What is not proved: any bound on the actual run lengths. See
`selector_l328_obstruction.md` for why that gap cannot be closed from L328
plus finite data.

## Verified constants (CONVERGE 2.9, exact Fractions, independent)

    gamma(1+gamma) - 1              = 18919/100
    x gamma                         = 2516227/1000
    adjacent constant               = 120449/50
    adjacent endpoint margin        = 699092/125
    gamma^2 + gamma^3 - 1           = 2528527/1000
    two-step log coefficient        = 336294091/10000
    two-step constant               = 16098367/500
    two-step endpoint margin        = 1382635079/1250
    F_27 = 196418,  F_34 = 5702887,  F_28 = 317811

and the fixed-horizon machinery specialises exactly: T(2), B(2), C(2) reproduce
the adjacent constants and T(3), B(3), C(3) the two-step constants. The
envelopes hold for every m from 2 to 200; (m, k_m, J_m) = (2,18,29), (3,22,36),
(4,26,43), (5,30,49), (6,34,56), (7,38,63), (8,42,70).

**Note.** The fixed-horizon J_2 = 29 is one larger than the adjacent
dossier's j_0 = 28. This is not an inconsistency — the adjacent proof
evaluates its monotone endpoint at F_27 = 196418 while the uniform route must
clear 2^18 = 262144, and F_27 < 2^18 < F_28. Both stand; the adjacent bound is
the sharper specialisation.

## Honesty fences

- **The tail-gcd condition is not automatic.** Of the 62 tails of length <= 5
  over digits {1,2}, only **41** satisfy gcd(2^d−1, 3^d−1) = 1; witnesses of
  failure include (1,2,1) with d = 4 and gcd 5, (2,2,2) with d = 12 and gcd 455,
  and (1,2,1,2) with d = 11 and gcd 23. Independently reproduced. So DE(c) is
  open beyond m = 2, and failure of the sufficient condition is **not** a proof
  that the conductors share a factor — the divisor law only bounds
  gcd(D_r, D_j) above.
- **No universal gcd claim** (bar 5). The coprimality is per-determinant.
- These are digit-pattern theorems, not all-level renewal theorems, and they do
  not prove the digit patterns occur infinitely often.
- At a_j = 1 the adjacent case consumes the **repaired** low-slice branch, not
  the printed (H4).

## Runnable checks

    python3 evidence/depth_free/adjacent_selector_check.py    --output /tmp/a.json
    python3 evidence/depth_free/two_step_selector_check.py    --output /tmp/b.json
    python3 evidence/depth_free/fixed_horizon_selector_check.py --output /tmp/c.json

Controls that must exit nonzero: j0_minus_one and wrong_gcd_digit (adjacent);
j0_minus_one and bad_tail (two-step); wrong_series and undercut_k (horizon).

## An adjacent-depth selector special case

**Ladder label:** candidate proof awaiting adversarial audit.

### Result

Assume the candidate selector theorem and its S1/S2 package at their recorded
author-standing, and consume L328 at its live tier.  For every \(j\ge28\)
with \(a_{j-1}\ge3\), the adjacent depth \(r=j-2\) satisfies (W) and
(G), regardless of \(a_j\).  The repaired valuation corollary in
`h4_level_free.md` supplies nonvanishing for every \(a_j\): the
original H4 predicate holds when \(a_j\ge2\), while its low-slice parity
replacement handles \(a_j=1\).
If, in addition,
\[
\gcd(2^{a_j}-1,3^{a_j}-1)=1,                   \tag{0}
\]
then \(\gcd(D_{j-2},D_j)=1\), so the whole selector package holds.
In particular, whenever
\[
a_{j-1}\ge3,\qquad a_j\in\{1,2,3\},             \tag{1}
\]
condition (0) holds automatically, and the same depth satisfies
\[
\gcd(D_{j-2},D_j)=1.                            \tag{2}
\]
Consequently that depth supplies the complete selector package, including
the sign-bearing transfer and conductor selection, at every level with the
digit pattern (1).  In particular, the \(a_j\in\{1,2\}\) subfamily lies
in Cond\(_3\)'s first failing branch and is genuinely part of DE's
uncovered terrain.

This is a digit-pattern special case, not an all-level renewal theorem.  It
does not prove that (1) occurs infinitely often.

### Proof

Put
\[
r=j-2,\qquad
n=p_{j-1}-3p_{j-2},\qquad N=n-21.
\]
The numerator recurrence gives
\[
n=(a_{j-1}-3)p_{j-2}+p_{j-3}\ge p_{j-3}.        \tag{3}
\]
Thus \(N\ge0\), which is W1.

Let \(\gamma=133/10\) and
\[
c=\gamma(1+\gamma)-1=\frac{18919}{100}.
\]
As in the adjacent \(\Delta\) argument, two uses of L328 give
\[
L:=\log_2\frac{q_j(q_j+q_{j+1})}{q_{j-1}}
<
1+(2+\gamma)\log_2 360+c\log_2q_{j-1}.          \tag{4}
\]
We next bound \(q_{j-1}\) in terms of \(n\).  If \(a_{j-1}\ge4\), then
\(p_{j-2}\le n\), so \(q_{j-1}\le p_{j-1}=3p_{j-2}+n\le4n\).  If
\(a_{j-1}=3\), then \(n=p_{j-3}\), and L328 gives
\[
p_{j-2}<2q_{j-2}<720q_{j-3}^{\gamma}
\le720n^\gamma,
\]
whence \(q_{j-1}\le p_{j-1}<2161n^\gamma\).  The same last bound therefore
holds in both cases.

Using \(360<2^9\) and \(2161<2^{12}\), (4) becomes
\[
L<
\frac{120449}{50}
+\frac{2516227}{1000}\log_2n.                  \tag{5}
\]
For \(j\ge28\), (3) and Fibonacci growth give
\[
n\ge p_{j-3}\ge F_{j-1}\ge F_{27}=196418.       \tag{6}
\]
The function
\[
h(x)=x-21
-4\frac{120449}{50}
-4\frac{2516227}{1000}\log_2x
\]
is increasing on this range: \(\ln2>1/2\) makes
\[
h'(x)>1-\frac{8(2516227/1000)}x>0.
\]
Since \(196418<2^{18}\),
\[
h(196418)>
196418-21-\frac{240898}{25}
-18\frac{10064908}{1000}
=\frac{699092}{125}>0.                          \tag{7}
\]
Equations (5)--(7) give \(N>4L\), which is exactly W2 after taking the
fourth root of
\[
2^Nq_{j-1}^4>
\bigl(q_j(q_j+q_{j+1})\bigr)^4
\]
(here \(m=2\), so the \(9^{m-2}\) factor is \(1\)).  Thus (W) holds.

Condition (G) is immediate at \(m=2\): \(q_j>8\) for \(j\ge28\).
This proves the first, \(a_j\)-independent assertion.  The valuation theorem
and its low-slice selector repair in `h4_level_free.md` supply the
needed nonvanishing for every \(a_j\).

It remains to prove (2).  The adjacent continued-fraction determinant is
\[
\left|p_{j-2}q_j-p_jq_{j-2}\right|=a_j.         \tag{8}
\]
If a prime \(\ell\) divided both \(D_{j-2}\) and \(D_j\), cross-powering
\(2^{p_i}\equiv3^{q_i}\pmod\ell\) at the two levels would imply
\[
2^{a_j}\equiv3^{a_j}\equiv1\pmod\ell.
\]
Here division is legal: every \(D_i\) is odd and prime to \(3\), so
\(\ell\notin\{2,3\}\).
Thus (0) is sufficient for (2).  In the explicit cases (1),
\[
\gcd(2^1-1,3^1-1)=\gcd(1,2)=1,\qquad
\gcd(2^2-1,3^2-1)=\gcd(3,8)=1,\qquad
\gcd(2^3-1,3^3-1)=\gcd(7,26)=1.
\]
No such prime exists, proving (2).

### Sign-site and scope

The \(+1\) is carried by the selector theorem's \(\rho\)-determinant and
F0/F3 pinch.  The calculation above supplies the ladder hypotheses and
unit conductor required by that sign-bearing theorem; it is not a
standalone Archimedean exclusion.

The result inherits the candidate standing of S1/S2, L618, the selector
theorem, and the new H4 repair.  At \(a_j=1\) the original H4 predicate
fails, so this case explicitly consumes the repaired low-slice proof rather
than misreporting H4 as true.  The result does not handle an arbitrarily
long run without a preceding \(a_{j-1}\ge3\).

### Exact check

`adjacent_selector_check.py` verifies every rational constant, the
Fibonacci endpoint, monotonicity certificate, positive margin in (7), and
the determinant/gcd cases.  It also directly checks W, G, and conductor
coprimality via (8) at the actual prefix instance \(j=23\), whose final
digits are \((a_{22},a_{23})=(9,2)\).  The enormous \(2^N\) factor is
compared by exact bit bounds rather than materialized.

```sh
python3 evidence/depth_free/adjacent_selector_check.py \
  --output evidence/depth_free/output/adjacent_selector_output.json
```

## A two-step renewal selector special case

**Ladder label:** candidate proof awaiting adversarial audit.

Assume the same candidate selector package and L328 standing as in
the adjacent lemma above.  For every \(j\ge36\) with
\[
a_{j-2}\ge3,\qquad a_{j-1},a_j\in\{1,2\},       \tag{1}
\]
the depth \(r=j-3\) satisfies (W), (G), the repaired valuation conclusion,
and \(\gcd(D_r,D_j)=1\).  Hence the full repaired selector fires.  This
extends a large digit's certified reach across two subsequent low digits.

Put \(n=p_{r+1}-3p_r\), \(N=n-21\), and \(\gamma=133/10\).  As before,
\(n\ge p_{r-1}\), \(q_{r+1}<2161n^\gamma\).  Three L328 steps give, for
\(j=r+3\),
\[
\begin{aligned}
L&=\log_2\frac{q_j(q_j+q_{j+1})9}{q_{r+1}}\\
&<
\frac{16098367}{500}
+\frac{336294091}{10000}\log_2 n.               \tag{2}
\end{aligned}
\]
Indeed the coefficient of \(\log_2q_{r+1}\) before substitution is
\(\gamma^2+\gamma^3-1=2528527/1000\); the displayed constant uses
\(\log_2 360<9\), \(\log_2 9<4\), and \(2161<2^{12}\).

For \(j\ge36\),
\[
n\ge p_{j-4}\ge F_{j-2}\ge F_{34}>2^{22}.
\]
The function \(n-21-4L_{\rm upper}(n)\) is increasing from \(2^{22}\),
and its exact lower value there is
\[
\frac{2765270158}{2500}=1106108.0632>0.         \tag{3}
\]
Thus \(N>4L\), exactly W2; W1 is clear and (G) is \(q_j>16\).
The repaired valuation theorem (`h4_level_free.md`) supplies the
sign-bearing nonvanishing.

Finally,
\[
\left|p_rq_j-p_jq_r\right|=a_{j-1}a_j+1
\in\{2,3,5\}.                                   \tag{4}
\]
The common-power gcds at \(2,3,5\) are all \(1\), so the cross-power
argument of the adjacent lemma proves conductor coprimality.

The result is a two-step digit-pattern theorem, not an unbounded renewal
result.  The \(+1\) sign-site and inherited candidate dependencies are
exactly those stated in the adjacent lemma.

`two_step_selector_check.py` verifies all constants, (3), the three gcd
values, and the actual prefix anchor \(j=27\) with digits \((7,1,1)\).

```sh
python3 evidence/depth_free/two_step_selector_check.py \
  --output evidence/depth_free/output/two_step_selector_output.json
```

## A fixed-horizon selector theorem

**Ladder label:** candidate proof awaiting adversarial audit.

Assume the candidate selector package and L328 standing used in the adjacent
and two-step lemmas.  Fix an integer \(m\ge2\), put
\(\gamma=133/10\), and define
\[
S_t=1+\gamma+\cdots+\gamma^{t-1},\qquad
T_m=\gamma^{m-1}+\gamma^m-1,
\]
\[
B_m=\gamma T_m,\qquad
C_m=1+4(m-2)+9(S_{m-1}+S_m)+12T_m.             \tag{1}
\]
Let \(k_m\ge5\) be the least integer such that
\[
2^{k_m}>8B_m,\qquad
2^{k_m}>21+4C_m+4B_mk_m,                       \tag{2}
\]
and let \(J_m\ge m+3\) be the least integer such that
\[
F_{J_m-m+1}>2^{k_m},\qquad F_{J_m+1}>2^{m+1}.  \tag{3}
\]
These are finite, effective constants.  They satisfy the uniform envelope
\[
k_m\le4m+10,\qquad J_m\le7m+15.                \tag{E}
\]

For every \(j\ge J_m\), set \(r=j-m\).  If \(a_{r+1}\ge3\), then \(r\)
satisfies (W), (G), and the repaired valuation conclusion of
`h4_level_free.md`.  If, in addition, with the standard continuant
convention,
\[
d=K(a_{r+2},\ldots,a_j),\qquad
\gcd(2^d-1,3^d-1)=1,                            \tag{4}
\]
then \(\gcd(D_r,D_j)=1\), and the full repaired selector fires.

Thus no *fixed* length of low continued-fraction digits obstructs the
selector: a preceding digit at least \(3\) can be used across any prescribed
fixed horizon, subject only to the explicit tail-continuant gcd test.  This
does not bound the actual lengths of low-digit runs and therefore does not
prove Theorem DE.

Consequently, at level \(j\), the W/G/valuation leg is certified whenever
some \(m\ge2\) satisfies
\[
7m+15\le j,\qquad a_{j-m+1}\ge3.               \tag{P}
\]
Failure of this sufficient rule forces the terminal block of digits in
\(\{1,2\}\) to occupy more than approximately the last seventh of the
continued-fraction prefix.

### Proof

Write \(n=p_{r+1}-3p_r\), \(N=n-21\), and \(q_0=q_{r+1}\).  The numerator
recurrence and \(a_{r+1}\ge3\) give
\[
n=(a_{r+1}-3)p_r+p_{r-1}\ge p_{r-1}
 \ge F_{j-m+1}>2^{k_m}.                         \tag{5}
\]
The two cases \(a_{r+1}=3\) and \(a_{r+1}\ge4\), exactly as in the adjacent
lemma, give
\[
q_0<2161n^\gamma.                               \tag{6}
\]

Iterating L328's \(q_{t+1}<360q_t^\gamma\) gives
\[
\log_2q_{r+1+t}<S_t\log_2 360+\gamma^t\log_2q_0.
\]
Since \(j=r+m\), \(q_j+q_{j+1}<2q_{j+1}\), and
\(\log_2 9<4,\log_2 360<9,\log_2 2161<12\), it follows that
\[
\begin{aligned}
L_m&=\log_2\frac{q_j(q_j+q_{j+1})9^{m-2}}{q_{r+1}}\\
&<C_m+B_m\log_2n.                               \tag{7}
\end{aligned}
\]
The coefficient of \(\log_2q_0\) before (6) is precisely \(T_m\), which
accounts for every term in (1).

Set \(h_m(x)=x-21-4C_m-4B_m\log_2x\).  From
\(\ln2>1/2\), (2), and \(x\ge2^{k_m}\),
\[
h_m'(x)=1-\frac{4B_m}{x\ln2}>1-\frac{8B_m}{x}>0.
\]
Also (2) says \(h_m(2^{k_m})>0\).  Hence (5)--(7) give
\[
N>4L_m,
\]
which is exactly W2; W1 follows from (5).  The second inequality in (3)
and \(q_j\ge F_{j+1}\) give (G), \(q_j>2^{m+1}\).
The repaired valuation theorem applies at every W1 depth, including its
adjacent low-slice branch.

Finally, the continued-fraction determinant recurrence gives
\[
|p_rq_j-p_jq_r|=K(a_{r+2},\ldots,a_j)=d.        \tag{8}
\]
If a prime divided both conductors, cross-powering their two defining
congruences would make both \(2^d\) and \(3^d\) congruent to \(1\) modulo
that prime.  Such a prime is excluded by (4), proving coprimality.

For completeness, we prove (E).  Since
\(\gamma<14\) and \(\gamma-1>12\),
\[
B_m<210\,14^{m-1},\qquad
C_m<4m+192\,14^{m-1}.                           \tag{9}
\]
At \(k=4m+10\), the derivative inequality in (2) follows at \(m=2\)
from \(1680\cdot14<2^{18}\), and its left/right ratio decreases by
\(14/16\).  The endpoint inequality follows from
\[
21+16m+(3360m+9168)14^{m-1}<2^{4m+10}.         \tag{10}
\]
Direct integer arithmetic proves (10) for \(m=2,3,4,5\).  Thereafter both
summands decrease relative to the right side; for the exponential summand
the successive ratio is
\[
\frac78\frac{3360m+12528}{3360m+9168}<1
\qquad(m\ge5).
\]
Thus \(k_m\le4m+10\).

Next, \(F_{28}=317811>2^{18}\), and
\[
F_{n+6}=8F_{n+1}+5F_n\ge17F_n
\]
because \(F_{n+1}\ge3F_n/2\).  Induction gives
\[
F_{6m+16}>2^{4m+10}\qquad(m\ge2).
\]
Taking \(j=7m+15\) verifies the first Fibonacci inequality in (3); it also
implies the second.  Therefore \(J_m\le7m+15\), proving (E) and (P).

The \(+1\) sign-site is the selector theorem's \(\rho\)-determinant and
F0/F3 pinch.  Equations (5)--(8) supply its size, valuation, and conductor
hypotheses; they are not a sign-blind Archimedean exclusion.

`fixed_horizon_selector_check.py` audits (1)--(3) for \(2\le m\le8\),
checks (E) through \(m=200\), checks that \(m=2,3\) reproduce the earlier
constants, and enumerates the tail-continuant gcd test through tail length
five.

```sh
python3 evidence/depth_free/fixed_horizon_selector_check.py \
  --output evidence/depth_free/output/fixed_horizon_selector_output.json
```
