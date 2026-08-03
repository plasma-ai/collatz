---
name: spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering
desc: |
  Open lead (rendering, direction EQUIVALENT): the tape predicates in exact
  keyhole-coordinate form. On a spread rung subsequence a 2-adic seed is a
  natural number exactly when its keyhole-visible residue family vanishes at
  all sufficiently deep rungs; on a tight subsequence the anchor (4,3) plus
  any single high rung (A,1) determines the seed modulo 2^A up to the one
  universal pair {0,1}, so an unbounded tight tail decodes the parity word
  outright and DIV*, H1 and word-periodicity each acquire an exact
  coordinate form -- decode-then-apply, an exact re-encoding, never a
  simplification. No fixed finite family of keyhole readings can decide
  DIV* or H1, even on eventually periodic words: the unbounded tail is
  proved necessary, not convenient. Substituting the renderings into the
  kernel-checked tape bridges gives coordinate-only forms of every shell
  and of the charter conjecture, conditional jointly on the tier-0
  candidates involved. The coordinate is the residue family of the
  rigidity/information-ledger leads, NOT L568's windowed coset minimum;
  the naive identification of H1 depth with coset data is refuted by
  explicit witnesses (the coset forgets the integer lift). An equivalence,
  never a reduction: no sign information is spent and no shell is killed.
  Tier-0 lead material, author-recorded; candidate proofs awaiting
  adversarial audit.
tags: []
sources: []
status: open
created: 2026-07-31T05:07:58Z
updated: 2026-07-31T07:55:46Z
---

# spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering

[[spine_potential/L315_reaching_one_iff_kills/leads/_index|..]]

[[spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/evidence/_index|evidence/]]: Exact stdlib evidence for the keyhole renderings. Integrality: the forward
direction on every admissible pinned-spine rung, tail-zero sets computed
rung by rung, the exhaustive 2^19 converse with no non-integral seed, the
(S) check at every consecutive spine pair, and the spread-ladder existence
certificate. Divergence-side predicates: exhaustive two-rung fiber
partitions through 2^19, tight-fiber compatibility beside all eight
non-degenerate pinned-spine rungs, the decoded-prefix exhaustion mod 2^15,
the periodic H1/DIV* classifications on all 510 periods of length <= 8,
the finite-reading witnesses with computed predicate splits, twin and
ghost checks, the L568 integer-lift witnesses, an independent driver on
fresh heights sharing no code, and two planted-mutation audits (twelve
mutations) that must fail closed.

***

**Status: open; tier 0.** Candidate renderings awaiting adversarial audit. All
of it composes the kernel-checked tape bridges with elementary propositions
about the keyhole reading. It is coordinate mathematics, not a kill: no
windowed minimum, no TIF\* case, no shell fragment and no Collatz implication
is proved or used.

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
parity word's 2-adic seed, `HasFiniteBinarySupport` says the seed has only
finitely many nonzero binary digits — equivalently, is a natural number —
`DIV*` is the cylinder-scale divergence condition
\(P_N(1+S_N)\to\infty\), and `H1` is the positional depth condition (depths
tend to infinity along pd times).

Say a subsequence \(\mathcal S\) of rungs is **spread** when

- **(T)** \(Q_j\to\infty\) along \(\mathcal S\);
- **(S)** \(Q_{j'}<2^{A_j}\) for consecutive \(j<j'\) in \(\mathcal S\).

A rung is **tight** when \(Q_j=1\). Every clause below names which
subsequence it uses — spread for integrality, tight for the decoder and the
divergence-side renderings, transport retained for the window geometry and
consumed by nothing here.

## Proposition (integrality is visible to the keyhole; spread subsequence)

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
opposite kind of rung: the tight decoder below.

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

## The two-rung decoder (tight subsequence)

The single-rung translate criterion and the exact ladder optimum are the
rigidity lead's — Lemma (iii) there gives \(r(\nu+1)=r(\nu)\iff\widehat
X(\nu)<2^{A}-D\), and Theorem (iv) proves the full family \(L^{*}\) faithful
on \(\mathbb Z_2\setminus\{0\}\) with sole collision \(\{0,1\}\), via the
anchor numbers \([11\cdot0]_{16}=0\), \([11\cdot5]_{16}=7\),
\([11\cdot10]_{16}=14\) against the threshold \(16-11=5\). What is new here
is the **heightwise finite** form, which is what a decoder needs and the
asymptotic statement does not give:

