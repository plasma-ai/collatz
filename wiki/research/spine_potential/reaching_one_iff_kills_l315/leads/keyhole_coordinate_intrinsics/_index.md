---
name: research/spine_potential/reaching_one_iff_kills_l315/leads/keyhole_coordinate_intrinsics
desc: |
  Tier-0 lead: what the tight keyhole coordinate is, intrinsically.
  Valid tight coordinate sequences are cut out of the raw product of
  residue rings by O(1)-decidable conditions mentioning at most two
  rungs, so a keyhole-side statement need not quantify over the seed
  map's image. The rung (A,0) attains the raw-window ladder optimum
  but the K >= 1 definition excludes it. Near-injectivity is exactly
  Q = 1; the pinned transport spine has Q from 6 to 478, so no such
  decoder exists there.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T07:55:46Z
updated: 2026-10-07T22:47:23Z
---

# research/spine_potential/reaching_one_iff_kills_l315/leads/keyhole_coordinate_intrinsics

[[research/spine_potential/reaching_one_iff_kills_l315/leads/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/leads/keyhole_coordinate_intrinsics/evidence/_index|evidence/]]: Exact stdlib certificates for the intrinsics lead: the (A,0) single-rung
optimum exhaustively with its closed form, the O(1) two-rung fiber formula
against brute force including unrealized readings, soundness and exact
completeness of the intrinsic (a)+(b) test, the adjacent-collision count
2^A - D at every rung in range with 1 < D < 2^A, and the tight and lossy
Q = floor(2^A/D) checks, with a planted-mutation audit that must fail
closed.

***

**Status: open; tier 0.** Author-recorded candidate material awaiting
adversarial audit. Nothing here kills a shell, spends the sign, or advances
TIF\*/L527; it is coordinate mathematics on the rigidity surface.

This lead answers three questions the keyhole shell rendering and keyhole
ladder rigidity leads leave open, in the vocabulary those leads fix; both are
filed as derivation packages, of
[[theory/spine_potential/L692_two_rung_decoder/derivation/_index|L692]] and
[[theory/spine_potential/L690_keyhole_ladder_rigidity/derivation/_index|L690]]:
rungs \((A_j,K_j)\) with \(A_1<A_2<\cdots\) and \(D_j=\lvert
2^{A_j}-3^{K_j}\rvert\), \(1<D_j<2^{A_j}\); \(R_j=\nu\bmod 2^{A_j}\);
\(\widehat X_j=[D_jR_j]_{2^{A_j}}\); \(r_j=\widehat X_j\bmod D_j\);
\(Q_j=\lfloor 2^{A_j}/D_j\rfloor\); tight means \(Q_j=1\).

## 1. The ladder optimum is attained by one rung per height

**Proposition.** For every \(A\ge2\) the rung \((A,0)\) — conductor
\(D=2^A-1\) — satisfies the raw window constraints (odd, \(1<D<2^A\)) and is
tight (\(2^{A-1}<D\), so \(Q=1\)) — NOT admissible under the rung definition
of record, which carries \(K_j\ge1\) (the ruling below) — and

\[
r_{A,0}(R)=
\begin{cases}
0,&R\in\{0,1\},\\
2^A-R,&2\le R<2^A .
\end{cases}
\]

Its fibers at height \(A\) are therefore exactly the singletons together with
the universal pair \(\{0,1\}\), which Proposition (i) of the L690
derivation shows no admissible rung can separate.

*Proof.* \(\widehat X_{A,0}(R)=[(2^A-1)R]_{2^A}=[-R]_{2^A}\), which is \(0\)
at \(R=0\) and \(2^A-R\) for \(1\le R<2^A\). Reducing modulo \(D=2^A-1\):
\(R=0\) gives \(0\); \(R=1\) gives \(\widehat X=D\equiv0\); for \(R\ge2\),
\(\widehat X=2^A-R\in[1,2^A-2]\subset[0,D)\), so \(r=2^A-R\). That map is
injective on \([2,2^A)\) and never takes the value \(0\). \(\square\)

Taking heights strictly increasing, the single-rung family
\(\{(A,0)\}_{A\in\mathcal A}\) satisfies the raw window constraints and (LC)
(tightness gives \(\ell\le Q+1=2\), so \(\ell_j+\ell_{j+1}-2\le2<2^{A_j}\)),
and is faithful on \(\mathbb Z_2\setminus\{0\}\) — a bookkeeping family
outside the admissible class of record.

