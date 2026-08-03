---
name: spine_potential/L315_reaching_one_iff_kills/leads/anchor_horn_split
desc: |
  The anchor block profile IS the checkpoint-depth sequence
  (d_{j+1} = v_2(x_{r_j}+1)), so D3, pdVal, IsPd and every checkpoint
  depth are functions of the block word alone, with an explicit
  block-coordinate D3 formula.  Consequences: the anchor card's retired
  H2_V clause is exactly the one-step present-domination inequality with
  the varying depth capped by a uniform V (its coverage gap is thereby
  explained: the gap word (j,1) is H1-shaped, and no V repairs it —
  though the cofinal H2_V word class is NOT contained in the H2/L528
  horn, by an explicit eligible counterexample word); and K_A splits per
  shell: K_C <=> L526, K_A^{H1} <=> L527, K_A^{H2} <=> L528, each at the
  parent card's candidate standing, giving a shell-by-shell orbit-free
  rendering in the anchor coordinate without the tape bridge.  Tier-0
  author-recorded; candidate proofs awaiting adversarial audit.
tags: []
sources: []
status: open
created: 2026-08-01T09:16:57Z
updated: 2026-08-01T09:16:57Z
---

# spine_potential/L315_reaching_one_iff_kills/leads/anchor_horn_split

[[spine_potential/L315_reaching_one_iff_kills/leads/_index|..]]

[[spine_potential/L315_reaching_one_iff_kills/leads/anchor_horn_split/evidence/_index|evidence/]]: Exit-bound stdlib evidence: Prop 1 across ten seeds (block/depth
identity), Prop 2 at 36 anchors (kernel-definition D3/IsPd against the
block formulas, both truth values present), the Prop 3 algebraic
identification with the retired clause's failure indices on the gap
word, and the horn-containment counterexample word checked eligible,
H2_V-cofinal, and pd-free.  Any mismatch exits nonzero.

***

**Status: open; tier 0. Outcome: candidate proof awaiting adversarial
audit** (Propositions 1–3, Corollary 4, Theorem 5), with **computational
or numerical evidence (exact finite computation)** for the finite
checks.  Nothing here is verified, and no tier is promoted.

## 0. What this adds

The
[[spine_potential/L315_reaching_one_iff_kills/leads/anchor_coordinate_sufficiency/_index|anchor coordinate card]]
proves \(K_A\wedge K_C\Longleftrightarrow\mathrm{CollatzConjectureC}\)
at candidate standing and records that its retired \(H2_V\) clause had
no coverage of the complementary L527 horn, exhibited by the abstract
word \((d_j,g_j)=(j,1)\).  It treats that gap as an *observed* fact and
states that "no property of the pd predicate is needed."

This lead shows the pd predicate is **already present** in the block
coordinate — the block profile *is* the checkpoint-depth sequence — and
draws three consequences: an explicit \(D3\) formula in block
coordinates, an exact identification of the retired \(H2_V\) clause as
the one-step present-domination inequality with the depth capped, and a
**per-shell split of \(K_A\) into \(K_A^{H1}\Longleftrightarrow L527\)
and \(K_A^{H2}\Longleftrightarrow L528\)**.

Vocabulary is the kernel's, read from
`lean/Collatz/SpinePotential/L527_G1TowerKill/Statement.lean`:
\(d3Term(x,k)=3\,v_2(T^k(x)+1)-2k\); \(d3(x)=\max_k d3Term(x,k)\)
(attained, by `d3_isGreatest`); \(pdVal(x)=3\,v_2(x+1)\);
\(IsPd(x)\Longleftrightarrow d3(x)=pdVal(x)\); the checkpoint depth of
\(x\) is \(v_2(x+1)\).  Block words are the anchor card's (1):
\(W=((d_1,g_1),(d_2,g_2),\ldots)\) with \(d_j,g_j\ge1\),
\(D_j=\sum_{i\le j}d_i\), \(N_j=\sum_{i\le j}(d_i+g_i)\), anchors
\(x_{r_j}\) the value closing block \(j\).

A complementary rendering of the shells in the tape/residue-family
coordinate is
[[spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/_index|keyhole_shell_rendering]];
the two coordinates are distinct, and the split here needs no unbounded
reading tail.

