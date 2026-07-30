---
name: spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/evidence/j8_area3_kill/j8_subtorus_classification
title: 'The j=8 area-3 branch: definition-first exact classification'
desc: |
  The definition-first reduction note for the j = 8 area-3 kill: every
  one of 8*C(665,3) = 390,339,040 formal signed three-seam
  configurations at convergent level j = 8 has nonzero rho residue
  modulo D_8 = 2^1054 − 3^665 — zero survivors. The classification
  evaluates the literal Bohm-Sontacchi numerator under seam moves (no
  candidate D1 collapse consumed): 388,578,112 non-wrap triples by an
  exact 2+1 lookup in 877,812 queries (the 1,328 signed increments are
  pairwise distinct mod |D_8|), 1,760,928 wrap triples by the exact
  wrap-rescaling formula; disjoint censuses summing to the full count;
  2,003 direct word-rebuild comparisons mismatch-free. Carries the
  retraction of the falsified fixed-unit wrap identity. Exact finite
  computation at j = 8 only.
tags: []
sources: []
created: 2026-07-30T17:33:52Z
updated: 2026-07-30T17:46:02Z
---

# The j=8 area-3 branch: definition-first exact classification

**Ladder label:** computational evidence, with a candidate proof of the
finite reduction awaiting adversarial audit.

## Result

For the all-cyclic absolute-seam convention at convergent level \(j=8\),
every one of
\[
8\binom{665}{3}=390\,339\,040
\]
formal signed three-seam configurations has nonzero \(\rho\) residue modulo
\(D_8=2^{1054}-3^{665}\). There are **zero survivors**. Since the scan includes
letter-invalid configurations, this is stronger than the letter-valid branch
needed by the route.

The primary computation is definition-first: it evaluates the literal
Böhm--Sontacchi numerator under seam moves, without using the candidate D1
collapse.  The \(1328\) signed non-wrap increments are pairwise distinct
modulo \(|D_8|\).  An exact \(2+1\) lookup represents all
\(388\,578\,112=8\binom{664}{3}\) triples not using the wrap seam in
\(877\,812\) queries.  A separate exact formula checks all
\(1\,760\,928=8\binom{664}{2}\) triples using the wrap seam.  These disjoint
censuses sum to \(390\,339\,040\).

## Reduction

Let \(D=D_8\), let \(w=(e_0,\ldots,e_{q-1})\) be the level-\(8\)
standard word, and put
\[
\rho(w)=\sum_{m=0}^{q-1}3^{q-1-m}2^{E_m},
\qquad E_m=\sum_{k<m}e_k .
\]
For a non-wrap seam \(1\le s<q\), moving one unit with sign \(d\)
changes exactly \(E_s\).  Its exact additive contribution is therefore
\[
 z(s,+1)=3^{q-1-s}2^{E_s},\qquad
 z(s,-1)=-3^{q-1-s}2^{E_s-1}.                 \tag{1}
\]
Consequently a triple avoiding the wrap has residue
\[
 \rho(w)+z(s_1,d_1)+z(s_2,d_2)+z(s_3,d_3)\pmod {|D|}.              \tag{2}
\]
The program builds the table
\(\mathcal H(t)=\{(s,d):z(s,d)\equiv t\pmod {|D|\}\).
For each first pair it looks up the unique required third residue and
retains only \(s_3>s_2\).  The strict ordering is bijective with the
unwrapped signed triples, and the independent coverage sum is
\[
\sum_{1\le s_1<s_2<665}8(665-s_2-1)
=8\binom{664}{3}=388\,578\,112.                \tag{3}
\]
No lookup returns an admissible third seam.

For the wrap seam \(q\) with sign \(d\), every noninitial prefix height
changes by \(-d\), whereas the \(m=0\) summand is unchanged.  Writing
\[
 I=3^{q-1},\qquad R=\rho(w)-I,\qquad \lambda_d=2^{-d}\pmod {|D|},
\]
the exact wrap formula is
\[
 \rho(w')\equiv I+\lambda_d
 \bigl(R+z(s_1,d_1)+z(s_2,d_2)\bigr)\pmod {|D|}.                  \tag{4}
\]
The program evaluates (4) on all \(8\binom{664}{2}\) cases.  There are
again zero residues.  Equations (1)--(4) are direct consequences of the
definition of \(\rho\), and \(D\) is odd, so \(2^{-1}\pmod {|D|}\) exists.
All perturbed prefix heights are nonnegative: away from the wrap a height
changes by at most \(-1\); with the wrap it changes by at most \(-2\), while
\(E_1=2\) and \(E_m\ge m\).  Thus every displayed numerator is an integer
even when a perturbed letter is zero or negative.

As an independent semantic check of the \(O(1)\) formulas, the recorded run
directly rebuilds each moved word and reevaluates the defining Horner sum in
\(2003\) deterministic cases, including both wrap signs.  It records zero
mismatches.  This sampling is a check on the implementation; the exhaustive
classification itself rests on the displayed algebra and exact census.

The earlier D1 collapsed scan independently also records zero formal
survivors.  An attempted stronger identity equating its
absolute-coordinate residue to one *fixed* unit times direct \(\rho\) failed
at the wrap seam (`j8_formula_audit_output.json`; the audit driver
`j8_formula_audit.py` exits nonzero as documented).  Lemma AC only asserts
divisibility equivalence after a wrap-dependent unit/shift.  The failed
fixed-unit strengthening is therefore retracted and is not used here.

## Scope and sign-site

This is an exact finite computation, not a uniform theorem and not evidence
for any \(j\ne8\). It uses the all-cyclic absolute-seam convention; the
interior-only standard-cut census is a subset. It proves no descent statement,
no area-4 statement, and no claim about non-convergent cells.

The \(+1\) sign enters the cycle equation through the numerator \(\rho\).
Equations (1), (2), and (4) calculate the exact change in that sign-bearing
numerator.  The decision is modular and exact, not a sign-blind Archimedean
statistic.

## Reproduction and planted controls

From the route directory:

```sh
python3 evidence/j8_area3_kill/j8_direct_rho_scan.py \
  --output evidence/j8_area3_kill/j8_direct_rho_output.json
```

The primary recorded output is `j8_direct_rho_output.json`, with transcript
`j8_direct_rho_run.log`.

All three controls must exit nonzero:

```sh
# Changes the interior base so (1,2,3; +,+,+) is a planted survivor.
python3 evidence/j8_area3_kill/j8_direct_rho_scan.py \
  --mutation planted_hit --output /tmp/j8_direct_planted_hit.json

# Drops the wrap branch; both wrap and total coverage assertions fail.
python3 evidence/j8_area3_kill/j8_direct_rho_scan.py \
  --mutation drop_wrap --output /tmp/j8_direct_drop_wrap.json

# Reverses the +wrap scale; the direct-definition semantic audit fails.
python3 evidence/j8_area3_kill/j8_direct_rho_scan.py \
  --mutation bad_wrap_scale --output /tmp/j8_direct_bad_wrap_scale.json
```
