---
name: research/spine_potential/reaching_one_iff_kills_l315/leads/anchor_coordinate_sufficiency
desc: |
  Tier-0 sufficiency lead. KA requires the power-of-three anchor
  representative Phi to escape on every block word with expanding 3/2
  scale and summable inverse scale; KC is subcritical cycle-carry
  nonvanishing. Via the L683/L325 ledgers KA kills divergence, KC kills
  nontrivial cycles through L260, and L315 gives Collatz. The H2_V-only
  condition misses the L527 horn (failed certificate, not used). The
  converse also holds, so each clause's truth cell is its original
  problem.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T00:00:00Z
updated: 2026-10-07T20:55:39Z
---

# research/spine_potential/reaching_one_iff_kills_l315/leads/anchor_coordinate_sufficiency

[[research/spine_potential/reaching_one_iff_kills_l315/leads/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/leads/anchor_coordinate_sufficiency/evidence/_index|evidence/]]: Exact stdlib checks for the anchor-coordinate sufficiency lead: deposit and
storage identities, the missing-horn word, realized B1 displays, cycle and
sign controls, the Section-10 equivalence mechanisms (anchor split and
floor, cylinder runs, ledger increments, realized pigeonhole ladder,
cycle-realizer pairing), and a fail-closed planted-mutation audit.

***

**Status: open; tier 0. Outcome: Candidate proof awaiting adversarial audit.**
The implication below is an author-recorded candidate proof. Neither
orbit-free clause is asserted true. The original
(H2_V)-restricted proposal is not sufficient by the proposed certificate; its
missing horn is stated explicitly in Section 5. Section 10 upgrades the
implication to an author-recorded equivalence — the converse also holds — and
states exactly what that costs.

## 1. Exact orbit-free coordinates

A block word is an infinite sequence

\[
W=((d_1,g_1),(d_2,g_2),\ldots),\qquad d_j,g_j\ge1.
\]

Put

\[
D_j=\sum_{i\le j}d_i,\qquad
N_j=\sum_{i\le j}(d_i+g_i),\qquad
R_j=\frac{3^{D_j}}{2^{N_j}}.
\tag{1}
\]

The compounded \(+1\) deposit is the exact integer sequence

\[
c_0=0,\qquad
c_{j+1}=3^{d_{j+1}}c_j+2^{N_j}
       (3^{d_{j+1}}-2^{d_{j+1}}).
\tag{2}
\]

For \(q=3^{D_j}\), let \(\operatorname{rep}_q(a)\in\{1,\ldots,q\}\) be the
least positive representative of \(a\pmod q\). Define the anchor coordinate

\[
\Phi_j(W)=
\frac{\operatorname{rep}_{3^{D_j}}(c_j2^{-N_j})}{R_j}.
\tag{3}
\]

Everything in (1)--(3) is computed from the abstract word by exact integer
arithmetic. There is no orbit, starting value, or height quantifier.

For the cycle face, if \(w=(w_0,\ldots,w_{p-1})\in\{0,1\}^p\), put