**Two-rung decoder theorem (candidate proof).** For every \(A\ge5\) and
\(z,z'\in\mathbb Z_2\), writing
\(\kappa_A(z)=(r_{4,3}(z),\,r_{A,1}(z))\),

\[
\kappa_A(z)=\kappa_A(z')
\quad\Longleftrightarrow\quad
z\equiv z'\ (\mathrm{mod}\ 2^A)
\ \text{ or }\
\{z\bmod2^A,\,z'\bmod2^A\}=\{0,1\}.
\]

*Proof sketch (full proof in the evidence and the rigidity lead's
vocabulary).* At the tight rung \((A,1)\), a positioned residue has at most
two canonical numerators \(r,r+D\) in \([0,2^A)\) (\(r+2D\ge2^{A+1}-6>2^A\)),
so fibers have size at most two and collided seeds are adjacent. By Lemma
(iii) the collision requires \([-3z]_{2^A}\in\{0,1,2\}\); reducing modulo 16
leaves \(z\equiv0,5,10\ (\mathrm{mod}\ 16)\), and the \((4,3)\) anchor
numerators \(0,7,14\) against the threshold \(5\) kill the last two. The
converse is the universal collision: \(\widehat X(0)=0\) and
\(\widehat X(1)=D\equiv0\) at every admissible rung. \(\square\)

Compared with the rigidity lead's Theorem (iv), this is finite at one
height: a **single** high tight rung plus the fixed anchor already cuts
\(\mathbb Z/2^A\) into singletons plus \(\{0,1\}\); consequently any
**cofinal** set of tight heights (not all \(A\ge5\)) carries the full
faithful coordinate, and the dependency chain is shorter — one-rung
tightness replaces the Lemma-1/(LC) chaining. Everything else (the
criterion, the optimum, the three pure-\((A,1)\) collision pairs, "added
rungs only shrink fibers") is the rigidity lead's and is cited, not
re-proved.

**The tail decoder.** For a valid tight coordinate \(\rho\) let
\(F_A(\rho)\subseteq[0,2^A)\) be the two-rung fiber and
\(\delta_A(\rho)=\min F_A(\rho)\). For \(z\notin\{0,1\}\) the residue
\(z\bmod2^A\) eventually avoids \(\{0,1\}\), so \(\delta_A\) stabilizes to
it and the parity letters of \(\delta_A\) (each a function of the prefix
residue, by the classical prefix-residue bijection) stabilize letterwise to
the parity word of \(z\):

\[
\operatorname{Dec}(\mathrm{KR}_{\mathcal T}(\nu(w)))=
\begin{cases}
w,&\nu(w)\notin\{0,1\},\\
0^\infty,&\nu(w)\in\{0,1\},
\end{cases}
\]

the fiber words being \(0^\infty\) (seed 0) and \((10)^\infty\) (seed 1).
Each decoded prefix needs finitely many rung residues unless the coordinate
is the all-zero tail — an honest finitary/tail form, and (below) provably
not improvable to a fixed finite reading. An intrinsic two-rung-local
characterization of the valid coordinate sequences — removing the reference
to \(\mathbb Z_2\) from the domain — is the sibling
`keyhole_coordinate_intrinsics` lead's.

## H1 in keyhole coordinates (tight subsequence)

For a valid tight coordinate \(\rho\) with decoded word
\(q_\rho=\operatorname{Dec}(\rho)\), define the run depth
\(d_\rho(k)\in\mathbb N\cup\{\top\}\), the pd predicate
\(\operatorname{KPD}_\rho(k)\iff\forall j\ \ 3d_\rho(k+j)\le3d_\rho(k)+2j\),
and

\[
\Phi_{\mathrm{H1}}(\rho)
\ :\Longleftrightarrow\
\forall V\ \exists K\ \forall k\ge K,\
\operatorname{KPD}_\rho(k)\Rightarrow V<d_\rho(k)
\]

— L601's `runDepth`/`WordIsPd`/`WordH1` verbatim on the decoded word.

Convention, disclosed: \(\Phi_{\mathrm{H1}}\) inherits L601's H1 shape, in
which the inner implication \(\operatorname{KPD}_\rho(k)\Rightarrow
V<d_\rho(k)\) is vacuously satisfied on any tail with no pd positions —
the pd-free-word convention the root's L601 fidelity review flagged as
material. Every witness on this page decides H1 at recurring pd positions
(the \(1^\infty\) tail has all late positions pd at depth \(\top\); the
\((110)^\infty\) tail has pd positions of depth 2 recurring), so no
conclusion here rides the vacuous branch; the convention is disclosed so a
consumer of \(\Phi_{\mathrm{H1}}\) on arbitrary words prices it.

**Theorem (candidate proof).** For every parity word \(w\),
\(\operatorname{H1}(w)\iff\Phi_{\mathrm{H1}}(\mathrm{KR}_{\mathcal
T}(\nu(w)))\).

Off the fiber this is substitution through the decoder. On the fiber it
holds because H1 is constant there: \(0^\infty\) has depth 0 everywhere and
every position pd, failing H1 at \(V=0\); \((10)^\infty\) has depths
\(1,0\) by phase with every even position pd, failing H1 at \(V=1\); the
decoded \(0^\infty\) fails likewise.

**Eventually-periodic sharpening.** If \(w\) is eventually periodic, then
H1\((w)\) holds iff \(w\) is eventually \(1^\infty\). (All-one tails have
depth \(\top\) at all late positions, all pd, and \(\top>V\); otherwise
depths are eventually bounded, \(a_k=3d_k-2k\to-\infty\), pd positions are
the suffix maxima of \(a_k\) and so recur at bounded depth.)

## DIV\* in keyhole coordinates (tight subsequence)

From the decoded bits define \(O_N^\rho=\sum_{k<N}q_k\), the cylinder carry
\(C_{N+1}^\rho=3^{q_N}C_N^\rho+q_N2^N\) (the exact \(+1\) sign-site, not
suppressed), and \(G_N^\rho=(3^{O_N^\rho}+C_N^\rho)/2^N\); put

\[
\Phi_{\mathrm{DIV}}(\rho)\ :\Longleftrightarrow\ G_N^\rho\to+\infty .
\]

**Theorem (candidate proof).** For every parity word \(w\),
\(\operatorname{DIV^*}(w)\iff\Phi_{\mathrm{DIV}}(\mathrm{KR}_{\mathcal
T}(\nu(w)))\). Off the fiber, \(G_N^\rho=P_N(1+S_N)\) is L601's cylinder
identity (`divScale_eq_pValue_mul_one_add_sValue`) and the conditions are
identical; on the fiber, DIV\* is constant: \(0^\infty\) has
\(G_N=2^{-N}\to0\) and \((10)^\infty\) alternates \(1,2\).

**Eventually-periodic sharpening.** For an eventually periodic decoded tail
of period \(p\) with \(a\) ones,
\(\Phi_{\mathrm{DIV}}(\rho)\iff3^a>2^p\): over one period the scale
composes to the affine map \(G\mapsto MG+B\) with \(M=3^a/2^p\), \(B\ge0\),
whose orbits all diverge when \(M>1\), all stay bounded when \(M<1\), and
\(M=1\) is impossible by unique factorization. Both renderings are
decode-then-apply: an exact re-encoding of the tape predicate through the
coordinate, never a simplification of it.

## No fixed finite reading decides DIV\* or H1

**Theorem (candidate proof).** No function of any fixed finite family of
keyhole readings decides H1, or DIV\*, on all parity words — even if the
family's reading includes the full canonical numerator at every rung, and
even restricted to eventually periodic words.

*Proof.* Let \(A\) bound the family's heights. Every rung reading at height
\(B\le A\) is a function of \(z\bmod2^B\), hence of \(z\bmod2^A\). Take
\(u=(10)^\infty\) (seed 1) and \(v=u|_A\,1^\infty\); they share the
length-\(A\) prefix, hence (prefix-residue bijection) their seeds agree
modulo \(2^A\) and the entire finite reading coincides. But H1 and DIV\*
are false on \(u\) and true on \(v\): the all-one tail gives H1, and
\(O_N\ge N-A\) with \(S_N\ge0\) gives
\(G_N\ge3^{-A}(3/2)^N\to\infty\). Explicitly
\(\nu(v)=-(2^A+C_A(u))/3^{O_A(u)}\), the state after the prefix being the
odd-branch fixed point \(-1\); both words are eventually periodic.
\(\square\)

So the unbounded coordinate tail in the decoder and in both
\(\Phi\)-formulas is **necessary**, not decoration: the deficiency of any
finite reading is not one omitted lift index but the missing tail. This
retires the going-in hypothesis that DIV\* specifically lacks the lift
index — every fixed finite reading fails, for both predicates, and the
integrality rendering's tail form ("for all sufficiently large \(j\)") was
likewise forced.

## The L568 coordinate gap, sharpened

The rendering coordinate is the rigidity residue family, **not** L568's
windowed coset-minimum coordinate, and the naive identification fails at
the first obstacle. For a rational orbit state \(x_k=-b_k/D\) (\(D\) odd),
the H1 depth is \(\operatorname{runDepth}(w,k)=v_2(x_k+1)=v_2(D-b_k)\) when
finite; the translation \(x\mapsto x+1\) replaces the numerator \(b_k\) by
\(b_k-D\) — the same residue and the same \(\langle2\rangle\)-coset modulo
\(D\) — while the 2-adic valuation moves. Witnesses at five conductors:
\((D,b)=(13,1)\), \((5,1)\), \((7,1)\), \((11,3)\), \((25,9)\) give
valuation pairs \((0,2)\), \((0,2)\), \((0,1)\), \((0,3)\), \((0,4)\). So
reading H1 from the unanchored residue/coset of the numerator is dead: the
valuation is not a class function of the coset. The missing map is a
bidirectional orbit-state inventory carrying the **integer lift** at the
correct window anchor (and, for the joint reading, the 2/3-prime
identification) — exactly hypotheses of L568's conditional inventory
clause, which this lead does not consume. The prior disclaimer stands, now
with this sharp reason. What is proved is that this particular map fails,
not that no identification exists.

## Corollary (the shells in keyhole form)

Write \(\mathrm{KR}(w)=(r_j(\nu(w)))_{j}\) read on the named subsequences of
one master ladder (spread \(\mathcal S\) for integrality, tight \(\mathcal
T\) for the decoder and the divergence predicates; the pinned transport
spine rides the same ladder, consumed by nothing here). Substituting the
Proposition into the kernel-checked tape bridges gives, unconditionally in
the bridge and conditionally on the Proposition (a tier-0 candidate):

| shell | keyhole form (integrality only) |
|---|---|
| [[spine_potential/L529_no_divergent_orbit/_index\|L529]] | every DIV\* word has \(\mathrm{KR}(w)\) not eventually zero on \(\mathcal S\) |
| [[spine_potential/L527_g1_tower_kill/_index\|L527]] | every H1 word has \(\mathrm{KR}(w)\) not eventually zero on \(\mathcal S\) |
| [[spine_potential/L528_g2_prime_top_density_kill/_index\|L528]] | every DIV\* word with \(\mathrm{KR}(w)\) eventually zero on \(\mathcal S\) satisfies H1 |
| charter conjecture | `L526TapeForm` and: every DIV\* word has \(\mathrm{KR}(w)\) not eventually zero on \(\mathcal S\) |

With the tight renderings the word-side conditions also acquire coordinate
forms. Define, for a valid master-ladder coordinate \(\rho\):
\(\operatorname{NatKR}(\rho)\) (spread tail vanishes — the Proposition),
\(\operatorname{KDIV}=\Phi_{\mathrm{DIV}}(\rho^{\mathcal T})\),
\(\operatorname{KH1}=\Phi_{\mathrm{H1}}(\rho^{\mathcal T})\),
\(\operatorname{KPER}\) (decoded word periodic),
\(\operatorname{ZeroKR}\) (\(\rho^{\mathcal T}=\rho^{\mathcal T}(0)\)),
\(\operatorname{TwoKR}\) (\(\rho^{\mathcal T}=\rho^{\mathcal T}(2)\)). The
decoder theorem gives \(\operatorname{ZeroKR}\iff\nu\in\{0,1\}\),
\(\operatorname{TwoKR}\iff\nu=2\), and
\(\operatorname{KPER}\iff\operatorname{Periodic}(w)\) — exact even on the
sole double fiber, whose two words \(0^\infty,(10)^\infty\) are both
periodic. Every substituted predicate is constant on that fiber, which is
what makes quantifying over valid coordinates equivalent to quantifying
over words.

**Conditional composition (candidate; the conditionality is part of the
statement).** *Conditional on the Proposition (integrality, spread) and the
three tight renderings above — each a tier-0 author-recorded candidate
proof — literal substitution into the kernel-checked bridges
[[spine_potential/L684_tape_form_cycle_shell/_index|L684]],
[[spine_potential/L685_tape_form_divergence_shell/_index|L685]],
[[spine_potential/L686_tape_form_g2p_horn/_index|L686]],
[[spine_potential/L687_tape_form_g1_horn_minimal/_index|L687]],
[[spine_potential/L688_tape_form_horn_partition/_index|L688]] and
[[spine_potential/L689_tape_form_conjecture/_index|L689]] yields
coordinate-only shell forms*

\[
\begin{aligned}
\text{(G0-KR)}\quad&\forall\rho:\ \operatorname{KPER}\land\operatorname{NatKR}\Rightarrow\operatorname{ZeroKR}\lor\operatorname{TwoKR},\\
\text{(DIV-SHELL-KR)}\quad&\forall\rho:\ \operatorname{KDIV}\Rightarrow\neg\operatorname{NatKR},\\
\text{(G1-KR)}\quad&\forall\rho:\ \operatorname{KH1}\Rightarrow\neg\operatorname{NatKR},\\
\text{(G2P-KR)}\quad&\forall\rho:\ \operatorname{KDIV}\land\operatorname{NatKR}\Rightarrow\operatorname{KH1},
\end{aligned}
\]

*with* (DIV-SHELL-KR) \(\iff\) (G1-KR) \(\land\) (G2P-KR) *(from L688, an
iff-component), and*

\[
\operatorname{CollatzConjectureC}
\iff
\text{(G0-KR)}\land\text{(DIV-SHELL-KR)}
\iff
\text{(G0-KR)}\land\text{(G1-KR)}\land\text{(G2P-KR)}.
\]

(G0-KR) includes the harmless seed-0 case: \(\operatorname{ZeroKR}\) covers
\(\nu\in\{0,1\}\), so the periodic-natural conclusion reads \(n\in\{0,1,2\}\)
and matches L684's \(n\in\{1,2\}\) on \(n\ge1\). This is the north-star
**statement shape** in the rigidity residue coordinate, at candidate
standing — it asserts no truth of any factor, and it does not touch the
windowed coset-minimum geometry (previous section). The bridges' tiers are
read live from the ledger; this lead inherits their standing and the
candidates' standing jointly, never exceeding either.

## Scope and sign-site

The renderings are exact re-encodings: the coordinate is near-injective
(that is the decoder theorem), so nothing is compressed away and no
difficulty is reduced. Where the renderings live is itself quantified on
the sibling `keyhole_coordinate_intrinsics` lead: exactness is available
precisely in the tight regime \(Q=1\), while the transport spine has \(Q\)
from 6 to 478 — the windowed-minimum geometry lives where no such decoder
exists.

The Collatz \(+1\) enters through the decoder's odd branch \((3x+1)/2\) and
L601's cylinder carry \(q_N2^N\); both are retained verbatim and spent
nowhere. All statements run identically on the negated/twin seed sheet, and
the constant-one itinerary (seed \(-1\), the L34 ghost) is **admitted** by
both \(\Phi\)-formulas, exactly as a non-killing rendering must admit it.
These renderings license no cycle kill, no divergence kill, no TIF\*/L527
progress and no charter conclusion. A consumer must spend the sign-site
itself.

## How to verify

```sh
python3 evidence/main.py
python3 evidence/spread_ladders_exist.py
python3 evidence/renderings_main.py
python3 evidence/renderings_independent.py
python3 evidence/renderings_mutations.py
python3 evidence/renderings_independent_mutations.py
```

Exact integers, stdlib only. The first two scripts certify the integrality
rendering and the spread section as before. `renderings_main.py` exhausts
the two-rung fiber partition at \(A=5,8,12,16,19\) (all \(2^{19}\) residues
at the top height), checks tight-fiber compatibility beside every
non-degenerate pinned-spine rung — all eight of
\((5,3),(8,5),(19,12),(27,17),(46,29),(65,41),(84,53),(149,94)\); the
degenerate \((3,2)\) has \(D=1\) and fails admissibility — exhausts decoded
prefixes modulo \(2^{15}\), classifies all 510 periods of length \(\le8\)
against the EP criteria, executes the finite-reading witnesses at
\(A=5,8,19\) with the predicate split computed from the periodic
classifiers, runs the twin/negated decode and admits the L34 ghost, and
executes the L568 lift witness. `renderings_independent.py` shares no code
with it and covers fresh heights \(6,7,9,11,14,17\), all 8190 words through
length 12, and the second L568 conductor. The two mutation audits plant
twelve content mutations between them and require every mutated run to exit
nonzero with a named failure.

## Classical-contact and dependencies

The 2-adic conjugacy and the prefix-residue bijection are classical
(Bernstein/Lagarias) and attributed on L601's card; the correspondence
between eventually periodic parity words and rational seeds with odd
denominator is Lagarias's — the eventually-periodic sharpenings acquire
their reach from it, and no novelty is claimed for either. Kronecker
density and the convergent inequalities are classical. The single-rung
translate criterion, the ladder optimum, the pure-\((A,1)\) collision
pairs, and "added rungs only shrink fibers" are the
`keyhole_ladder_rigidity` lead's and are cited above. The corpus-local
content of this lead is: the integrality rendering on spread subsequences
with unconditional spread-ladder existence; the heightwise-finite two-rung
decoder and its tail form; the exact DIV\*/H1 renderings with their EP
sharpenings; the finite-reading impossibility theorem; the sharpened
L568-lift obstruction; and the conditional coordinate-only shell forms.

## What would upgrade it

1. Independent adversarial audit of the decoder theorem, the two
   divergence-side renderings, the impossibility theorem, and the four
   substitutions (the integrality Proposition and spread construction
   remain on the same docket).
2. Kernelization: the decoder theorem and both \(\Phi\)-equivalences are
   elementary and quantifier-clean; the natural first kernel target is the
   decoder theorem at a fixed height, then the EP sharpenings.
3. The cross-rung-chaining horn is discharged by the sibling
   `bare_spine_composition` lead: the reading family over an (LC) spine
   enumerates its exact fiber, and the shells compose over readings and
   fiber members with no lift index. What remains of this item is the
   other horn — L568's bidirectional lift-and-anchor inventory (anchor
   selection, exhaustivity, 2/3-prime identification), which the lift
   filter's candidate transport begins but does not close.