**Consequence, stated as a dichotomy.** Either the Question-3 optimum is
attained by one rung per height — so \(L^{*}\) and any two-rung anchor
construction are non-minimal and should say so — or the intended rung definition
requires \(K_j\ge1\), in which case the rung definition and every executed
admissibility test must carry that constraint, since the window constraints
\(1<D_j<2^{A_j}\) alone admit \(K=0\). The ruling of record takes the second
horn: the rung definition carries \(K_j\ge1\) — the L690 derivation's Setting
and both executed admissibility tests (`admissible` in
`wiki/theory/spine_potential/L692_two_rung_decoder/derivation/evidence/main.py`
and in `spread_ladders_exist.py` beside it) state it — because \(K=0\) carries
no 2-versus-3 content (the scope note below); the \((A,0)\) family stays on
this page as the bookkeeping exhibit.

**Scope.** \(K=0\) carries no 2-versus-3 content: \(r_{A,0}\) is the seed
residue negated and read in \(\mathbb Z/(2^A-1)\). The proposition therefore
sharpens the *bookkeeping* of the optimum, never the keyhole geometry. Its
real content is §3.

## 2. An intrinsic characterization of the valid tight coordinates

Fix the anchor \((4,3)\) and an unbounded \(\mathcal A=\{A_1<A_2<\cdots\}
\subseteq\{5,6,\ldots\}\). For a raw residue sequence
\(\rho=(\rho_4,(\rho_A)_{A\in\mathcal A})\in
\mathbb Z/11\times\prod_A\mathbb Z/(2^A-3)\) put

\[
F_A(\rho)=\{R\in[0,2^A):r_{4,3}(R)=\rho_4,\ r_{A,1}(R)=\rho_A\},
\qquad
\delta_A(\rho)=\min F_A(\rho).
\]

**Theorem.** \(\rho\) is the tight coordinate of some \(z\in\mathbb Z_2\) if
and only if

- **(a)** \(F_A(\rho)\ne\emptyset\) for every \(A\in\mathcal A\), and
- **(b)** \(\delta_{A_{i+1}}(\rho)\bmod 2^{A_i}\in F_{A_i}(\rho)\) for every
  \(i\).

*Proof.* (\(\Rightarrow\)) With \(\rho\) the coordinate of \(z\):
\(z\bmod2^A\in F_A\), giving (a). For (b), the two-rung fiber theorem makes
\(F_{A'}\) either \(\{z\bmod2^{A'}\}\) or \(\{0,1\}\). In the first case
\(\delta_{A'}=z\bmod2^{A'}\) reduces to \(z\bmod2^{A}\in F_A\). In the second,
\(\delta_{A'}=0\), and \(z\bmod2^{A'}\in\{0,1\}\) forces \(z\bmod2^{A}\in
\{0,1\}\), so \(\rho_A=r_{A,1}(0)=0\) and \(\rho_4=r_{4,3}(0)=0\), whence
\(0\in F_A\).

(\(\Leftarrow\)) Assume (a) and (b). Reduction modulo \(2^{A_i}\) maps
\(F_{A_{i+1}}\) into \(F_{A_i}\): if \(F_{A_{i+1}}\) is a singleton this is
(b); if \(F_{A_{i+1}}=\{0,1\}\) then \(\delta_{A_{i+1}}=0\) and (b) gives
\(0\in F_{A_i}\), and since the two-rung reading
\(\kappa_{A_i}=(r_{4,3},r_{A_i,1})\) of L692 has
\(\kappa_{A_i}(0)=\kappa_{A_i}(1)\) the fiber
\(F_{A_i}\) contains \(1\) as well, so \(F_{A_i}=\{0,1\}\) and both elements
reduce into it. Thus \((F_{A_i})\) with these maps is an inverse system of
nonempty finite sets over a countable chain, and its inverse limit is
nonempty (the stable images \(\bigcap_{j>i}\operatorname{im}(F_{A_j}\to
F_{A_i})\) are nonempty — a decreasing chain of nonempty finite sets
stabilizes — and the system restricted to them is surjective, so a
compatible thread can be chosen successively). Any element
\((R_i)_i\) satisfies \(R_{i+1}\equiv R_i\pmod{2^{A_i}}\) with
\(A_i\to\infty\), so it determines a unique \(z\in\mathbb Z_2\) with
\(z\equiv R_i\pmod{2^{A_i}}\); then \(r_{A_i,1}(z)=\rho_{A_i}\) and
\(r_{4,3}(z)=r_{4,3}(R_1)=\rho_4\) since \(A_1\ge5>4\). \(\square\)