\[
k=|w|_1,\qquad \Delta=2^p-3^k,\qquad
c_w=\sum_{w_i=1}3^{\#\{t:i<t<p,\ w_t=1\}}2^i.
\tag{4}
\]

A word is *trivial* when it is a rotation of a positive power of \(10\).

## 2. The candidate condition

The condition is \(K_{\rm anchor}=K_A\wedge K_C\).

**\(K_A\), all-horn anchor repulsion.** For every infinite block word \(W\),

\[
R_j\longrightarrow+\infty
\quad\hbox{and}\quad
\sum_{j\ge1}R_j^{-1}<\infty
\quad\Longrightarrow\quad
\Phi_j(W)\longrightarrow+\infty.
\tag{KA}
\]

The conclusion is stated directly as divergence, so no i.o./eventual
conversion and no A1 storage identity is part of the condition.

**\(K_C\), cycle-carry nonvanishing.** For every \(p,k,w\) as in (4), if
\(k\ge1\), \(\Delta>0\), and \(w\) is nontrivial, then

\[
\Delta\nmid c_w.
\tag{KC}
\]

Both clauses are orbit-free. \(K_A\) is a growth/equidistribution statement
for least representatives at the conductors \(3^{D_j}\); \(K_C\) is an
exponential-Diophantine statement at the S-unit differences
\(2^p-3^k\). Thus the statement lies in the L568 keyhole vocabulary and its
power-of-three-conductor kin. L568's unconditional coset dictionary and the
L690--L692 rigidity/optimum/decoder rows (all tier 0) are coordinate context,
not support for the implication.

## 3. The forced package and B1 derived

**Lemma F (candidate proof).** Every divergent positive \(T\)-orbit, after
discarding a finite opening even segment, has an infinite anchor block word
with

\[
R_j\to\infty,\qquad \sum_jR_j^{-1}<\infty,
\tag{F1}
\]

a finite even-step bank \(P_\infty<\infty\), and

\[
x_{r_j}+1=(n+1)R_jP_j,\qquad
P_j=\prod_{\substack{0\le t<r_j\\x_t\ {\rm even}}}
\left(1+\frac1{x_t+1}\right)\nearrow P_\infty.
\tag{F2}
\]

*Candidate proof.* Start at the first odd value \(n\); deleting the finite
opening does not change divergence. Its anchor stream is infinite: a finite
positive value permits only finitely many consecutive odd steps
(\(v_2(x+1)<\infty\)), while a positive integer orbit cannot remain even
forever. [[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]](a), tier 1, gives pairwise distinct
odd points. [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]], tier 0, gives convergence both of the reciprocal sum over
odd points and of the full actual-orbit reciprocal sum. L325(c), tier 1, then
gives convergence of \(\sum_{p\ge0}(R_p^{\rm odd})^{-1}\), where
\(R_p^{\rm odd}=3^p/2^{e_p}\) is its Syracuse scale.

A block with \(d\) consecutive odd shortcut steps and \(g\) following even
steps contains \(d\) successive Syracuse transitions whose total denominator
exponent is \(d+g\). Hence at the end of block \(j\),

\[
R_j=R_{D_j}^{\rm odd}.
\tag{F3}
\]

The block ledger in (F1) is therefore a subsequence of L325(c)'s convergent
positive series.

For one shortcut step the exact identities are

\[
T(x)+1=\frac32(x+1)\quad(x\ {\rm odd}),\qquad
T(x)+1=\frac12(x+1)\left(1+\frac1{x+1}\right)
\quad(x\ {\rm even}).
\tag{F4}
\]

Multiplying (F4) through the first \(N_j\) steps gives (F2). Moreover
\(\sum_{x_t\ {\rm even}}1/(x_t+1)\le\sum_t1/x_t<\infty\) by L683, and
\(1+u\le e^u\) for \(u\ge0\); thus the increasing product \(P_j\) is bounded
and has a finite limit. Finally divergence gives \(x_{r_j}\to\infty\)
— L529's statement fixes divergence as \(T^k(n)\to\infty\), and the anchors
are a subsequence — while
(F2) and \(P_j\le P_\infty\) give

\[
R_j\ge\frac{x_{r_j}+1}{(n+1)P_\infty}\longrightarrow\infty.
\]

This proves Lemma F. \(\square\)

**Lemma B1 (candidate proof).** On the word supplied by Lemma F,
\(\Phi_j<(n+1)P_\infty\) eventually.

*Candidate proof.* Since \(N_j\ge2j\to\infty\), eventually
\(2^{N_j}>(n+1)P_\infty\). Then (F2) gives
\(0<x_{r_j}<3^{D_j}\). [[theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/_index|L647]]'s MASTER identity (L10 reads tier 1, L115 tier 0)
gives \(x_{r_j}\equiv c_j2^{-N_j}\pmod{3^{D_j}}\), so the anchor itself is
the least positive representative in (3). Dividing (F2) by \(R_j\) yields

