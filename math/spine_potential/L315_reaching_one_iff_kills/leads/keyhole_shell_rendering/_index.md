---
name: spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering
desc: |
  Open lead (rendering, direction EQUIVALENT): the first tape predicate with
  an exact keyhole-coordinate form. On a spread rung subsequence (lift
  counts growing, each new count below the previous modulus) -- such
  ladders exist unconditionally by density, and the pinned transport spine
  is one at every audited depth -- a 2-adic seed is a natural number
  exactly when its keyhole-visible residue family vanishes at all
  sufficiently deep rungs of that subsequence. Substituting this into the
  kernel-checked tape bridges renders each divergence-side shell's
  integrality content as a condition on what the keyhole reads:
  L529, L527, L528 and the charter conjecture each acquire a keyhole form.
  Only that one predicate is translated -- DIV*, H1 and word-periodicity stay
  word-side, and supplying them is where the difficulty lives. The coordinate
  is the residue family of the rigidity/information-ledger leads, NOT L568's
  windowed coset minimum; nothing here identifies the two. An equivalence,
  never a reduction: no sign information is spent and no shell is killed.
  Tier-0 lead material, author-recorded; a candidate proof awaiting
  adversarial audit.
tags: []
sources: []
status: open
created: 2026-07-31T05:07:58Z
updated: 2026-07-31T05:07:58Z
---

# spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering

[[spine_potential/L315_reaching_one_iff_kills/leads/_index|..]]

[[spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/evidence/_index|evidence/]]: Exact stdlib evidence for the keyhole rendering of integrality: the forward
direction on every admissible pinned-spine rung, tail-zero sets computed
rung by rung, the exhaustive 2^19 converse with no non-integral seed, the
(S) check at every consecutive spine pair, and the spread-ladder existence
certificate -- density windows, the greedy spread ladder, the master
prefix carrying transport, identity and integrality, and the convergent
(T) inequality at every audited record.

***

**Status: open; tier 0.** A candidate rendering awaiting adversarial audit. It
composes the kernel-checked tape bridges with one elementary proposition about
the keyhole reading. It is a coordinate result, not a kill: no windowed
minimum, no TIF\* case, no shell fragment and no Collatz implication is proved
or used.

## Setting

The rung vocabulary is the `keyhole_ladder_rigidity` lead's: rungs
\((A_j,K_j)\) with \(A_1<A_2<\cdots\),
\(D_j=\lvert2^{A_j}-3^{K_j}\rvert\) with \(1<D_j<2^{A_j}\) (so \(D_j\) odd),
and for a 2-adic seed \(\nu\)

\[
 R_j=\nu\bmod 2^{A_j},\qquad
 \widehat X_j=[D_jR_j]_{2^{A_j}},\qquad
 r_j=\widehat X_j\bmod D_j,\qquad
 2^{A_j}=Q_jD_j+S_j .
\]

That lead establishes that \((r_j)_j\) is the exact information content of the
keyhole reading. The tape vocabulary is L601's: \(\nu(w)\in\mathbb Z_2\) is a
parity word's 2-adic seed, and `HasFiniteBinarySupport` says the seed has only
finitely many nonzero binary digits — equivalently, is a natural number.

Say a subsequence \(\mathcal S\) of rungs is **spread** when

