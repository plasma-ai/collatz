---
name: theory/g2_divergence/L557_any_defect_pointwise_identity
desc: |
  L557 (any-defect pointwise identity): the f=1 F1 identity of
  L548 telescopes over every word G^{k_0}FG^{k_1}F...FG^{k_f},
  with an exact least-representative formula and a controlled
  factored unit; every resulting power-of-three conductor is
  disjoint from the S-unit conductors, and L548's DIV inequality
  yields the exact alpha-dependent uniform run-fraction fence.
  Map: the plus odd Syracuse map.
tags: []
sources: []
id: L557
statement: |
  On positive odd integers use the plus odd Syracuse map
      S(x)=(3x+1)/2^{v_2(3x+1)}.
  A word w=(a_1,...,a_tau), every a_i>=1, is followed exactly when
  these are the successive valuations.  Put
      A_i=sum_{h<=i}a_h,  A_0=0,
      c_w=sum_{i=1}^tau 3^{tau-i}2^{A_{i-1}},
      gamma_w=c_w2^{-A_tau} in Z_3.
  Congruences involving powers of 2 use their inverses modulo the
  displayed power of 3.  Write rep_M(z) for the least positive
  representative of a nonzero residue z modulo M.

  Put G=(1,2) and F=(2).  Let f>=1, k_0>=1, and
  k_1,...,k_f>=0, and define
      w=G^{k_0}FG^{k_1}F...FG^{k_f},
      K=sum_{i=0}^f k_i,
      tau=|w|=2K+f,
      A_tau=3K+2f,
      S_j=sum_{i=j}^f k_i  (1<=j<=f).
  Then:

  (a) ANY-DEFECT CLOSED FORM AND EXACT REPRESENTATIVE IDENTITY.
  If
      H_w=sum_{j=1}^f
          3^{2S_j+f-j+1}2^{-(3S_j+2(f-j)+1)}
          in Z/(3^tau),
      m(w)=rep_{3^tau}(gamma_w), and
      R_w=rep_{3^tau}(H_w),
  then
      gamma_w+5 == H_w (mod 3^tau)
  and, as an equality of ordinary integers,
      m(w)+5=R_w.

  (b) FACTORED STRUCTURE.  Put
      e=2k_f+1,
      q=tau-e=2(K-k_f)+f-1.
  Then q>=f+1>=2 and
      R_w=3^e U_w,
  where 1<=U_w<3^q, 3 does not divide U_w, and
      U_w == 2^{-(3k_f+1)} (mod 3).
  For f=1 this specializes exactly to
      m(G^{k_0}FG^{k_1})+5
       =3^{2k_1+1}rep_{3^{2k_0}}(2^{-(3k_1+1)}),
  whose normalized representative lies in 4<8> modulo 3^{2k_0}.
  For f=2 the factored unit is the least positive representative
  modulo 3^{2(k_0+k_1)+1} of
      2^{-(3k_2+1)}
      (1+3^{2k_1+1}2^{-(3k_1+2)}).

  (c) CONDUCTOR FENCE.  Call D an S-unit conductor when
      D=|2^A-3^H|
  for nonnegative integers A,H and D is odd with D>=3.  Among the
  positive powers of 3, the only S-unit conductor is
      3=|2^2-3^0|.
  Hence every conductor 3^q in (b), where q>=2, is disjoint from
  this S-unit family.  Moreover <8> has index 3 in <2> modulo
  3^{2k_0}.  Thus (a)--(b) identify power-of-three-ladder coset
  objects but do not identify them with an S-unit-conductor coset
  family.

  (d) UNIFORM RUN-FRACTION FENCE.  In the setting of L548's
  Corollary DIV, let x_0 be on a divergent positive plus-map orbit,
  let P be a fixed expanding period of length ell and budget alpha,
  assume every prefix is drift-subcritical at one fixed constant,
  and let
      w_n=q_nP^{k_n},  n=|q_n|+ell k_n -> infinity.
  With L=log_2(3)-1,
      limsup_{n->infinity} ell k_n/n
      <= ell L/(alpha+ell L).
  At alpha=ell this is L/log_2(3); at alpha=3ell/2 it is
      [(2/3)L]/[1+(2/3)L].
  The coefficient is strictly decreasing in alpha.  Since expansion
  gives ell<=alpha<ell log_2(3), it lies in
      (L/(2log_2(3)-1), L/log_2(3)]
      =(0.2695772896...,0.3690702464...].

  FENCES.  Clauses (a)--(b) give no lower bound for any resulting
  coset-segment minimum.  Clause (c) is an obstruction, not a
  conductor-transport theorem, and therefore does not discharge
  L567's identity-weld door.  Clause (d) requires one fixed
  expanding period and uniform prefix subcriticality; it is not
  uniform over periods varying with n.  Nothing here controls the
  aperiodic pointwise stratum.
  [map: plus odd Syracuse map; words are successive exact
  v_2(3x+1) valuations]
status: proved
tier: 0
depends_on:
  - L548
created: 2026-07-26T00:00:00Z
updated: 2026-10-07T20:29:34Z
---

# theory/g2_divergence/L557_any_defect_pointwise_identity

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L557_any_defect_pointwise_identity/_proof|_proof]]: Proof of L557: affine telescoping over arbitrary defect count,
exact representative wrap exclusion, factored 3-adic structure,
power-of-three/S-unit disjointness, and the uniform-alpha DIV
consequence.

[[theory/g2_divergence/L557_any_defect_pointwise_identity/evidence/_index|evidence/]]: Fresh exact-arithmetic checks for L557: affine sign-site,
any-defect representative identity, factored units, one- and
two-defect shapes, power-of-three conductor disjointness,
subgroup index, and the uniform-alpha DIV coefficient.