\[
\Phi_j=(n+1)P_j-R_j^{-1}<(n+1)P_\infty.
\tag{F5}
\]

Every inequality is exact and the equality boundary does not wrap.
\(\square\)

A1 is not used. It belongs to L647's reverse word-to-orbit mechanism, whereas
Lemmas F and B1 run only from an actual orbit to its word.

## 4. Implication certificate

### CERT-D: \(K_A\Longrightarrow\mathrm{kill}(L527)\wedge
\mathrm{kill}(L528)\)

Assume \(K_A\). If a positive seed \(n\) had a divergent orbit, Lemma F
would give an abstract block word satisfying both hypotheses of (KA). By
Lemma B1, the same word would have
\(\Phi_j<(n+1)P_\infty\) for every sufficiently large \(j\), contradicting
(KA). Hence no divergent positive orbit exists.

In particular, there is no divergent orbit whose pd checkpoint depths tend to
infinity (the L527 counterexample shape) and no divergent orbit with a
bounded-depth pd subsequence (the L528 counterexample shape). Thus both shell
statements hold. The proof is stronger than a horn-by-horn kill and does not
need to decide which horn an orbit occupies.

### CERT-E: \(K_C\Longrightarrow\mathrm{kill}(L526)\)

Let \(n\ge1\) satisfy \(T^p(n)=n\), and let \(w\) be its \(p\)-letter parity
word with \(k\) ones. If \(k=0\), then \(T^p(n)=n/2^p\ne n\). Thus \(k\ge1\).
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T2), tier 0, excludes positive realizers on the supercritical side and
also records \(3^k\ne2^p\), so \(\Delta=2^p-3^k>0\). L260(T1), tier 0, gives
the unique fixed point

\[
n=\frac{c_w}{2^p-3^k}=\frac{c_w}{\Delta}.
\]

Hence \(\Delta\mid c_w\). By \(K_C\), \(w\) must be trivial. The unique
2-adic realizer in the two phases of \((10)^\infty\) is respectively \(1\)
and \(2\), again by L260(T1). Therefore \(n\in\{1,2\}\), exactly L526.

### Pillar conclusion

[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]] (tier 2, `Collatz.L315.claim`) states that the charter conjecture is
equivalent to the conjunction of the [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]], [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] and [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]] kills. CERT-D and
CERT-E therefore give the author-recorded candidate proof

\[
\boxed{K_{\rm anchor}\Longrightarrow
       \mathrm{CollatzConjectureC}.}
\tag{5}
\]

The load-bearing proved rows are L315 (tier 2), L325 (tier 1), L683 and L260
(tier 0), and L647's MASTER identity (L10 reads tier 1, L115 tier 0).
The forced package and B1 composition are reproved in Section 3 at this page's
own tier-0 candidate standing rather than imported from L647's bank (tier 0
with L647's row). L379 and L577 are context but are not load-bearing. L419 is
refuted as stated and is not used; no anchored Stewart/Yu/Bugeaud-type
effective engine is imported.

## 5. Failed narrower certificate and the exact repair

The initially posed divergence clause quantified only over *corner words*:
besides NT and the convergent ledger, for some fixed \(V\ge0\) it required

\[
3d_{j+1}\le2g_j+5V\quad\hbox{cofinally}.
\tag{H2V}
\]

L647 (tier 0) proves that forbidding bounded \(\Phi\) on this class kills the
moved-corner set carrying \(H2_V\). It does **not** say that every divergent
orbit satisfies an \(H2_V\) condition. Indeed L315 separates exactly the other
possibility as L527: pd checkpoint depths tending to infinity. Thus the
inference “the \(H2_V\)-only law kills L527 and L528” has a missing premise and
is not a certificate.

The gap is visible already among abstract words. Take

\[
(d_j,g_j)=(j,1).
\tag{6}
\]

