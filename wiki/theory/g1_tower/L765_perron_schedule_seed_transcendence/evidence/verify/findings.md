---
name: theory/g1_tower/L765_perron_schedule_seed_transcendence/evidence/verify/findings
desc: |
  Exact source refutations, surviving fragments and conditional arithmetic findings supporting the L765 grade.
tags: []
sources: []
created: 2026-10-20T17:13:08Z
updated: 2026-10-20T17:44:40Z
---

# theory/g1_tower/L765_perron_schedule_seed_transcendence/evidence/verify/findings

These are checks of the already frozen review and its stated scopes, performed
on 2026-10-20. They do not replace the submitted L765 proof or certify a later
repair. The [report](../assets/verification_2026_10_20/report.md) gives the contract grade; the unchanged
[reviewer derivations](../assets/verification_2026_10_20/reviewed/derivations.md) remain the assessed argument.
Project mathematics is credited to Plasma AI.

## 1. Attacking the strongest source refutation

I checked the witness against the journal notation and every relevant
hypothesis, looking especially for projective/affine height confusion, a
fixed-place exception, a degenerate subsum, an infinite character fiber, and
an allowed polynomial restriction that would evade the contradiction.

Put \(A_m=2^{24m}\), \(z_m=A_m(1,m,-m-1)\), \(m\ge2\), over
\(\mathbb Q\), with \(S=\{\infty,2\}\) and the 2-adic place.
The scalar heights are
\[
24m\log2,\quad24m\log2+\log m,\quad24m\log2+\log(m+1).
\]
The coordinates are integers, so their outside-\(S\) heights vanish.
The corresponding inverse heights are
\(0,\log\operatorname{oddpart}(m),\log\operatorname{oddpart}(m+1)\).
These are \(O(\log m)\), hence little-o of each scalar height.
The first coordinate attains the maximum 2-adic norm, exactly \(2^{-24m}\).
Thus the sum of scalar heights is bounded by a fixed multiple of the negative
logarithm of that maximum norm.

Common scaling disappears from projective height:
\[
h(z_m)=h(1:m:-m-1)=\log(m+1).
\]
The primitive integer triple has gcd 1, so this calculation is exact. In
particular the projective height tends to infinity; the source's little-o
condition on a zero value-height is not being interpreted at a bounded or
zero denominator.

For a nonzero integer character \(u\), its value is
\[
(-1)^{u_3}2^{24m(u_1+u_2+u_3)}m^{u_2}(m+1)^{u_3}.
\]
If the exponent sum is nonzero, its magnitude tends to zero or infinity.
Either limit implies only finitely many occurrences of a fixed *nonzero*
value. Negative character exponents cause no exception. If the exponent
sum is zero, the remaining rational function is nonconstant: constancy would
force its orders at 0 and \(-1\) to vanish, hence all three exponents to be
zero. A nonconstant rational function has finite fibers. Each proper torus
coset has a nontrivial constant character, so its intersection with this
sequence is finite. The same conclusion holds for every infinite subsequence.

The three source contradictions now follow with their full scope intact:

| Printed statement | Verification of the failure |
| --- | --- |
| Theorem 1 | \(f=(1+X_2+X_3)/(1-X_1)\) has rational coefficients, converges near zero and is defined at every \(z_m\), with \(f(z_m)=1\). Its scalar and outside-\(S\) value-heights are zero, so conditions (3),(4), as well as (1),(2), hold. A finite coset cover must include the full torus. Polynomial restriction there is impossible: the formal specialization \(X_2=X_3=0\) is \(1/(1-X_1)\). This specialization is used as a formal coefficient test, not as a point of the torus. |
| Proposition 3, first conclusion | \(g=X_1+X_2+X_3\) vanishes on every \(z_m\), so local smallness holds for every positive exponent. A finite cover by vanishing cosets cannot cover this sequence: every proper coset meets it finitely and \(g\) does not vanish on the full torus. The additional uniformity assertion is unnecessary to the refutation. |
| Lemma 3 | With three terms and \(d=1/24<1/12\), the sum is zero and every proper nonempty subsum is nonzero. The inequality \(2^m>m+1\), valid for every \(m\ge2\), gives the strict required height inequalities. The three possible ordered pair ratios \(1/m,-1/(m+1),-m/(m+1)\) are each injective; a fixed finite set cannot capture one ratio for every index. |

The primary p.87 proof really uses projective tuple height in its last
comparison, while Lemma 3 uses scalar coordinate heights. A common \(S\)-unit
factor can enlarge the latter without changing the former. The p.88
reciprocal-\(C_6\) issue is separate and cannot remove these counterexamples.
The printed formulas, not an altered transcription, are being refuted.