- **(T)** \(Q_j\to\infty\) along \(\mathcal S\);
- **(S)** \(Q_{j'}<2^{A_j}\) for consecutive \(j<j'\) in \(\mathcal S\).

## Proposition (integrality is visible to the keyhole)

*For a spread subsequence \(\mathcal S\) and any \(\nu\in\mathbb Z_2\),*

\[
  \nu\in\mathbb N
  \iff
  r_j(\nu)=0\ \text{ for all sufficiently large } j\in\mathcal S .
\]

*Proof.* (\(\Rightarrow\)) Let \(\nu=n\). By (T) choose \(J\) with \(Q_j\ge n\)
for \(j\in\mathcal S\), \(j\ge J\). An odd \(D_j>1\) does not divide
\(2^{A_j}\), so \(S_j>0\) and \(D_jn\le D_jQ_j=2^{A_j}-S_j<2^{A_j}\). Hence
\(\widehat X_j=[D_jn]_{2^{A_j}}=D_jn\), so \(r_j=D_jn\bmod D_j=0\).

(\(\Leftarrow\)) Suppose \(r_j(\nu)=0\) for \(j\in\mathcal S\), \(j\ge J\).
Then \(D_j\mid\widehat X_j\), so \(\widehat X_j=i_jD_j\) with \(0\le i_j\le
Q_j\) — these are exactly the multiples of \(D_j\) below \(2^{A_j}\). Since
\(D_j\) is invertible modulo \(2^{A_j}\),
\(R_j\equiv\widehat X_jD_j^{-1}\equiv i_j\), and \(i_j\le Q_j<2^{A_j}\) gives
\(\nu\equiv i_j\pmod{2^{A_j}}\). For consecutive \(j<j'\) in the tail,
\(i_{j'}\equiv i_j\pmod{2^{A_j}}\) with \(i_j\le Q_j<2^{A_j}\) and
\(i_{j'}\le Q_{j'}<2^{A_j}\) by (S), so \(i_{j'}=i_j\). All the \(i_j\)
coincide with one natural \(n\), and \(\nu\equiv n\pmod{2^{A_j}}\) with
\(A_j\to\infty\) forces \(\nu=n\). \(\square\)

The proof also shows the common value \(i_j\) **is** \(n\) — but \(i_j\) is the
lift index, which the keyhole does not read. So a spread subsequence detects
*that* a seed is an integer and not *which* integer. Identity is read on the
opposite kind of rung: see `keyhole_ladder_rigidity`, where tight rungs
(\(Q_j=1\)) make the residue family faithful. A ladder that interleaves the two
carries both readings on disjoint subsequences, and any statement posed on it
must name which subsequence it uses.

## Spread ladders exist

The Proposition is not conditional on an unverifiable ladder: spread
subsequences are unconditionally available, at every height, by density.
Only an *upper* bound on \(\lvert2^{A}-3^{K}\rvert\) ever enters; no
effective lower bound and no irrationality measure is invoked anywhere in
this section.

**Theorem (density of moderate rungs).** *For every \(n\ge2\) there are
infinitely many \(K\) such that, taking \(A\) least with \(2^{A}>3^{K}\),
the rung \((A,K)\) is admissible with \(Q=\lfloor2^{A}/D\rfloor\in[n,4n]\).*

*Proof.* Write \(\alpha=\log_23\), irrational since no power of \(2\) is a
power of \(3\), and \(x=2^{A}/3^{K}\in(1,2)\) (strict: \(3^{K}\) is odd).
Then \(D=2^{A}-3^{K}=3^{K}(x-1)\) and \(Q=\lfloor x/(x-1)\rfloor\). The map
\(x\mapsto x/(x-1)\) is decreasing on \((1,2)\), and
\(x\in\bigl(1+\tfrac1{4n-1},\,1+\tfrac1{n-1}\bigr)\) forces
\(x/(x-1)\in(n,4n)\), hence \(Q\in[n,4n]\). Since \(A\) is least,
\(A-K\alpha=1-\{K\alpha\}\), so \(x=2^{1-\{K\alpha\}}\) and the displayed
window for \(x\) is a nonempty open window for \(\{K\alpha\}\) inside
\((0,1)\). By Kronecker's theorem the parts \(\{K\alpha\}\) are dense in
\([0,1)\), so infinitely many \(K\) land in the window; all but finitely
many give \(D>1\) (from \(D>3^{K}/(4n-1)\)), \(D\) is odd always, and the
heights are cofinal because \(A\) strictly increases with \(K\). \(\square\)

**Corollary (spread ladders, constructively).** Choosing such rungs greedily
with targets \(n_m=m+1\) and strictly increasing heights yields an
admissible ladder with \(Q_m\ge m+1\) — (T) — while every later lift count
is bounded by \(4n_{m+1}\), polynomial against the exponentially growing
moduli, so (S) and (LC) hold at every junction (and can always be arranged,
since rungs are available above any prescribed height). Because of that
same freedom, a spread subsequence can be interleaved into any admissible
ladder prefix. In particular one admissible ladder satisfying (LC) can
contain the whole pinned transport spine, infinitely many tight rungs, and
a spread subsequence: on a single ladder the keyhole reading then carries
the transport geometry, identity on \(\mathbb Z_2\setminus\{0\}\) (the
rigidity lead's Question-3 optimum — added rungs only shrink fibers), and
the integrality rendering above. A `Collatz ⟺ keyhole` statement may
therefore demand all three of its ladder without loss.

**The convergents themselves satisfy (T), elementarily.** For consecutive
convergents \(p_i/q_i,\ p_{i+1}/q_{i+1}\) of \(\alpha\), the classical
inequality \(\delta_i:=\lvert q_i\alpha-p_i\rvert<1/q_{i+1}\) upper-bounds
the conductor: \(D_i=2^{p_i}\lvert1-2^{\pm\delta_i}\rvert\), and
\(2^{\delta}-1\le2\delta\ln2\) together with \(1-2^{-\delta}\le\delta\ln2\)
for \(0\le\delta\le1\) give \(D_i<2^{p_i}\cdot2\ln2/q_{i+1}\), so
\(Q_i>q_{i+1}/(2\ln2)-1\to\infty\). (S) between consecutive convergents is
the opposite side: it needs an upper bound on \(q_{i+2}\) against
\(2^{p_i}\), which is what an effective irrationality measure for
\(\log_23\) would supply; no elementary route is known and none is invoked
here — at every audited record it holds with enormous margin. The density
construction above needs neither side.

## Corollary (the shells in keyhole form)

Write \(\mathrm{KR}(w)=(r_j(\nu(w)))_{j\in\mathcal S}\) for a spread
\(\mathcal S\). Substituting the Proposition into the kernel-checked tape
bridges gives:

| shell | keyhole form |
|---|---|
| [[spine_potential/L529_no_divergent_orbit/_index\|L529]] | every DIV\* word has \(\mathrm{KR}(w)\) not eventually zero |
| [[spine_potential/L527_g1_tower_kill/_index\|L527]] | every H1 word has \(\mathrm{KR}(w)\) not eventually zero |
| [[spine_potential/L528_g2_prime_top_density_kill/_index\|L528]] | every DIV\* word with \(\mathrm{KR}(w)\) eventually zero satisfies H1 |
| charter conjecture | `L526TapeForm` and: every DIV\* word has \(\mathrm{KR}(w)\) not eventually zero |

Each row is an equivalence. The bridges supplying them are
[[spine_potential/L685_tape_form_divergence_shell/_index|L685]],
[[spine_potential/L687_tape_form_g1_horn_minimal/_index|L687]],
[[spine_potential/L686_tape_form_g2p_horn/_index|L686]] and
[[spine_potential/L689_tape_form_conjecture/_index|L689]]; their tiers are read
live and this lead inherits their standing, never exceeding it.

`L526TapeForm` survives the keyhole's one unavoidable collision harmlessly: the
seeds \(0\) and \(1\) always share a residue family, but that statement's
hypothesis already restricts to \(n\ge1\) and its conclusion already permits
\(n=1\).

## Scope and sign-site

Only the integrality predicate is rendered. DIV\*, H1 and word-periodicity
remain conditions on the word with no keyhole form, and supplying them is the
work this lead does **not** do — it is where the difficulty lives.

The coordinate is the residue family of the rigidity and information-ledger
leads (small-representative events at S-unit conductors), **not** L568's
windowed coset-minimum coordinate; no identification between them is asserted
or used. The Collatz \(+1\) enters the surrounding bridge through L601's
cylinder carry and the seed recurrence
\(\nu(\operatorname{tail}w)=T(\nu(w))\); the Proposition is sign-blind and
spends nothing there, so these renderings license no cycle kill, no divergence
kill and no charter conclusion. A consumer must spend the sign-site itself.

## How to verify

```sh
python3 evidence/main.py
```

Exact integers, stdlib only. The forward direction is checked on every
admissible rung of the pinned transport spine; the tail-zero sets are computed
rung by rung and shown to be exactly the initial segments
\(\{0,\dots,\min_jQ_j\}\) of \(\mathbb N\); and the converse is checked
exhaustively over all \(2^{19}\) seeds on \((5,3),(8,5),(19,12)\), where the
all-zero fiber is exactly \(\{0,\dots,6\}\) and no non-integral seed appears.

```sh
python3 evidence/spread_ladders_exist.py
```

certifies the spread section: the density windows are inhabited for every
target \(n\le64\) and recur; the greedy ladder is admissible with
(T)-growth, (S) and (LC) at every junction; the master prefix — tight rungs,
the pinned spine, and spread rungs in one ladder — passes (LC) at every
junction with its spread tail's zero-residue naturals exactly
\(\{0,\dots,\min_jQ_j\}\); and the approximation records \(K\le700\) are
found by exact ratio comparison with \(Q_i>q_{i+1}/2-1\) at every admissible
record.

The lift counts along the pinned spine are \(7,20,74,88,479,108\) — **not
monotone**, because the spine mixes convergents with semiconvergents — so no
finite table establishes (T) for a ladder's infinite continuation. What is
established is above: the convergent subsequence satisfies (T)
unconditionally, and spread ladders exist unconditionally. No effective
irrationality measure is invoked anywhere.

## Classical-contact and dependencies

The 2-adic conjugacy is classical and attributed on L601's card; no novelty is
claimed for it. The two-sided convergent inequalities and Kronecker's density
theorem are classical. The corpus-local content is the rendering itself: that
the tape's integrality predicate is exactly the tail-vanishing of the keyhole
residue family on a spread subsequence, that spread ladders are
unconditionally available and interleave freely with the tight and transport
rungs, and the four shell forms that follow.

## What would upgrade it

1. Independent adversarial audit of the Proposition, the spread-existence
   construction, and the four substitutions.
2. Kernelization: the Proposition is elementary and quantifier-clean, and its
   single-rung ingredients are already kernel-shaped (see
   `keyhole_ladder_rigidity`).
3. **The real target:** a keyhole rendering of DIV\* or of H1. Integrality was
   the tractable predicate; a rendering of either divergence condition would
   put a whole shell on the keyhole surface, and is the only test of whether
   this rendering earns its keep.