Then \(R_j=(3/2)^{j(j+1)/2}2^{-j}\to\infty\), and
\(R_{j+1}^{-1}/R_j^{-1}=2^{j+2}/3^{j+1}\le8/9\) from \(j\ge1\), so the
inverse-scale ledger converges. But for every fixed \(V\),
\(3d_{j+1}=3(j+1)>2+5V=2g_j+5V\) eventually. Hence no \(H2_V\) class contains
this word. This does not construct a divergent integer orbit and does not
disprove the narrow condition; it proves that the proposed horn coverage was
absent.

The repaired \(K_A\) simply removes (H2V) from the quantified word class. It
therefore implies every fixed-\(V\) corner law by restriction, while (6) proves
that its quantified domain is properly larger. This strengthening, rather
than an illicit inference from the weaker law, is what makes CERT-D close.

## 6. Completion pair, transfer identity, and sign-site

The completion pair is the nested 2-adic prefix cylinder against the least
positive representative at \(3^{D_j}\), normalized in the Archimedean scale
by \(R_j\). The exact transfer is L647's MASTER identity

\[
2^{N_j}x_{r_j}=3^{D_j}n+c_j,
\tag{7}
\]

together with (F1)--(F5). The cycle transfer is L260(T1)'s
\(x_w=c_w/(2^p-3^k)\).

The \(+1\) enters at the deposit recursion \(c\leftarrow3c+2^t\) at every odd
step. It fixes the positivity of \(c_j\), and the same sign enters the
even-step factors in (F2). This is the sign-site spent by CERT-D. Under the
\(3x-1\) twin the deposit changes sign and the bank can run below one: the
exact control \(5\to7\to10\to5\) has repeated block \((2,1)\), scale factor
\(9/8\), and compensating bank factor \(8/9\). The plus-lane transfer is
therefore not transported to the twin.

Every criticality decision in the evidence compares \(3^k\) and \(2^p\) as
integers. The displayed value of \(\log_2 3\), where mentioned for orientation,
never decides a sign; the battery includes the required truncated-constant
control at \((p,k)=(1054,665)\).

## 7. Truth domains

- **\(K_A\):** growth/equidistribution of
  \(\operatorname{rep}_{3^D}(c2^{-N})\) along the deposit stream, with powers
  of \(2\) acting in \((\mathbb Z/3^D\mathbb Z)^\times\). This is a
  power-of-three subgroup-equidistribution and 3-adic digit problem on
  constrained abstract words. The explicit adversary class (6), and
  L34-style constant-itinerary ghost rays, can be attacked without any orbit
  computation.
- **\(K_C\):** exponential Diophantine arithmetic and cyclic carry residues
  modulo \(2^p-3^k\), equivalently the \(\times2,\times3\) circle-coordinate
  dynamics. It is a finite-word divisibility problem at each \((p,k)\).

Falsity of either clause only falsifies this sufficient premise. It does not
affect the implication certificate (5).
By Section 10 each clause's truth cell is exactly its original problem —
\(K_A\) is equivalent to the divergence kill and \(K_C\) to the cycle kill —
so the coordinates above change the vocabulary of attack, not its difficulty.

## 8. Published frontier and exact delta

The strongest sufficient-set results in the surveyed families retain an orbit
premise. [[../library/korec_znam_1987_note_3x1/_index|Korec--Znám, *A Note on the 3x+1 Problem*, Amer. Math.
Monthly 94 (1987), 771--772 (card claims checked)]],
prove sufficiency for certain classes
\(a\pmod{p^n}\) with \(2\) a primitive root modulo \(p^2\) and \(p\nmid a\),
giving arbitrarily small positive density. [[../library/monks_2006_ap_sufficiency/_index|K. M. Monks, *The Sufficiency of
Arithmetic Progressions for the 3x+1 Conjecture*, Proc. Amer. Math. Soc.
134 (2006) (card claims checked)]],
proves every nonconstant arithmetic progression sufficient, with analogous
cycle and divergence forms. Their
theorems say that convergence on a selected set of starting integers suffices;
\(K_A\) and \(K_C\) quantify only over word constants, powers, representatives
and conductors.