These arguments are infinite and exact; no floating approximation or finite
search is needed. They do not refute L765. As \(m\) varies, new outside-\(S\)
prime divisors occur. The L765 coordinates are exact units for one fixed
finite set of places.

The frozen proof's section 7 and source interface explicitly invoke the
*general* printed theorem. Its unqualified inference is unsupported once
that general formulation is refuted. Conversely, the failure of this source
inference alone proves no negation of the L765 statement. The review's
whole-proof disposition is therefore correctly adverse and unresolved.

## 2. Checking the existing elementary and analytic findings

I checked the following possible failure surfaces against both the frozen
proof and the review. The finite replays corroborate identities on their
declared inputs; the reasoning here is what supports the infinite scopes.

| Attack surface | Consequential check and result |
| --- | --- |
| Positivity only on five entries | Every displayed stream is a fixed linear combination of recurrence shifts and obeys \(U_{j+5}=U_{j+1}+U_j\). Its positive initial column propagates. The primitive matrix has positive Perron projections, so each stream diverges. Simultaneous dilation scales every inequality. No cone-wide rate is inferred from examples. |
| Seed sign or denominator shift | The affine identity \(2^tx_t=3^{O_t}x_0+C_t\) gives \(C_t3^{-O_t}=S_t\), with the one-term denominator \(3^{O_{s+1}}\). Inverse branches \(2y\) and \((2y-1)/3\) yield exactly one initial residue modulo \(2^t\). The first five ones give seed \(31\bmod32\); the opposite sign gives 1. |
| Lost prefix or normalization | With \(r_j=N_j-N_0,A_j=W_j-W_0,e_j=r_j+d_j\), the run sum is \(u_j-v_j\), where \(u_j=2^{r_j}3^{-A_j}\), \(v_j=2^{e_j}3^{-A_{j+1}}\). Summation gives \(S_{r_J}=1+\sum_{j<J}(u_{j+1}-v_j)-u_J\). All omitted terms tend to zero 2-adically. The factor \(3^{W_0}/2^{N_0}\) and its precision loss follow exactly. |
| Supremum mistaken for maximum; subsequence mistaken for TENDING | Anchor scores drop by \(D_j>0\). The next anchor exceeds every point of the intervening gap because its score plus \(2e_j\) is \(Q_j>0\). Later anchors have lower scores. Consequently pd in a run is exactly \(5a\ge Q_j\), no gap point is pd, and every anchor is pd. Since \(Q_j\to\infty\), one tail works for every pd time beyond it, for each fixed \(V\). |
| Long gaps break real divergence | \(3A_j-2r_j=h_j-h_0\ge0\) gives \(P_{r_j}\ge(3^{2/3}/2)^{r_j}\to\infty\). Inside a block the minimum occurs at an endpoint. Both endpoint sequences diverge, and \(S_t\ge0\) in the real ordering. |
| Perron cancellation or wrong matrix convention | The first five rows \(e_1^tM^j\) form a cyclic basis and \(M^5=M+I\). The mod-3 no-linear/no-quadratic-factor test proves irreducibility of the degree-five polynomial. Cycles of lengths 4 and 5 give primitivity. The displayed positive left/right eigenvectors satisfy their equations. Thus a nonzero rational row cannot annihilate the right eigenvector and has divergent real pairing with \(M^kb\) for positive \(b\). |
| Finite support test substituted for functional independence | After clearing denominators, first-block weights of \(P_1x^{q_j}\) lie in \(\rho^j+E\). For late \(j\) these supports separate from each other and from the bounded first-block weights of \(P_0+P_2F_2\). A nonzero polynomial translate cannot cancel. Swapping blocks completes the argument. |
| Formal functions or gauge used outside their domain | Total degrees of \(q_j\) grow exponentially, giving formal local finiteness and uniform convergence on every smaller closed polydisc. The nilpotent matrix units have zero products, so \(A=Y(z)Y(Tz)^{-1}\), with analytic inverse and determinant one, in exactly the stated order. |
| One valuation incorrectly proves all-character escape | If \(u+v\ne0\), the 3-valuation uses positive column \(MW\). If \(v=-u\), the 2-valuation uses positive column \((M-I)(N-W)=(g_0,\ldots,g_4)^t\). The spectral pairing handles both. A fixed character value attained at a rational point is rational with fixed valuations. |
| Boundary collapse hidden by computation | \(N=W\) collapses the two evaluation blocks and gives equal values, but the gap column is zero. It violates the strict cone and is a valid negative control, not an admissible counterexample. |