## 1. Proposition 1 (the block profile is the depth sequence)

For a positive orbit decomposed into blocks from an odd opening anchor,

\[
 d_{j+1} = v_2(x_{r_j}+1) \quad\text{for every } j\ge0,
\]

with \(x_{r_0}\) the opening anchor.

*Candidate proof.*  For odd \(x\), \(T(x)+1=(3x+1)/2+1=(3/2)(x+1)\), and
\(3\) is odd, so \(v_2(T(x)+1)=v_2(x+1)-1\).  A value \(y\) is odd iff
\(v_2(y+1)\ge1\).  So from odd \(x\) with \(v=v_2(x+1)\ge1\), the
iterates \(T^i(x)\) for \(i<v\) have depth \(v-i\ge1\) and are odd,
while \(T^v(x)\) has depth \(0\) and is even.  Hence exactly \(v\)
consecutive odd shortcut steps open the block. \(\square\)

*Novelty, stated honestly.*  The underlying fact — an odd \(x\) runs
exactly \(v_2(x+1)\) consecutive odd shortcut steps — is elementary and
standard in the \(3x+1\) literature (it is the \((x+1)\)-clock reading
behind Terras-style parity analysis).  What is new here is the
**identification with the anchor card's \(d_j\)**: that card uses
\(v_2(x+1)<\infty\) only once (its §3), and only to argue that the
anchor stream is infinite.  It never says \(d_{j+1}\) *is* the
checkpoint depth.  Everything below depends on that identification.

## 2. Proposition 2 (D3 and IsPd in block coordinates)

Let \(x=x_{r_j}\) be an anchor.  Then the \(d3\) maximum is attained at
an anchor, and

\[
 D3(x_{r_j}) = \max_{j'\ge j}\bigl[\,3d_{j'+1}-2(N_{j'}-N_j)\,\bigr],
\]

so that

\[
 IsPd(x_{r_j}) \Longleftrightarrow \forall j'>j:\;
 3d_{j'+1}\le 3d_{j+1}+2(N_{j'}-N_j).
\]

More generally, for the interior of block \(j+1\):

* at odd-run offset \(i\) (\(0\le i<d_{j+1}\)), the depth is
  \(d_{j+1}-i\) and \(IsPd\Longleftrightarrow\forall j'>j:\;
  3d_{j'+1}\le 3d_{j+1}+2(N_{j'}-N_j)-5i\);
* at even-run offset \(i\) (\(d_{j+1}\le i<d_{j+1}+g_{j+1}\)), the depth
  is \(0\) and \(IsPd\Longleftrightarrow\forall j'>j:\;
  3d_{j'+1}\le 2(N_{j'}-N_j-i)\).

*Candidate proof.*  Enumerate \(d3Term(x,k)=3v_2(T^k(x)+1)-2k\) by
position.  Inside an odd run at offset \(i\) from that run's start,
Proposition 1 gives depth (run length) \(-\,i\), so the term is
\(3(\text{run length})-5i\), decreasing in \(i\): the run's opening
dominates its interior.  At an even-run position the value is even, so
\(v_2(\cdot+1)=0\) and the term is \(-2k<0\) for \(k\ge1\), while the
\(k=0\) term at an odd position is \(\ge3>0\); even positions never
dominate.  Hence the maximum over all \(k\) is the maximum over run
openings, i.e. over anchors, which is the displayed formula.  \(IsPd\)
is that maximum equalling the \(k=0\) term.  The two interior cases
repeat the computation with the base point moved.  Attainment and
finiteness of the maximum are L527's `d3_isGreatest` and
`d3Term_le_bound`; they are cited, not reproved. \(\square\)

**Consequence used throughout:** \(D3\), \(pdVal\), \(IsPd\) and the
checkpoint depth at *every* orbit time are functions of the block
profile \((d_i,g_i)\) alone.  The pd/depth vocabulary is therefore
intrinsic to the abstract block word — no seed, no orbit value, is
needed to evaluate it.

## 3. Proposition 3 (what the retired H2_V clause actually was)