[[../library/bohm_sontacchi_1978_cycles_given_length/proposition_5|Böhm--Sontacchi, Atti Accad. Naz. Lincei, Rend. 64
(1978), 260--264 (card claims checked)]], give the
cycle equation that is exactly the classical source shape behind (4) and
CERT-E; no novelty is claimed for \(K_C\). [[../library/simons_de_weger_2010_mcycles_bounds/_index|Simons--de Weger, Acta Arith. 117 (2005), 51--70 (the held 2010 update; card claims checked), exclude finite m-cycle ranges -- cited as the finite-cycle frontier, not consumed]]
using linear forms and Diophantine approximation; the library records
Hercher's 2023 extension through \(m\le91\). Those are
finite-cycle frontier results; \(K_C\) is the still-open all-word divisibility
law and \(K_A\) is a distinct divergence coordinate.

[[../library/berg_meinardus_1994_functional_equations/_index|Berg--Meinardus, *Functional Equations Connected with the Collatz
Problem*, Results Math. 25 (1994), 1--12 (card claims checked)]],
give functional-equation equivalents of
Collatz. They are global analytic reformulations, not a power-of-three
representative growth premise. Terras/Everett/Korec stopping-time theorems and
Tao's almost-bounded
result are almost-all statements; the exceptional set is precisely where a
universal sufficiency condition must act. Bernstein--Lagarias's 2-adic shift
conjugacy and Wirsching's 3-adic predecessor analysis are the nearest
coordinate bodies, but neither states (KA) nor supplies the pillar-factored
certificate (5).

The corpus-bespoke delta is the use of L647's scaled anchor representative as
an orbit-free sufficient premise, with the missing H1 horn repaired by the
all-horn quantifier and the forced package derived from L683/L325 rather than
assumed. A path-scoped search of the L315 ladder found no existing
L647-composition lead. Source locations and bibliographic details are recorded
in [[../library/_index|the library index]] and in the sibling integrality-floor lead's published-frontier
survey; this page claims no publication priority.

## 9. Exact evidence scope

The executable evidence is finite consistency support. It checks (2)--(3),
MASTER, (F2)--(F5) and the B1 display on finite samples, (6)'s exact scale/H2
separation, the cycle mechanism through a finite period cap, both sign lanes,
and planted mutations. It cannot prove (KA), \(K_C\), or any infinite-orbit
statement; the displayed derivations, not the census, carry Lemmas F and B1.
One scope note: the cycle block is finite *truth* evidence, not only
consistency — it verifies \(\Delta\nmid c_w\) on every nontrivial subcritical
word through \(p\le12\), i.e. \(K_C\) itself on that finite range.

## 10. The certificate is an equivalence, and what that costs

Sections 3 and 4 show \(K_{\rm anchor}\Rightarrow\mathrm{CollatzConjectureC}\).
The converse also holds, by an argument no heavier than the forward one. The
consequence is recorded here because it fixes exactly how hard each clause is
and closes off a family of apparent weakenings.

**Lemma G (bounded anchor forces a positive realizer).** Let \(W\) be an
infinite block word with \(R_j\to\infty\) and \(\sum_jR_j^{-1}<\infty\). If
\(\Phi_j(W)\not\to+\infty\), then some positive integer realizes \(W\) and its
\(T\)-orbit diverges.

*Candidate proof.* Write \(m_j=\operatorname{rep}_{3^{D_j}}(c_j2^{-N_j})\).
Since \(2^{N_j}m_j\equiv c_j\pmod{3^{D_j}}\), the quantity

\[
\nu_j:=\frac{2^{N_j}m_j-c_j}{3^{D_j}}
\tag{10.1}
\]

is an integer, and dividing (10.1) by \(3^{D_j}\) gives the exact split

\[
\Phi_j=\nu_j+\Gamma_j,\qquad \Gamma_j=\frac{c_j}{3^{D_j}} .
\tag{10.2}
\]