**Effectivity.** \(F_A(\rho)\) needs no \(2^A\) search. With \(D=2^A-3\) and
\(R:=\rho_A D^{-1}\bmod 2^A\), the only canonical
numerators in \([0,2^A)\) congruent to \(\rho_A\) modulo \(D\) are \(\rho_A\)
and — exactly when \(\rho_A<3\) — \(\rho_A+D\); these pull back to the seeds
\(R\) and \(R+1\). So \(F_A(\rho)\) is that at-most-two-element set filtered
by \(r_{4,3}=\rho_4\), and every clause of (a)–(b) is decidable in \(O(1)\)
big-integer operations while mentioning at most two rungs.

**Why (b) is a membership and not a congruence.** The tempting form
"\(\delta_{A'}\equiv\delta_A\pmod{2^A}\)" is **false**: for \(z=2^A+1\) one
has \(\delta_A=0\) while \(\delta_{A'}\equiv1\pmod{2^A}\) at every higher
rung. The certificate beside this page exercises \(z=2^{11}+1\) and
\(z=2^{16}+1\) for exactly this reason.

**Consequence.** A keyhole-side statement need not quantify over "the image of
the seed map": it may quantify over raw residue sequences subject to (a)–(b).
This removes the *reference* to \(\mathbb Z_2\) from the coordinate side. It
does not remove the *information* — clause (b) says precisely that the
decoded prefixes nest — so it is an axiomatization of the coordinate domain,
never a reduction in difficulty.

## 3. Where the near-injectivity regime is, and where the keyhole is

**Proposition.** At any admissible rung \((A,K)\), the number of
\(z\in\mathbb Z/2^A\) with \(r_{A,K}(z+1)=r_{A,K}(z)\) is exactly
\(S=2^A-D_{A,K}\).

*Proof.* By the single-rung translate criterion (iii) of the L690
derivation, \(r(z+1)=r(z)\) iff \(\widehat X(z)<2^A-D=S\), and
\(\widehat X\) is a bijection of \(\mathbb Z/2^A\). \(\square\)

Every rung used by any decoder construction on this surface is tight,
\(Q=1\), where the window discards at most one bit. The pinned transport
spine is the opposite extreme:

| rung | (5,3) | (8,5) | (19,12) | (27,17) | (46,29) | (65,41) | (84,53) | (149,94) |
|------|------|------|------|------|------|------|------|------|
| \(Q\) | 6 | 19 | 73 | 26 | 40 | 87 | 478 | 107 |

(consistent with the lift-count bounds
\(\lceil2^A/D\rceil=Q+1\) of the L690 derivation, \(7,20,74,\ldots\) along
the spine; at \((5,3),(8,5),(19,12),(65,41),(84,53),(149,94)\) they are
\(7,20,74,88,479,108\)).

**The reading this forces.** An exact coordinate rendering of a tape
predicate is available on the tight subsequence *because* the tight
subsequence is the near-lossless regime. The windowed coset-minimum geometry
lives where \(Q\gg1\), and there no rung-local reconstruction exists. Any
route from a tight-subsequence rendering to that geometry must either prove
faithfulness on a lossy subsequence — which is the cross-rung Lemma-1/(LC)
chaining of the L690 derivation's Theorem 2, not a rung-local
argument — or supply the missing signed integer lift and orbit/window anchor.

## How to verify

```sh
python3 evidence/main.py
python3 evidence/mutation_audit.py
```

Eleven exit-determining rows, exact integer arithmetic, standard library
only.
The mutation audit plants six content mutations — the (A,0) closed form and
expected doubleton, the \(\rho_A<3\) lift branch, the junction membership,
and the spine/tight lift tables — and requires each mutated run to exit
nonzero with a named failure.