No one of these checks uses a positive-integer realization of the infinite
word. Finite prefix realizations do not assert such a realization.

## 3. Auditing the frozen conditional arithmetic argument

This checks derivation 3 as it was delivered; it is not a new repair of the
author's proof. Its two arithmetic assumptions remain explicit and unproved
within the packet.

First, the supposed algebraic linear relation determines one fixed number
field and one fixed finite set of places. The additive functional equations
make the values \(S\)-integers. Coordinate heights are \(O(\rho^k)\), while
the minimum positive 2-valuation is \(\gg\rho^k\). The ratio of coordinates
2 and 1 is
\[
2^{d_{k+1}+g_{k+1}}/3^{d_{k+1}}.
\]
Its coprime numerator/denominator give height
\(\max((d_{k+1}+g_{k+1})\log2,d_{k+1}\log3)\gg\rho^k\).
The height of this ratio is at most the projective height of the ten-tuple,
by the local maximum inequality and product formula. This checks the actual
projective bound rather than replacing it with affine or summed height.
The finite additive sum has height \(O(k+\sum_{i<k}\rho^i)=O(\rho^k)\).

The leading 2-valuations of \(F_1(\alpha_k),F_2(\alpha_k)\) are
\(N_{k+1}\) and \(N_k+d_k\); their difference is \(g_k\to\infty\).
Their individual summand valuations strictly increase. For any fixed pair of
nonzero algebraic coefficients, the two product valuations eventually differ,
so cancellation cannot make the value zero. The one-coefficient case is
immediate. The argument may therefore discard only finitely many zero values.

The remaining checks target the weakest parameter choices in the two
truncations:

| Possible defect | Check of the already retained argument |
| --- | --- |
| Coefficient/place or convergence hypothesis lost | Lemma 2 is stated for a chosen place in \(S\), not only the archimedean case. Algebraic coefficients lie in the fixed field. The ultrametric inequality permits the ordinary sum upper bound on the analytic tail. |
| Threshold worsens with the cutoff | For \(R_k\to0\), the first truncation has \(H(w_0)\le R_k^{-C_0}\), \(H_S(w_0)=1\), and \(\widehat H(w)\le R_k^{-C_1BN}\), with constants independent of \(B\). With \(\epsilon=1/(BN^2)\), \(\delta=(N+3)\epsilon\), \(BN\delta=(N+3)/N\le4\). The lower bound \(R_k^{C_0+4C_1}\) is therefore valid; a fixed larger cutoff beats it eventually. |
| Strict small-height condition fails for units of height zero | Every retained monomial is nonconstant and evaluated on coordinates tending to zero. Its local norm tends to zero and its height tends to infinity. Thus \(0<\epsilon h(w_i)\) eventually. |
| Finitely many exceptional tuples repeat infinitely often | At least one monomial coordinate of each tuple tends to zero, so no fixed nonzero tuple can recur infinitely. The finite exceptional tuple set removes only finitely many indices. |
| Finite choice promoted to the whole sequence | The review explicitly selects an infinite subsequence with one fixed polynomial agreement. It makes no all-index claim from that choice. |
| Second distinguished term grows with the cutoff | A nonzero monomial of \(g=f-P\) is fixed before increasing the second cutoff. Its \(C_0\) is independent of that cutoff. Infinite support ensures at least two retained terms. The additional factor \((N+1)(N+3)/N^2\le8\) is bounded for all \(N\ge1\). |
| Incorrect use of the refuted near-unit Lemma 3 | The review instead assumes projective finiteness for nondegenerate sums of exact units. Enlarging \(S\) for finitely many coefficients and their inverses preserves exact-unit status. A minimal zero subsum has at least two terms and there are only finitely many subset choices. |
| Projective finiteness does not force a forbidden character value | For each minimal subset the assumed projective finiteness gives finitely many monomial ratios. Distinct monomials have nontrivial character ratios; the preceding orbit argument gives only finitely many indices for each fixed ratio. A finite union cannot cover the infinite subsequence. |

No defect was found in this implication under its two assumptions. The
absence of their original proofs is not silently repaired by publication
status or by this check. Nor does conditional survival validate the general
near-unit theorem.

Finally the exact seed identity would turn an algebraic seed into the
nontrivial relation \((1+\nu,c,-c)\), \(c=3^{W_0}/2^{N_0}\ne0\).
Finite binary support means a nonnegative rational integer, which is algebraic.
These consequence steps are valid with the same arithmetic assumptions.
They do not supply an unconditional whole-statement verdict for the old proof.
