---
name: research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/audit
title: Refutation-first author-chain audit of the derivation
desc: |
  Attempted falsifications of the candidate proof: regrouping index and
  sign errors, hidden two-value independence, illicit Archimedean reuse,
  2-adic cancellation, denominator clearing, height-bound coverage,
  asymptotic coefficients, and edge cases -- none fatal. Author-chain
  only; the first independent cycle and the blind re-review of
  2026-10-02 found the derivation refutation-failed (evidence/verify/).
tags: []
sources: []
created: 2026-07-30T10:25:06Z
updated: 2026-10-07T21:31:06Z
---

# Refutation-first author-chain audit of the derivation

***

Standing: candidate proof, tier 0. The audit below found no fatal gap, but it
is still an author-chain audit rather than an independent fresh-context review.

One non-load-bearing overstatement was corrected: an earlier draft
said that the real tail was at most twice its first *summand*.  For
\(q=9/4\), the limiting product in that summand is below \(1/2\), so that
particular constant need not hold.  `derivation.md` now uses the valid bound
by twice the raw leading scale
\(z^{n+m+1}q^{-(n+m)(n+m+1)/2}\).  This has the same \(n^2\)-coefficient
and is all the height argument needs.

## Short dependency chain

1. Exact block regrouping gives equation (1).
2. The elementary functional equation gives the single-value collapse (3).
3. Zudilin's polynomial construction, used only through its displayed
   algebra (3)--(10), gives integer forms (5)--(6).
4. At the 2-adic place, the first nonzero summand of \(I_n\) uniquely
   minimizes valuation, giving exact formula (7).
5. At the real place, elementary coefficient and tail bounds give the
   height bound (10).
6. The strict coefficient inequality is the finite integer comparison
   \(3^{89}<2^{144}\).
7. Rationality would produce nonzero integers whose 2-adic divisibility
   exceeds their Archimedean size.

## Attempted falsifications

### Index and sign errors in the ramp regrouping

The block starts and previous-one counts were recomputed from scratch:

\[
r_i=\sum_{h<i}(2ah+b+g)=ai(i-1)+(b+g)i,
\quad
D_i=\sum_{h<i}(2ah+b)=ai(i-1)+bi.
\]

The inner geometric sum has endpoints checked explicitly. A separate
implementation in `evidence/util/audit_forms.py` compared nine finite blocks as exact
fractions for four unrelated triples; all four comparisons passed. The main
and grid probes independently compare the infinite identities modulo powers
of 2.

### Hidden two-value independence

There is none after (2):

\[
(2/3)^bT_Q(z_2)-T_Q(z_1)
=-1+\big((2/3)^b-z_1\big)T_Q(z_2).
\]

Since \(z_1=(2/3)^b2^g\), the coefficient is
\(-(2/3)^b(2^g-1)\neq0\). This is an exact rational-affine equivalence.

### Illicit reuse of an Archimedean theorem at the 2-adic place

The fetched primary's irrationality theorem is not invoked. Only its finite
polynomial expansion and denominator clearing are imported. Convergence and
valuation of \(I_n\) are re-proved in \(\mathbb Q_2\). The real place is used
only to bound the already-defined integers \(A_n,B_n\); it is not assumed
that the real and 2-adic sums have the same value.

### Cancellation in \(I_n\)

For \(t>n\), every factor \(1-q^{j-t}\) is a 2-adic unit. The remaining term
valuation increases from \(t\) to \(t+1\) by

\[
v_2(z)+v_2(q_2)(t+m)>0.
\]

Thus the first nonzero term is the unique minimum; non-Archimedean
cancellation is impossible, and (7) is exact.

### Incomplete denominator clearing

The source's clearing is used verbatim, and `derivation.md` now also gives
the full exponent-range proof:
\(-n\leq\ell-k\leq m\) for the \(z\)-powers and
\(-m(m-1)/2\leq E_{k,\ell}\leq n(n-1)/2+nm\) for the
\(q\)-powers. Independently,
`evidence/util/deep_probe.py` found integral \(A_n,B_n\) in 28 actual-\(z\) cases.
`evidence/util/audit_forms.py` rebuilt the coefficients without importing either probe,
then found all 15 additional form pairs integral. It also evaluated
\(D_nI_n\) directly and checked