(This is L647's storage identity A1, read here as a definition chase rather
than as a hypothesis: (10.1) defines \(\nu_j\) and (10.2) is immediate.)

*The integer part is a seed.* From (10.1), \(3^{D_j}\nu_j+c_j=2^{N_j}m_j\equiv0
\pmod{2^{N_j}}\). The composition identity behind MASTER is the two-case
induction \(x\mapsto(3x+1)/2\), \(x\mapsto x/2\) with \(c\mapsto3c+2^t\) at the
odd step at elapsed time \(t\); it uses no positivity, so for **any** integer
seed \(n\) whose parities follow the \(j\)-prefix,
\(2^{N_j}x_{r_j}=3^{D_j}n+c_j\). L647 records this (L10(a') reads tier 1,
L115(i) tier 0) in its positive-seed form, and L260(T1) (tier 0) records both
the affine composition shape \(A_w(x)=(3^{D}x+c)/2^{N}\) and the bijection of
length-\(\ell\) words with residues mod \(2^\ell\). So the seeds following the
\(j\)-prefix are one residue class mod \(2^{N_j}\), that class is contained in
\(\{n:2^{N_j}\mid3^{D_j}n+c_j\}\), and the latter is also a single class mod
\(2^{N_j}\); the two therefore coincide. Hence \(\nu_j\) follows \(W\)'s first
\(j\) blocks, with terminal value \(A_w(\nu_j)=m_j\).

*The integer part is positive.* \(T\) carries nonpositive integers to
nonpositive integers (\(x\le-1\) odd gives \((3x+1)/2\le-1\); \(x\le0\) even
gives \(x/2\le0\)), while \(m_j\ge1\). So \(\nu_j\ge0\), and \(\nu_j=0\) would
make every letter even, contradicting \(d_1\ge1\). Therefore

\[
\nu_j\ge1,\qquad \Phi_j\ge1+\Gamma_j\ge\tfrac43 ,
\tag{10.3}
\]

unconditionally, on every block word.

*The fractional part is bounded.* \(\Gamma_1=1-(2/3)^{d_1}\in[1/3,1)\) and

\[
\Gamma_{j+1}-\Gamma_j
=\frac{2^{N_j}\bigl(3^{d_{j+1}}-2^{d_{j+1}}\bigr)}{3^{D_{j+1}}}
=R_j^{-1}\Bigl(1-(2/3)^{d_{j+1}}\Bigr)\in\bigl(0,R_j^{-1}\bigr),
\tag{10.4}
\]

so \(\Gamma_j\nearrow\Gamma_\infty\le1+\sum_jR_j^{-1}<\infty\) under the
convergent-ledger hypothesis.

*Pigeonhole.* If \(\Phi_j\not\to\infty\) then \(\Phi_j\le B\) on an infinite
index set; by (10.2) and (10.3), \(1\le\nu_j\le B\) there, so a single integer
\(\nu\ge1\) occurs at infinitely many indices. The prefix cylinders are nested,
so \(\nu\) lies in all of them: \(\nu\) realizes \(W\). By MASTER its anchors
are \(x_{r_j}=(\nu+\Gamma_j)R_j\ge\frac43R_j\to\infty\). Within block
\(j+1\) the odd steps strictly increase from the opening anchor and every
even-run value is a dyadic multiple of the closing anchor, so every orbit
value in the block is at least \(\min(x_{r_j},x_{r_{j+1}})\): the whole orbit
tends to infinity with its anchors — divergence exactly as L529's statement
fixes it (unboundedness alone is L325(a), tier 1: unbounded \(\iff\)
\(x_k\to\infty\)). \(\square\)

**Lemma H (the cycle clause is exactly L526).** \(K_C\) holds if and only if
every positive \(T\)-periodic point is \(1\) or \(2\).

*Candidate proof.* CERT-E is one direction. Conversely, suppose \(\Delta\mid
c_w\) for a nontrivial \(w\) with \(k\ge1\) and \(\Delta=2^p-3^k>0\). Then
\(x_w=c_w/\Delta\) is a positive integer, and by L260(T1) (tier 0) it is the
unique 2-adic realizer of \(w^\infty\) and the fixed point of \(A_w\); so
\(T^p(x_w)=x_w\) and \(x_w\)'s parity word is \(w^\infty\). If every positive
periodic point were \(1\) or \(2\), then \(w^\infty\in\{(10)^\infty,
(01)^\infty\}\), i.e. \(w\) is trivial — a contradiction. \(\square\)

**Lemma I (the two divergence shells exhaust divergence).** L527 and L528
together imply that no positive \(T\)-orbit diverges.

*Candidate proof.* Fix a divergent positive orbit and read the two shell
statements as filed. L527 forbids the property
\(P:\ \forall V\ \exists K\ \forall\ \text{pd }k\ge K:\ v_2(T^k(n)+1)>V\);
L528 forbids \(Q:\ \exists V\ \forall K\ \exists\ \text{pd }k\ge K:\
v_2(T^k(n)+1)\le V\). These are exact negations of one another, so \(P\vee Q\)
holds of every orbit and the divergent one contradicts a hypothesis either way.
(The degenerate case is covered without special pleading: an orbit with only
finitely many pd times satisfies \(P\) vacuously.) \(\square\)

**Theorem (equivalence).** \(K_{\rm anchor}=K_A\wedge K_C\) is *equivalent* to
\(\mathrm{CollatzConjectureC}\).

*Candidate proof.* \(\Rightarrow\) is Sections 3–4. For \(\Leftarrow\), L315
(tier 2) gives L526, L527 and L528 from the conjecture; L526 gives \(K_C\) by
Lemma H; L527 and L528 give no divergent positive orbit by Lemma I, and Lemma G
contrapositively turns that into \(K_A\). \(\square\)

**What the equivalence costs, stated plainly.**

1. *No weakening of the divergence clause survives.* Let \(K'\) be any
   condition of the form "every block word in \(\mathcal W'\) has
   \(\Phi_j\to\infty\)" with \(\mathcal W'\) contained in \(K_A\)'s word class
   — the natural way to weaken \(K_A\) is to push more forced properties into
   the quantified class. Then \(K_A\Rightarrow K'\) by restriction. If \(K'\)
   is still sufficient for the conjecture, then the conjecture gives \(K_A\)
   by the Theorem, so \(K_A\Rightarrow K'\Rightarrow K_A\): every such \(K'\)
   is *logically equivalent* to \(K_A\), never strictly weaker. The same
   applies to \(K_C\) through Lemma H.
2. *The truth cells are the original problems.* Deciding \(K_A\) is deciding
   whether a positive orbit diverges; deciding \(K_C\) is deciding whether a
   nontrivial positive cycle exists. The 3-adic representative framing of §7 is
   a change of vocabulary, not a reduction in difficulty, and §7 should be read
   that way.
3. *What the coordinate does give.* By (10.2) and (10.3) the anchor coordinate
   splits exactly into an integer seed part \(\nu_j\ge1\) and a fractional
   deposit part \(\Gamma_j\) bounded by \(1+\sum_jR_j^{-1}\). So
   "\(\Phi_j\to\infty\)" is precisely "\(\nu_j\to\infty\)": the whole content
   sits in the integer ladder of least cylinder seeds, and the archimedean
   normalization contributes a bounded remainder. That is the sharp form of the
   coordinate, and it is what an attack on either clause has to move.

**Priority.** The mechanism in Lemma G is L647's mechanism (a) (tier 0), which
states for any word that \(\Phi_j\le B\) infinitely often forces one positive
integer to realize the whole word; L647 runs it on the \(H2_V\)-restricted
corner class. What is recorded here is its pairing with the \(H2_V\)-free
forced package of §3, which is what turns the one-way certificate into an
equivalence. The pigeonhole replaces L647's monotone-ladder route and needs no
monotonicity. Lemmas H and I are elementary quantifier work over L260(T1) and
over L527/L528 as stated.

**Evidence.** The finite mechanisms are checked exactly: the split (10.2) with
its floor (10.3) on 28,602 abstract prefixes (minimum \(\nu=1\), minimum
\(\Phi=4/3\), both attained); cylinder membership plus the full parity run of
\(\nu_j\) to \(m_j\) on 2,358 prefixes; the increment identity (10.4) and its
ledger bound on 7,371 words; the realized ladder on 147 prefixes of four seeds;
Lemma H's dividing-word census on all 6,411 subcritical words through
\(p\le12\), whose realizer set is exactly \(\{1,2\}\); and the sign block
extends with the nonpositive-invariance census (every seed in \(-40..0\)
stays nonpositive over 60 steps — the floor (10.3)'s teeth), sharing the
battery's single truncated-constant control at \((p,k)=(1054,665)\). Ten
planted mutations for these mechanisms die fail-closed alongside the base
battery's thirteen. Nothing here proves \(K_A\), \(K_C\), or any
infinite-word statement.

## 11. Adversarial standing and fresh-parameter pass record

**Standing.**  This card's chain has survived one hostile fresh-parameter
refutation pass: an independent implementation of the
displayed definitions (imports no filed evidence code) attacked the forced
package (F2/F4), the B1 non-wrap pinch, the reverse-realizer split at fresh
block words, the increment identity (10.4), and the period-14 \(K_C\)
census — and refuted nothing.  The leg is preserved runnable at
`evidence/verify/fresh_params.py`.  Author-side scrutiny under the tier
law — one refutation pass, not independent fresh-context verification — and
the card stays **tier 0**.

**Facts of record.**

1. **The equivalence stands at candidate standing dependent on its proved
   inputs, never above it:** L325 (tier 1), L683 (tier 0) and L647's
   MASTER (tier 0) are load-bearing through Lemmas F and B1.  Kernel
   routing therefore internalizes L325's inverse-scale identity and L647's
   MASTER ingredients before kernel use;
   their needed pieces have short displayed derivations.
2. **Lemma G is the load-bearing composition worth naming:** the split
   \(\Phi_j=\nu_j+\Gamma_j\) (\(\nu_j\in\mathbb Z_{\ge1}\), \(\Gamma_j\)
   positive, bounded, increasing) puts the entire content of the
   archimedean divergence statement into an integer ladder, discharging an
   analytic hypothesis by integrality/pigeonhole with no equidistribution
   and no anchored engine.  Its mechanism is L647's mechanism (a)
   (tier 0); the novelty is the pairing with the \(H2_V\)-free forced
   package — a composition, filed as one.
3. **The \(H2_V\)-only route is a failed approach with an explained gap:**
   [[research/spine_potential/reaching_one_iff_kills_l315/leads/anchor_horn_split/_index|anchor_horn_split]]
   identifies the block profile with the checkpoint-depth sequence, reads
   \(H2_V\) as the one-step present-domination inequality with the depth
   capped by \(V\), shows the \((j,1)\) gap word is H1-class (so no \(V\)
   repairs the coverage), and splits \(K_A\) per shell
   (\(K_A^{H1}\Longleftrightarrow L527\),
   \(K_A^{H2}\Longleftrightarrow L528\)) at this card's candidate
   standing.  The cofinal \(H2_V\) word class is NOT contained in the
   H2/L528 horn (explicit counterexample word on that lead) — the clause's
   name records L647's usage, not a horn containment.
4. **\(K_C\) and the integrality card's \(K_0\) are one condition under
   two names** (the definitions of \(c_w\), \(\Delta\), and triviality
   coincide character-for-character;
   [[research/spine_potential/reaching_one_iff_kills_l315/leads/integrality_floor_sufficiency/_index|integrality card]] §2).
   The three sufficiency families on this ladder are one truth cell in
   three coordinates with a shared cycle clause, not three independent
   routes.