***

**Significance.** The \(f=1\) identity in
[[theory/g2_divergence/L548_pointwise_strata_floor_repair/_index|L548]] is not a
one-defect accident: the shifted affine recurrence telescopes over every
finite number of \(F\)-defects.  The exact representative identity preserves
the pointwise object rather than merely its congruence class.  The resulting
unit is progressively perturbed at explicitly controlled 3-adic depths.

The same calculation also supplies the missing negative comparison with the
S-unit vocabulary: its conductors are powers \(3^q\) with \(q\ge2\), whereas
the only positive power of three of the form \(\lvert2^A-3^H\rvert\) is
\(3^1\).
Together with the index-three inclusion
\(\langle8\rangle<\langle2\rangle\), this keeps the proposed identity weld
honest.  A conductor transport or index-three descent would still be needed
to reach an S-unit coset family.

Clause (d) separately retains the actual period budget in L548's DIV
calculation.  The two fractions stated there are endpoints or sample values
of the single coefficient \(\ell L/(\alpha+\ell L)\), not two unrelated
estimates.

**Sign-site.** Appending a Syracuse letter \(a\) gives
\[
 \gamma_{ua}=3\,2^{-a}\gamma_u+2^{-a}.
\]
The final summand is the affine trace of the \(+1\) in \(3x+1\).  After the
shift \(X=\gamma+5\), a \(G=(1,2)\) block sends \(X\) to \(9X/8\), while an
\(F=(2)\) defect sends it to \(3X/4+3/2\).  Every summand in clause (a) is one
copy of this \(3/2\) injection propagated through the later blocks.  An
argument that retained only the multiplicative slopes would erase the
defects and be sign-blind.

**Standing and provenance.** Author-recorded (tier 0): the retained
verification material is the commissioner's disposition under
`evidence/verify/` (subject frozen on 2026-07-27, whole four-clause scope,
verdict refutation-failed, grade contract met) and the adopted independent
harness. The reviewer's report is retained nowhere and the grade is the
commissioner's own disposition line, not a separate grader's record, so the
pass described below confers no tier.  The sole premise, L548, reads tier 0
in the live ledger for want of a retained record of its own.  This is a new
in-tree derivation from the displayed map convention and L548's filed DIV
inequality, not relocated registry prose and not an assertion of external
warrant.  The proof supplies the quantified argument; `evidence/main.py`
checks its finite shadows but does not itself promote the claim.  The
statement field differs from the frozen 2026-07-27 text in one
cross-reference only, disclosed 2026-10-07: its FENCES sentence names
L567's identity-weld door where the frozen text named L418's (L418 is
refuted as written, with L567 its qualified successor); the mathematics is
unchanged.

**How to verify.** Check the affine recurrence first, then the unique
least-valuation term and the wrap exclusion in the proof.  For the conductor
fence, keep the \(H=0\) parity split: odd and even powers of three have
different residues modulo \(8\), with the sole odd-exponent exception
\(3^1\).  Finally read clause (d) directly from L548's DIV inequality without
discarding \(\alpha/\ell\).  Run:

```sh
python evidence/main.py
python -O evidence/main.py
```

The evidence uses exact integer and rational arithmetic except for a
high-precision redundant evaluation of the logarithmic constants.  Exit 0
means every stated finite check passed; it does not prove the quantified
clauses.

**The described review.**  After grading L548 first in the same filing, the
commissioning manager graded the contract-complete report of the isolated
fresh-context verifier against the whole four-clause row frozen on
2026-07-27.  The text of that date is not in this repository's history; the
row as it then stood is preserved as plain files under
`evidence/assets/frozen_subject/`.  The verifier was charged to
refute the exact representative and factored-unit identities, conductor
fence, uniform run-fraction hypotheses, decimal displays, and every scope
sentence.  Its strongest attack hunted the only possible representative
wrap (\(R_w=3\)); the exact final-unit residue excludes it, and a
structurally disjoint orbit-recovered-carry harness found no counterexample
while five planted defects were detected.  The sole consumed premise is
L548's Corollary DIV, which the same filing promoted to tier 1 on the
preceding grade (as of 2026-09-17 it read tier 1; it reads tier 0 in the
live ledger for want of a retained record of its own); the L548-before-L557
order is part of this history.  The commissioner's verdict was
**refutation-failed / contract met**, and the filing promoted L557 to tier
1.  What
[[theory/g2_divergence/L557_any_defect_pointwise_identity/evidence/verify/_index|evidence/verify]]
retains is that disposition and the adopted independent harness, not the
report it graded, so the tier the retained record warrants is 0.

## Roadmap

- [x] The any-defect identity, conductor fence, uniform run-fraction formula,
  sign-site, proof, and fresh finite evidence are present.
- [x] Proved, recorded by its author (tier 0): the card describes an
  independent fresh-context adversarial pass as of 2026-07-27 whose
  whole row survived; the retained material under `evidence/verify/` is
  the commissioner's disposition and the adopted harness, without the
  reviewer's report or a separate grader's record.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of
  an independent fresh-context refutation review naming its subject date,
  paths and verdict, graded by a separate grader, with the sole
  dependency L548 reading tier at least 1 at filing (it reads tier 0 in
  the live ledger). The described review left none; the retained harness
  is a leg, not a report.

**Next:**

1. Seek a conductor-transport or index-three descent theorem; without one,
   L567's identity-weld door remains walled.
2. Seek lower bounds for the finite coset-segment minima in clause (b).

## Research

Approaches and exploratory work concerning L557 are collected in
[[research/g2_divergence/any_defect_pointwise_identity_l557/_index|its research collection]].