\[
B_nT_q(z)-A_n\equiv D_nI_n
\]

at sufficient 2-adic precision in all 15 cases.

### A height bound that prices only \(B_n\), not \(A_n\)

The coefficient bound prices \(B_n\). Equation (5), interpreted at the real
place, then prices \(A_n\). This does not assume the 2-adic value is equal to
the real value. The real \(I_n\)-coefficient is lower than the \(B_n\)
coefficient by

\[
\left((1+\beta)+\frac{(1+\beta)^2}{2}\right)\log_2 q>0,
\]

so it cannot dominate \(A_n\)'s height.

### Wrong asymptotic coefficient

With \(m/n\to\beta\), the two coefficients are

\[
P=e\left((1+\beta)+\frac{(1+\beta)^2}{2}\right),\qquad
H=\left(1+\beta+\frac{\beta^2}{2}\right)\log_2q_1.
\]

At \(\beta=3/5\), \(q_1=3^{2a}\), and \(e=2a\), these become

\[
P=e\frac{72}{25},\qquad
H=e\frac{89}{50}\log_2 3.
\]

The strict direction \(P>H\) is equivalent to
\(3^{89}<2^{144}\). Fixed \(z\)-factors contribute only \(O(n)\), not
\(O(n^2)\).

As a sensitivity check, `evidence/util/deep_probe.py` reran the \(z=1\) forms with
\(\beta=0\). Their valuations remained exact, but all six
valuation-minus-height margins were negative and decreased from \(-4.22\)
to \(-106.57\) bits. Thus the harness distinguishes the stale
\(\omega<3/2\) slice from the optimized window rather than declaring every
cleared form successful.

### False inference from a small 2-adic integer

The argument does not claim that a nonzero integer has 2-adic norm bounded
below. It uses both completions:

\[
2^{v_2(N)}\le |N|
\]

for nonzero \(N\in\mathbb Z\). This is precisely why the strict
valuation-versus-height comparison is needed.

### Failure of nonzero linear forms

If the 2-adic target were rational, \(x/y\), then
\(N_n=y\widetilde I_n\). The unique-minimum argument proves
\(\widetilde I_n\neq0\) for every \(n\), so no determinant or subsequence
nonvanishing assumption is hidden.

### Edge cases

- \(a,b,g\ge1\) ensures positive run lengths, \(q_1\) odd,
  \(v_2(q_2)>0\), \(v_2(z_2)>0\), and a nonzero collapse coefficient.
- A shift can cut through a run, but tail transport (12) applies at every
  binary cutoff, not only block boundaries.
- A finite modification changes both its rational prefix and its nonzero
  rational tail multiplier; irrationality is preserved.

## Machine cross-checks

- Main 4096-bit identity and six \(z=1\) Padé valuations: `evidence/assets/probe.json`.
- 64 general collapses and 28 actual-\(z\) forms: `evidence/assets/deep_probe.json`.
- Independently coded direct-\(I_n\) seam check (15 forms) and exact finite
  regrouping (4 triples): `evidence/assets/audit_forms.json`.

All three scripts exit nonzero on a failed integrity assertion;
`evidence/main.py` reruns them.

## Remaining risks

1. The first independent fresh-context cycle (record dated 2026-08-05)
   and the blind re-review of the lead as it stood on 2026-10-02 (records
   under evidence/verify/) found the derivation refutation-failed; the
   second independent cycle there attacked the growing-gap R1/R2 core,
   not this derivation. Neither moved a tier: the standing is tier 0,
   author-recorded, and no kernel lift or fidelity audit has occurred.
2. Novelty: the specialized 2-adic lemma is a special case of printed
   theorems — Väänänen–Wallisser (1991), Theorem 1 at \(D=1\), and the
   Väänänen–Wallisser (1989) SATZ at \(\ell=1\) (see `literature.md`
   and the lead's proof-route section) — so no novelty attaches to it.
   (Corrected 2026-10-07 from "novelty is unresolved".)
3. The theorem covers eventual AP run schedules only. There is no transfer
   from arbitrary DIV\(*\)-and-H1 words to this family.

The finite mathematical rows cited above are retained under `evidence/assets/`.
Their cached assertions carry no independent weight; `evidence/main.py` reruns
the corresponding probe legs and writes fresh reports into ignored `output/`.