Specialising Proposition 2 to consecutive anchors (\(j'=j+1\)) and
reindexing, present-domination at anchor \(j\) requires

\[
 3d_{j+1}\le 5d_j+2g_j .
\]

The anchor card's retired clause (its §5) is

\[
 3d_{j+1}\le 5V+2g_j \quad\text{(cofinally, for some fixed } V\ge0).
\]

**\(H2_V\) is exactly the one-step present-domination inequality with
the varying depth \(d_j\) replaced by a uniform constant \(V\).**

Two consequences:

1. The exhibited gap word \((d_j,g_j)=(j,1)\) has \(d_j=j\to\infty\):
   every anchor is pd (the future terms \(3(j'+1)\) lose to the
   quadratic gap \(2(N_{j'}-N_j)\)) and the pd depths tend to infinity,
   so it is an **H1/L527-class word**, while
   \(3d_{j+1}=3(j+1)>5V+2\) eventually for every fixed \(V\).  So the
   coverage gap is not an accident of the inequality's constants — no
   choice of \(V\) repairs it.  The card's observed gap becomes an
   explained one.
2. **The containment does NOT hold in the other direction: the cofinal
   \(H2_V\) word class is not contained in the H2/L528 horn.**  The
   eligible word \(g_j=1\) for all \(j\), \(d_j=1\) for odd \(j\),
   \(d_j=4^{j/2}\) for even \(j\) satisfies \(H2_V\) cofinally at
   \(V=1\) (at every even \(j\), \(3d_{j+1}=3\le2g_j+5=7\)), yet it has
   **no pd position at all**: from any fixed position, the term at big
   block \(2m\) is at least \(3\cdot4^m-2\bigl((4^m-4)/3+3m\bigr)\to
   (7/3)\cdot4^m\to\infty\), so the \(d3\) terms are unbounded and never
   equal any fixed \(pdVal\).  With no pd times,
   \(PdDepthsTendToInfinity\) holds vacuously (H1 class) and
   \(BoundedDepthSubsequence\) fails.  (Unbounded \(d3\) terms also mean
   no positive integer orbit realizes this word — realizable profiles
   have \(d3\) attained, by L527's `d3_isGreatest` — so the failure is a
   fact about the clause's abstract word class, which is exactly where
   \(H2_V\) is quantified.)  The name \(H2\) records L647's usage on its
   corner class, not a horn containment.

## 4. Corollary 4 (even-run pd times force the H2 horn)

By Proposition 2 an even-run pd time has checkpoint depth \(0\).  So an
orbit with infinitely many even-run pd times fails
\(PdDepthsTendToInfinity\) (take \(V=0\)) and satisfies
\(BoundedDepthSubsequence\) with \(V=0\): it lies in the H2/L528 horn.
A block-coordinate criterion for such a time at even-run offset \(i\)
from anchor \(j\) is \(\forall j'>j:\;3d_{j'+1}\le2(N_{j'}-N_j-i)\).

## 5. Theorem 5 (the per-shell split of K_A)

Since \(PdDepthsTendToInfinity\) and \(BoundedDepthSubsequence\) are
exact negations (Lemma I of the anchor card, checked against the kernel
definitions), and since by Proposition 2 both are functions of the block
profile alone, every block word lies in exactly one horn class.  Define,
on the anchor card's eligible word class (\(R_j\to\infty\) and
\(\sum_j R_j^{-1}<\infty\)):

* \(K_A^{H1}\): every eligible **H1-class** block word has
  \(\Phi_j\to\infty\);
* \(K_A^{H2}\): every eligible **H2-class** block word has
  \(\Phi_j\to\infty\).

Then \(K_A\Longleftrightarrow K_A^{H1}\wedge K_A^{H2}\), and at the
anchor card's own candidate standing:

\[
 K_A^{H1}\Longleftrightarrow L527
 \qquad\text{and}\qquad
 K_A^{H2}\Longleftrightarrow L528 .
\]

*Candidate proof.*  Fix a horn \(H\in\{H1,H2\}\) and let \(S_H\) be the
shell it names.

(\(\Rightarrow\))  Let \(n\) have a divergent orbit realizing \(H\).
Lemma F of the anchor card supplies its block word \(W\), eligible, and
by Proposition 2 \(W\)'s horn class is \(H\) (the horn is computed from
the profile, and both horn predicates are tail properties, so discarding
Lemma F's finite opening even segment does not change the class).
\(K_A^{H}\) gives \(\Phi_j\to\infty\); Lemma B1 gives
\(\Phi_j<(n+1)P_\infty\).  Contradiction, so no such orbit exists —
which is \(S_H\).

(\(\Leftarrow\))  Assume \(S_H\), and let \(W\) be an eligible
\(H\)-class word with \(\Phi_j\not\to\infty\).  Lemma G supplies a
positive integer \(\nu\ge1\) realizing \(W\) whose orbit diverges.  Its
horn class is \(W\)'s, namely \(H\).  So a divergent positive orbit
realizes \(H\), contradicting \(S_H\).  Hence
\(\Phi_j\to\infty\). \(\square\)

Combining with \(K_C\Longleftrightarrow L526\) (the anchor card's
Lemma H) and L315 (proved, tier 2), the anchor coordinate carries a
**shell-by-shell** rendering:

| shell | orbit-free anchor-coordinate statement | standing |
| --- | --- | --- |
| L526 (G0, cycles) | \(K_C\) | candidate proof (anchor card Lemma H) |
| L527 (G1 tower horn) | \(K_A^{H1}\) | candidate proof (Thm 5) |
| L528 (G2′ top-density horn) | \(K_A^{H2}\) | candidate proof (Thm 5) |

with \(K_C\wedge K_A^{H1}\wedge K_A^{H2}\Longleftrightarrow
\mathrm{CollatzConjectureC}\), refining the anchor card's unsplit
\(K_{\rm anchor}\Longleftrightarrow\mathrm{CollatzConjectureC}\).

## 6. Exact scope and what this does not do

* Nothing above decides \(K_A\), \(K_C\), \(K_A^{H1}\), \(K_A^{H2}\), or
  any shell.  The split is a **refinement of the certificate**, not
  progress on a truth cell.  Deciding \(K_A^{H1}\) is deciding L527; §10
  item 2 of the anchor card applies verbatim.
* The anchor card Theorem's dependencies carry over unchanged:
  **L325 (tier 1)** and **L647's MASTER (tier 1)** are load-bearing
  through Lemmas F and B1, so Theorem 5 stands at tier-1-dependent
  candidate standing, never above it.  L260, L315, L683 (tier 2) are the
  tier-2 rows.
* CV1 respected: no anchored effective-engine input anywhere.
* No L601 / L684–L689 dependency: Props 1–3 are finite \(v_2\)
  arithmetic on the block profile, and Theorem 5 reuses only the anchor
  card's lemmas.  Not WAIT-blocked.
* Proposition 1's underlying arithmetic is standard; §1 says so.

## 7. Kernel routing

Props 1–3 and Cor 4 are **kernel-shaped now**: they are finite \(v_2\)
identities plus a case split over block positions, stated in vocabulary
L527's `Statement.lean` already defines (`d3`, `d3Term`, `pdVal`,
`IsPd`).  They need no new imports and no WAIT-blocked row.
Proposition 2 in particular is the natural first kernel target here —
it is what makes \(IsPd\) computable from a block profile, and every
later statement uses it.

Theorem 5 inherits the anchor card's blocker: it is kernel-shaped only
after L325's scale identity and L647's MASTER are internalized.

## 8. How to verify

```sh
python3 evidence/main.py
```

Stdlib-only; **exits nonzero on any mismatch** (the checks gate the exit
code).  It checks: Prop 1 over 12 blocks each of ten seeds; Prop 2 at 36
anchors — \(D3\) from the kernel definition by a rigorous truncation
(\(K=13\,\mathrm{bitlen}(x+1)+10\), justified in the source from
\(2^m(T^mx+1)\le3^m(x+1)\)) against the block formula, and \(IsPd\) from
the kernel definition against the block-combinatorial criterion, with
both truth values present; the Prop 3 algebraic identification with the
\((j,1)\) word's first \(H2_V\) failure indices at \(V=0,3,23,100\); and
§3 consequence 2's counterexample word — eligibility by the exact
rational-exponent bound \(3^{12}>2^{19}\), \(H2_V\) at \(V=1\) at every
even index in the horizon, and no pd position (anchor, deepest odd
offset, and first even offset all witnessed non-pd, with witness margins
growing along both parities).
