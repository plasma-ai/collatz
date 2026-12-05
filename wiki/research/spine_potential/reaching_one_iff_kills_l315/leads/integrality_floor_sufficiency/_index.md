---
name: research/spine_potential/reaching_one_iff_kills_l315/leads/integrality_floor_sufficiency
desc: |
  Tier-0 conditional-sufficiency lead. K^s combines a two-fifths
  cyclic spread floor for affine carries modulo 2^p-3^k with
  geometric persistence of the tape seed's binary digits on DIV*. It
  weakens to the base nonvanishing/infinite-support pair K; a
  cylinder argument and L260/L315 (tiers 0, 2) give the candidate
  certificate K^s => K => Collatz. Repetition invariance attains a
  15/37 upper bound on any universal spread-floor constant; the
  universal floor and both strengthened prongs remain open.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T00:00:00Z
updated: 2026-12-05T07:13:33Z
---

# research/spine_potential/reaching_one_iff_kills_l315/leads/integrality_floor_sufficiency

[[research/spine_potential/reaching_one_iff_kills_l315/leads/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/leads/integrality_floor_sufficiency/evidence/_index|evidence/]]: Exact standard-library base and rigidity censuses, cylinder checks,
signed-cycle controls, integer-power sign battery, and fail-closed
planted-mutation audit for the integrality-floor sufficiency lead.

***

**Status: open; tier 0. Outcome: Candidate proof awaiting adversarial audit.**
The conditional implication is the asset. Neither strengthened prong is
proved. The exhaustive census is finite evidence only, and no sentence below
promotes it to a universal statement.

## 1. Map, carry, and residue notation

Use the shortcut map

\[
T(x)=\begin{cases}(3x+1)/2,&x\text{ odd},\\x/2,&x\text{ even}.
\end{cases}
\]

A finite binary word is time ordered,
\(w=(w_0,\ldots,w_{p-1})\in\{0,1\}^p\). Put

\[
k=|w|_1,\qquad
c_w=\sum_{\substack{0\le i<p\\w_i=1}}
3^{\#\{j:i<j<p,\ w_j=1\}}2^i .
\tag{1}
\]

Thus the formal composite along \(w\) is

\[
A_w(x)=\frac{3^k x+c_w}{2^p}.
\tag{2}
\]

This is L260(T1)'s convention (tier 0). Call the profile **subcritical**
when

\[
\Delta=\Delta(p,k):=2^p-3^k>0.
\tag{3}
\]

All sign decisions use the integer comparison \(2^p\gtrless3^k\); a decimal
for \(\log_2 3\) is never a deciding input.

Let \(\sigma\) be cyclic left rotation. For \(0\le j<p\), define the canonical
carry residue

\[
r_j(w):=[c_{\sigma^j w}]_\Delta\in\{0,1,\ldots,\Delta-1\}
\tag{4}
\]

and its cyclic spread

\[
\operatorname{spr}_\Delta(w)
:=\max_{0\le j<p}r_j(w)-\min_{0\le j<p}r_j(w).
\tag{5}
\]

A word is **trivial** when it is a rotation of a positive power of \(10\).
This is a word property, not an orbit predicate.

For an infinite word \(w=(w_0,w_1,\ldots)\), put

\[
O_N=\sum_{i<N}w_i,\qquad C_0=0,\qquad
C_{N+1}=3^{w_N}C_N+w_N2^N,
\tag{6}
\]

\[
R_N(w):=[-C_N3^{-O_N}]_{2^N},\qquad
\nu(w)=\lim_N R_N(w)\in\mathbb Z_2,
\tag{7}
\]

and

\[
P_N=\frac{3^{O_N}}{2^N},\qquad
S_N=\frac{C_N}{3^{O_N}}
=\sum_{i<N}w_i2^i3^{-O_{i+1}}.
\tag{8}
\]

The residues in (7) are compatible: reducing the \(N+1\) expression modulo
\(2^N\) deletes \(w_N2^N\) and cancels \(3^{w_N}\). Define the positional
condition

\[
\operatorname{DIV}^*(w):\Longleftrightarrow
P_N(1+S_N)\longrightarrow+\infty.
\tag{9}
\]

Equations (6)--(9) use notation displayed on L601 (tier 0), but no assertion
of L601 is consumed. The needed algebra is reproved in Section 5.

## 2. The base keyhole condition \(K\)

The base condition is \(K=K_0\wedge K_1\), where:

**\(K_0\), cycle-carry nonvanishing.** For every \(p\ge1\), every \(k\ge1\)
with \(2^p>3^k\), and every nontrivial word
\(w\in\{0,1\}^p\) with \(k\) ones,

\[
\Delta(p,k)\nmid c_w.
\tag{K0}
\]

**\(K_1\), tape integrality obstruction.** For every infinite binary word
\(w\),

\[
\operatorname{DIV}^*(w)\quad\Longrightarrow\quad
\nu(w)\text{ has infinitely many nonzero binary digits}.
\tag{K1}
\]

Equivalently in \(\mathbb Z_2\), the conclusion says
\(\nu(w)\notin\mathbb Z_{\ge0}\). Precisely the nonnegative rational integers
have terminating binary expansions in \(\mathbb Z_2\).

These are equivalence-grade base statements, not proposed simplifications.
\(K_0\) is the Böhm--Sontacchi cycle equation in carry notation. \(K_1\) is
the unrestricted DIV* tape statement already rendered on the
tape-coordinate lead. Their role here is to make the weakening and the
sufficiency certificate explicit without relying on the tier-0 tape bridges.

## 3. The strengthened condition \(K^{\mathrm s}\)

The candidate condition is
\(K^{\mathrm s}=\mathrm{KH1}\wedge\mathrm{KH2}\).

**KH1, two-fifths cyclic carry-spread floor.** Under exactly the quantifiers
of \(K_0\),

\[
5\operatorname{spr}_\Delta(w)\ \ge\ 2\Delta.
\tag{KH1}
\]

This is deliberately an integer-exact normalized floor. It asks the finite
rotation window of the carry ensemble to occupy at least two fifths of its
conductor. No logarithm, real approximation, or anchored effective bound
occurs in it. Lemma R below exhibits an infinite family with normalized spread
exactly \(15/37\), placing the staged constant \(2/5\) exactly \(1/185\) below
that explicit obstruction value. It does not prove that \(15/37\) is the universal
infimum; the corresponding sharp floor remains open.

**KH2, eventual geometric-window digit persistence.** If
\(\nu(w)=\sum_{j\ge0}\epsilon_j2^j\), with
\(\epsilon_j\in\{0,1\}\), then for every infinite word \(w\),

\[
\operatorname{DIV}^*(w)\quad\Longrightarrow\quad
\exists N_0\ge1\ \forall N\ge N_0\ \exists j\
(N\le j<2N\ \wedge\ \epsilon_j=1).
\tag{KH2}
\]

The onset \(N_0=N_0(w)\) is a witness carried by any truth certificate; no
uniform onset is assumed. The assertion is intentionally stronger than
nontermination: it forbids arbitrarily late multiplicatively large zero gaps
in the binary support. Its truth is open and may be false.

## 3a. Repetition invariance and an attained upper bound for a universal floor

Write

\[
\rho(w):=\frac{\operatorname{spr}_\Delta(w)}{\Delta}\in[0,1)
\]

for the normalized cyclic carry spread of a subcritical word \(w\), so that
KH1 reads \(\rho(w)\ge2/5\).

**Lemma R (repetition invariance).** Let \(b\) be a word of profile \((q,a)\)
with \(2^q>3^a\), let \(m\ge1\), and put
\(\Delta_1=2^q-3^a\) and \(\Delta_m=2^{qm}-3^{am}\). Then
\(\Delta_1\mid\Delta_m\) and, for every \(0\le j<qm\),

\[
r_j(b^m)=\frac{\Delta_m}{\Delta_1}\,r_{j\bmod q}(b),
\qquad\text{hence}\qquad
\rho(b^m)=\rho(b).
\tag{R}
\]

*Candidate proof.* The multiplier of \(A_b\) is
\(\lambda=3^a/2^q\in(0,1)\), so both \(A_b\) and \(A_b^m\) have unique fixed
points. The affine identity \(A_{b^m}=A_b^m\) shows that these fixed points
coincide:

\[
\frac{c_{b^m}}{\Delta_m}=\frac{c_b}{\Delta_1}=:x_0.
\]

For each \(j\), \(\sigma^j(b^m)=(\sigma^{j\bmod q}b)^m\), so the same
identity applies to the corresponding rotated fixed points. Also
\(\Delta_1\mid\Delta_m\), since \(X-Y\mid X^m-Y^m\). If
\(x_j=\lfloor x_j\rfloor+f_j\), its canonical carry residue at conductor
\(\Delta_1\) is \(\Delta_1f_j\), while that at conductor \(\Delta_m\) is
\(\Delta_mf_j\). Thus the residues, and then their max-minus-min spread,
scale by \(\Delta_m/\Delta_1\); normalization cancels the scale. \(\square\)

Every nonempty finite word is \(b^m\) for a unique primitive word \(b\), and
Lemma R is blind to \(m\). Therefore KH1 holds if and only if it holds for
primitive nontrivial subcritical words. A primitive-necklace census through
period \(P\), together with Lemma R, covers all words through period \(P\).

The block \(b=001101\) has \((p,k,\Delta)=(6,3,37)\) and
\(\rho(b)=15/37\). Hence the infinite family \((001101)^m\) has
\(\rho=15/37\) for every \(m\ge1\). For \(m=1,\ldots,6\), the exact margins

\[
5\operatorname{spr}-2\Delta=\Delta/37
\]

are respectively
\(1,91,6553,439075,28632241,1846812331\). Consequently every universal
KH1-style floor \(\rho(w)\ge c\) with \(c>15/37\) is false. This proves the
explicit attained **upper bound** \(c\le15/37\) for any valid universal
constant; it does not prove that equality is universally valid.

The natural sharp candidate is

\[
\mathrm{KH1}^{\sharp}:\qquad
37\operatorname{spr}_\Delta(w)\ \ge\ 15\Delta
\tag{KH1\(^\sharp\)}
\]

under exactly \(K_0\)'s quantifiers. Since \(15/37>2/5\),
\(\mathrm{KH1}^{\sharp}\Rightarrow\mathrm{KH1}\), so this is a numerically
stronger candidate rung in the weakening ladder. It is tight on the displayed
infinite family if true. No realized word separating KH1 from
\(\mathrm{KH1}^{\sharp}\) is known, so strictness on the actual word domain is
not asserted. Its truth is open; calling \(15/37\)
the actual universal infimum would require precisely the missing proof of
\(\mathrm{KH1}^{\sharp}\).

Exact finite evidence extends the KH1 census through \(p\le22\): the primitive
nontrivial subcritical necklaces were scanned, including 163,293 at \(p=22\),
with no violation and finite-census infimum \(15/37\). Lemma R closes every
nonprimitive word through the same cap. Each enumerated representative is
checked canonical and unique, and each period's count is independently matched
against the exact fixed-weight primitive-necklace formula

\[
\frac1p\sum_{d\mid\gcd(p,k)}\mu(d)\binom{p/d}{k/d}.
\]

Here \(\mu\) is the Möbius function; the eligible fixed-weight counts are
summed over the subcritical \(k\)'s, with the trivial \((10)\) necklace removed.

Two residue engines were cross-checked on every word through \(p\le14\): the
definition \(r_j=c_{\sigma^jw}\bmod\Delta\), and the recurrence

\[
r_{j+1}=3^{w_j}r_j2^{-1}\pmod\Delta
\]

induced by (12).

## 4. Orbit-free vocabulary audit

The four displayed conditions (K0), (K1), (KH1), and (KH2) quantify only over
finite or infinite binary words and integer parameters.

- \(K_0\) and KH1 use only the size of the S-unit conductor
  \(2^p-3^k\), divisibility of the affine carry, canonical residues modulo the
  conductor, and a finite window spread. This is the conductor/coset side of
  the keyhole vocabulary. L568's unconditional dictionary (tier 0) explains
  why such residues are digit ledgers; its conditional inventory clause is
  not used and supplies no warrant here.
- \(K_1\) and KH2 use only the 2-adic seed determined by a word and the
  support of its binary digits. L690--L692 (each tier 0) show that, on their
  stated admissible ladders, residue readings determine the seed up to the
  recorded translate fibers and that the two-rung decoder recovers each
  finite residue outside \(\{0,1\}\). This licenses a keyhole-coordinate
  rendering of the digit statement; the implication certificate does not
  consume those tier-0 rows.

No orbit appears in a quantifier of \(K\) or \(K^{\mathrm s}\). Orbits enter
only in the contraposition proving sufficiency.

## 5. Self-contained cylinder lemmas

**Lemma 1 (finite word and residue).** If an integer \(n\) realizes the first
\(N\) letters of \(w\), and \(x_N=T^N(n)\), then

\[
2^Nx_N=3^{O_N}n+C_N.
\tag{10}
\]

Conversely, every integer congruent to \(R_N(w)\pmod{2^N}\) realizes that
length-\(N\) word.

*Candidate proof.* Formula (10) follows by induction. If its \(N\)-th
letter is \(b=w_N\), multiplication by the next branch gives

\[
2^{N+1}x_{N+1}
=3^b(3^{O_N}n+C_N)+b2^N
=3^{O_{N+1}}n+C_{N+1}.
\]

For the converse, induct on \(N\). Compatibility of \(R_{N+1}\) with \(R_N\)
gives the earlier letters. Divisibility of
\(3^{O_{N+1}}n+C_{N+1}\) by \(2^{N+1}\), after (10) is divided by \(2^N\),
says \(3^b x_N+b\) is even. For \(b=0\) this forces \(x_N\) even; for \(b=1\)
it forces \(x_N\) odd. Hence the prescribed next branch is legal. \(\square\)

**Lemma 2 (exact scale and squeeze).** On any positive integer seed \(n\)
realizing \(w\),

\[
x_N=P_N(n+S_N),\qquad
P_N(1+S_N)\le x_N\le nP_N(1+S_N).
\tag{11}
\]

*Candidate proof.* Induction in (6) also gives
\(C_N=3^{O_N}S_N\), so (10) gives the identity. Since \(n\ge1\) and
\(S_N\ge0\),
\(1+S_N\le n+S_N\le n(1+S_N)\); multiply by \(P_N>0\). \(\square\)

**Lemma 3 (actual seed equals the 2-adic seed).** If the positive integer
\(n\) realizes all of \(w\), then \(\nu(w)=n\) in \(\mathbb Z_2\).

*Candidate proof.* Reducing (10) modulo \(2^N\) gives
\(n\equiv-C_N3^{-O_N}=R_N(w)\pmod{2^N}\) for every \(N\). Equality follows
in the inverse limit. \(\square\)

These lemmas are not an invocation of L601. The executable evidence checks
the recurrence and both directions of the prefix construction on exact finite
instances; the displayed induction is the universal argument.

## 6. The implication certificate

The certificate factors through L315 exactly.

### CERT-A: \(K_0\Longrightarrow\mathrm{kill}(L526)\)

Assume \(K_0\), and let \(n\ge1\) satisfy \(T^p(n)=n\). Let \(w\) be the first
\(p\) parity letters and \(k=|w|_1\).

1. If \(k=0\), then \(T^p(n)=n/2^p\ne n\), so \(k\ge1\).
2. L260(T2), tier 0, says that no positive integer realizes a supercritical
   periodic schedule, and equality \(3^k=2^p\) is impossible. Hence
   \(2^p>3^k\), exactly the sign side quantified by \(K_0\).
3. L260(T1), tier 0, gives the unique fixed point
   \(n=c_w/(2^p-3^k)=c_w/\Delta\). Thus \(\Delta\mid c_w\).
4. If \(w\) is not trivial, this contradicts \(K_0\). If it is a rotation of
   \((10)^m\), L260(T1)'s unique 2-adic realizer of the infinite word is \(1\)
   in the \(10\) phase and \(2\) in the \(01\) phase. Thus \(n\in\{1,2\}\).

Therefore every positive \(T\)-periodic point is \(1\) or \(2\), exactly
L526's statement.

### CERT-B: \(K_1\Longrightarrow\mathrm{kill}(L527)\wedge\mathrm{kill}(L528)\)

Assume \(K_1\), and suppose a positive seed \(n\) had a divergent orbit in the
kernel's sense \(x_N\to+\infty\). Let \(w\) be its parity word. Lemma 2 gives

\[
P_N(1+S_N)\ge x_N/n\longrightarrow+\infty,
\]

so \(\operatorname{DIV}^*(w)\) holds. Lemma 3 gives
\(\nu(w)=n\in\mathbb Z_{\ge1}\), whose binary expansion has finite support.
This contradicts \(K_1\). Hence no divergent positive orbit exists at all.
In particular there is neither a divergent orbit of the L527 horn nor one of
the L528 horn, so both kills hold. No predicate about pd times or checkpoint
depths is needed: the certificate proves the stronger no-divergence statement.

### CERT-C: \(K^{\mathrm s}\Longrightarrow K\) (weakening certificate)

First, divisibility of the carry is invariant under rotation. Directly from
(1), if \(b=w_0\),

\[
2c_{\sigma w}=3^b c_w+b\Delta.
\tag{12}
\]

Because \(\Delta\) is odd, (12) shows that
\(\Delta\mid c_w\) implies \(\Delta\mid c_{\sigma w}\). Iterating this
forward implication around the finite cycle of rotations
(\(\sigma^p w=w\)) shows that \(\Delta\mid c_{\sigma^j w}\) for every
\(j\). If \(\Delta\mid c_w\), every \(r_j(w)\) is therefore zero and
\(\operatorname{spr}_\Delta(w)=0\), contradicting KH1 because
\(\Delta>0\). Thus KH1 implies \(K_0\).

Second, KH2 supplies a nonzero digit in \([N,2N)\) for every
\(N\ge N_0(w)\). Taking unbounded \(N\) gives nonzero digits at unbounded
positions, so the support is infinite. Thus KH2 implies \(K_1\). The
weakening is genuine on the ambient digit space: support at
\(2^{2^m}\), \(m\ge0\), is infinite but has arbitrarily late empty dyadic
windows. Whether the DIV* restriction admits such sparse support is precisely
part of KH2's open truth question.

Together, \(K^{\mathrm s}\Rightarrow K\).

### Pillar conclusion

L315 (tier 2, kernel declaration Collatz.L315.claim) states

\[
\mathrm{CollatzConjectureC}
\Longleftrightarrow
\mathrm{kill}(L526)\wedge\mathrm{kill}(L527)\wedge\mathrm{kill}(L528).
\]

CERT-A, CERT-B, and CERT-C therefore give the conditional chain

\[
\boxed{K^{\mathrm s}\Longrightarrow K
\Longrightarrow\mathrm{CollatzConjectureC}.}
\tag{13}
\]

This is an author-recorded candidate proof. Its load-bearing corpus rows are
only L260 (tier 0) and L315 (tier 2). L568 and L690--L692 are coordinate
context at tier 0; L601 supplies notation only. L419, refuted as stated, is
not used. No Stewart/Yu/Bugeaud-type anchored effective bound is imported.

## 7. Completion pair, transfer, and the \(+1\) sign-site

The completion pair is the Archimedean size of residues in
\([0,\Delta)\) against the 2-adic binary support of \(\nu(w)\). The conductor
also carries the \(2\)-versus-\(3\) congruence. KH1 prices a finite cyclic
window on the Archimedean side; KH2 prices every geometric digit window on
the 2-adic side.

The cycle transfer is L260(T1)'s exact identity
\(x_w=c_w/(2^p-3^k)\). The divergence transfer is Lemma 1's cylinder identity
\(2^Nx_N=3^{O_N}n+C_N\). Both preserve the additive carry rather than
discarding it.

The \(+1\) enters at each odd letter in \(c_w\) and \(C_N\). More explicitly,
for the signed odd branch \((3x+c)/2\), \(c\in\{+1,-1\}\),
L260(T2-sigma), tier 0, gives

\[
x_w(c)=\frac{c\,c_w}{2^p-3^k}.
\tag{14}
\]

Thus positive periodic cores for \(c=+1\) can occur only on the subcritical
side, precisely where KH1 is stated; positive cores for \(c=-1\) occur only
on the supercritical side. The implication mechanism is algebraically
sign-uniform, but the truth of the condition is not: the sign selects the
criticality side on which the residue floor must hold.

The exact twin control makes this material. For the \(3n-1\) cycles

\[
\{1\},\qquad \{5,7,10\},\qquad
\{17,25,37,55,82,41,61,91,136,68,34\},
\]

the profiles and supercritical conductors are respectively
\((1,1,1)\), \((3,2,1)\), and \((11,7,139)\), where the triple is
\((p,k,3^k-2^p)\). At the displayed starting phases the carries are
\(1,5,2363=139\cdot17\); every rotation is likewise zero modulo its
conductor. Therefore the verbatim supercritical twin of KH1 is false. The
evidence verifies all fifteen rotations and the signed dynamics exactly.

The sign battery also carries the corner
\((p,k)=(1054,665)\): exact powers give \(3^{665}>2^{1054}\), while the
truncation \(1.5849=15849/10000\) would give the wrong inequality
\(15849\cdot665<10000\cdot1054\). The truncation is a control only.

## 8. A proved truth stratum for the base \(K_1\)

The eventually-periodic part of \(K_1\) follows from L260(T2), rather than
from the finite census.

Let \(w\) have an eventually periodic tail of period \(q\) with \(a\) ones.
The formal scale \(G_N=P_N(1+S_N)\) obeys

\[
G_{N+1}=\begin{cases}G_N/2,&w_N=0,\\(3G_N+1)/2,&w_N=1.
\end{cases}
\]

Across one tail period this is an affine map with multiplier \(3^a/2^q\)
and nonnegative intercept. If \(3^a<2^q\), every period phase is bounded;
equality is impossible. Hence DIV* forces \(3^a>2^q\).

If \(\nu(w)\) were a nonnegative integer, Lemma 1 would make \(w\) its actual
parity word. The seed cannot be zero because its all-zero word fails DIV*.
L260(T2), tier 0, excludes a positive integer realizing an eventually
supercritical periodic schedule. Therefore \(\nu(w)\) is not a nonnegative
integer. It is nevertheless a rational 2-adic integer: the eventually
periodic word has a rational fixed-point tail, and a finite prefix applies
inverse affine branches. Binary long division for a rational with odd
denominator is eventually periodic. Since its expansion does not terminate,
the eventual binary period contains a \(1\), so its zero gaps are bounded.
Choosing \(N_0\) larger than the preperiod and the maximum zero gap proves
KH2 as well as \(K_1\) on the eventually-periodic DIV* stratum. Nothing here
touches the aperiodic stratum where the open truth problem lives.

## 8a. A proved stratum for KH1 and the circle-coordinate reading

**Lemma S (the \(k=1\) stratum).** For every \(p\ge3\), every word of profile
\((p,1)\) satisfies KH1 and even \(\mathrm{KH1}^{\sharp}\).

*Candidate proof.* Such a word is a rotation of \(1\,0^{p-1}\), with
\(\Delta=2^p-3\), and its rotated carries are
\(\{2^j:0\le j<p\}\). Since \(2^{p-1}<2^p-3\) for \(p\ge3\), these are
already the canonical residues. Hence

\[
\operatorname{spr}_\Delta=2^{p-1}-1
\]

and

\[
5\operatorname{spr}_\Delta-2\Delta
=5(2^{p-1}-1)-2(2^p-3)=2^{p-1}+1>0.
\]

For the sharp candidate,

\[
37(2^{p-1}-1)-15(2^p-3)=7\cdot2^{p-1}+8>0.
\]

Thus both inequalities hold. \(\square\)

Lemma R closes this stratum under repetition, so the same conclusions hold on
every \((0^{p-1}1)^m\). Along the primitive \(k=1\) stratum,
\(\rho\to1/2\).

**Circle-coordinate reading (equivalent formulation, not a reduction).** Put
\(t_j=r_j(w)/\Delta\in[0,1)\). Dividing (12) by \(\Delta\), and then reducing
modulo one, gives

\[
2t_{j+1}\equiv3^{w_j}t_j\pmod1.
\tag{C}
\]

Thus the normalized carry ensemble is a finite cyclic path of the inverse
branches of multiplication by \(2\), with optional multiplication by \(3\),
at rational points whose denominators divide \(\Delta=2^p-3^k\). In the
distinguished representatives \([0,1)\), KH1 says that the coordinate range
\(\max_jt_j-\min_jt_j\) is at least \(2/5\), and
\(\mathrm{KH1}^{\sharp}\) replaces \(2/5\) by \(15/37\). “Coordinate range”
is essential here: this is not the intrinsic quotient-metric diameter on
\(\mathbb R/\mathbb Z\). Indeed, for \(w=100\), \(\Delta=5\) and the residue
set is \(\{1,2,4\}\): its canonical coordinate range is \(3/5\), whereas its
intrinsic circle diameter is only \(2/5<15/37\). Thus the unqualified sharp
circle-diameter reading is false even though the coordinate statement holds.

Equation (C) is an equivalent reformulation of the same residue data, not a
weakening and not a proved reduction. It identifies a possible truth domain in
the \(\times2,\times3\) dynamics of torsion points on
\(\mathbb R/\mathbb Z\), while retaining the canonical cut needed by the
spread. Exact evidence checks (C) on all 6,409 subcritical nonzero words with
\(3\le p\le12\). Whether existing circle-dynamics results imply a uniform
coordinate-range floor for these particular finite paths remains open.

No priority is claimed. Fixed-point invariance under repetition is classical
in the Böhm--Sontacchi cycle-rational setting, and (C) is elementary. Lemma R's
residue scaling, the attained \(15/37\) upper bound, and Lemma S are recorded
here only as author-recorded tier-0 candidate mathematics relative to this
page's surveyed frontier.

## 8b. A proved stratum at \(k=2\), and the census through \(p\le24\)

**Lemma T (the \(k=2\) stratum).** Let \(p\ge4\) and let \(w\) be a nontrivial
word of profile \((p,2)\), so \(\Delta=2^p-9>0\). Write the two cyclic gaps
between the one-positions as \(\{d,p-d\}\) with \(1\le d\le p-d\), and put
\(e=p-d\). Then \(w\) satisfies KH1 and \(\mathrm{KH1}^{\sharp}\).

*Candidate proof.* The rotation class's carries are read off (1) directly. A
rotation carrying one-positions \(a<b\) has \(c=3\cdot2^a+2^b\), because exactly
one one follows position \(a\); the rotations with \(b-a=d\) give
\(2^a(3+2^d)\) for \(0\le a<e\), and those with \(b-a=e\) give
\(2^a(3+2^e)\) for \(0\le a<d\). That is all \(p\) rotations.

*Case \(d\ge2\) and \(e\ge5\).* The largest carry is
\(2^{e-1}(3+2^d)=2^{p-1}+3\cdot2^{e-1}\), and
\(2^{p-1}+3\cdot2^{e-1}<2^p-9\) because \(2^{e+d-1}\ge4\cdot2^{e-1}\) and
\(2^{e-1}\ge16>9\). Hence every carry is already canonical, so

\[
\operatorname{spr}_\Delta(w)=2^{p-1}+3\cdot2^{e-1}-2^d-3,
\]

the minimum being \(3+2^d\). The two margins are then exactly

\[
5\operatorname{spr}_\Delta-2\Delta=2^{p-1}+15\cdot2^{e-1}-5\cdot2^d+3,
\qquad
37\operatorname{spr}_\Delta-15\Delta
=7\cdot2^{p-1}+111\cdot2^{e-1}-37\cdot2^d+24,
\]

and both are positive: \(2^{p-1}=2^{d+e-1}\ge16\cdot2^d>5\cdot2^d\) gives the
first, and \(7\cdot2^{p-1}\ge112\cdot2^d>37\cdot2^d\) the second.

*Case \(d=1\), \(p\ge5\).* Here \(e=p-1\) and the carries are \(5\cdot2^a\) for
\(0\le a\le p-2\) together with \(2^{p-1}+3\). Exactly one carry exceeds the
conductor: \(5\cdot2^{p-2}-\Delta=2^{p-2}+9\), while \(5\cdot2^{p-3}+9<2^p\) and
\(2^{p-1}+3<2^p-9\) for \(p\ge5\). So the canonical residues are

\[
\{5\cdot2^a:0\le a\le p-3\}\cup\{2^{p-2}+9\}\cup\{2^{p-1}+3\},
\]

with maximum \(5\cdot2^{p-3}\) (it exceeds \(2^{p-1}+3\) because
\(2^{p-3}>3\)) and minimum \(5\). Hence
\(\operatorname{spr}_\Delta=5\cdot2^{p-3}-5\) and

\[
5\operatorname{spr}_\Delta-2\Delta=9\cdot2^{p-3}-7>0,
\qquad
37\operatorname{spr}_\Delta-15\Delta=65\cdot2^{p-3}-50>0 .
\]

*Remaining cells.* The two cases leave only \(p=4\) at \(d=1\) and \(d\ge2\)
with \(e\le4\), i.e. \(p\le8\) throughout: the six pairs
\((p,d)\in\{(4,1),(5,2),(6,2),(6,3),(7,3),(8,4)\}\) —
\((4,2)\) is the trivial word \(1010\), which K0's quantifiers exclude. Each of
the six is verified by direct exact enumeration. \(\square\)

Two exact consequences worth recording. The smallest KH1 margin anywhere on the
\(k\le2\) strata is \(1\), attained at \(p=4\), \(d=1\) (the word \(1100\),
\(\Delta=7\), \(\operatorname{spr}_\Delta=3\)) — the same corner the base census
records as its worst floor cell — and the smallest normalized spread on the
whole \(k=2\) stratum is \(\rho=3/7\). Since \(3/7>15/37\) by the integer
comparison \(3\cdot37=111>105=15\cdot7\), the whole \(k\le2\) region sits
strictly above the \(15/37\) obstruction value: the census infimum \(15/37\)
is a \(k=3\) phenomenon, carried by \(001101\), not a \(k\le2\) one.

**Census extension.** An independent primitive-necklace census reaches
\(p\le24\): the per-period eligible counts match the exact
Möbius/binomial primitive-necklace formula at every period, the totals are
326,419 at \(p=23\) and 645,920 at \(p=24\) (1,320,953 through \(p\le24\)),
there is no KH1 and no \(\mathrm{KH1}^{\sharp}\) violation, and the census
infimum is still exactly \(15/37\) at \(001101\). With Lemma R this covers every
word through period 24. Consequently no realized word separating KH1 from
\(\mathrm{KH1}^{\sharp}\) exists below period 25: a separating witness, if one
exists at all, needs \(p\ge25\). This is finite evidence only and promotes
nothing to a universal statement.

**Scope and honesty.** Lemma T proves KH1 and \(\mathrm{KH1}^{\sharp}\) on the
strata \(k\in\{1,2\}\) for every period, and the census proves them on every
word through period 24. Both leave the universal statements open — the open
truth question lives at \(k\ge3\) with \(p\) unbounded, exactly where the
\(15/37\) obstruction value is attained. Nothing here touches KH2, and the
certificate (13) is unchanged. No priority is claimed: the two-one carry
\(3\cdot2^a+2^b\) is immediate from the Böhm--Sontacchi cycle-rational
convention, and the case analysis is elementary; only its use as a proved KH1
stratum is recorded here.

**Bar-1 audit.** Every quantifier in Lemma T ranges over periods, gaps,
conductors \(2^p-9\), canonical residues, and their spreads. No orbit, no
starting integer, and no anchored effective estimate enters the statement, the
proof, or the evidence.

**Extremal family and stratified probe (finite evidence).** Beyond the all-\(k\)
census, the low-\(k\) strata can be pushed much further by enumerating rotation
classes through their one-position sets containing \(0\). Doing so gives, with
no KH1 and no \(\mathrm{KH1}^{\sharp}\) violation anywhere:

| stratum | periods scanned | anchored one-position sets | least \(\rho\) | minimizer |
| --- | --- | --- | --- | --- |
| \(k=3\) | \(p\le60\) | 34,215 | \(15/37\) | \(110100\) at \(p=6\) |
| \(k=4\) | \(p\le40\) | 91,374 | \(74/175\) | \(11010100\) at \(p=8\) |
| \(k=5\) | \(p\le30\) | 142,484 | \(350/781\) | \(1101010100\) at \(p=10\) |

Every minimizer is a member of one family: \(w_k=1\,1\,(0\,1)^{k-2}\,0\,0\) of
length \(2k\), conductor \(\Delta_k=4^k-3^k\). Its exact spreads are \(3\), \(15\),
\(74\), \(350\), \(1562\), \(\ldots\), and for \(4\le k\le40\) they obey the exact
closed form

\[
\operatorname{spr}_{\Delta_k}(w_k)=2^{2k-1}-2\cdot3^{k-1},
\qquad
37\operatorname{spr}_{\Delta_k}-15\Delta_k=\tfrac72\,4^k-29\cdot3^{k-1}>0 ,
\]

so \(\rho(w_k)\) increases strictly in \(k\) on \(3\le k\le40\) and tends to
\(1/2\). The family therefore attains \(\mathrm{KH1}^{\sharp}\) with equality at
exactly one member, \(k=3\), \(w_3=110100\sim001101\): within this family the
\(15/37\) value is an isolated minimum rather than the start of a descending
trend. That is finite evidence, not a proof; the truth question for
\(\mathrm{KH1}^{\sharp}\) now has a sharp target — show
\(\rho(w)\ge15/37\) for all nontrivial subcritical \(w\), with equality only on
the rotations and repetitions of \(001101\).

**Lemma U (window dichotomy).** Let \(w\) be nontrivial subcritical, let
\(m=\min_jr_j(w)\), and write \(s=\operatorname{spr}_\Delta(w)\). Then

\[
s\ \ge\ \min\Bigl(m,\ \frac{\Delta-m}{2}\Bigr).
\]

*Candidate proof.* A subcritical word has at least one \(0\) letter (an all-ones
word has \(2^p<3^p\)). Fix \(j\) with \(w_j=0\). By (12), \(2r_{j+1}\equiv
r_j\pmod\Delta\) with both residues in \([0,\Delta)\), so either
\(r_j=2r_{j+1}\) or \(r_j=2r_{j+1}-\Delta\). In the first case
\(r_j-r_{j+1}=r_{j+1}\ge m\) while \(r_j-r_{j+1}\le s\), giving \(m\le s\). In
the second, \(r_{j+1}-r_j=\Delta-r_{j+1}\le s\) forces
\(r_{j+1}\ge\Delta-s\), and \(r_{j+1}\le m+s\) then gives
\(m+2s\ge\Delta\). \(\square\)

The bound is unconditional and orbit-free, and it is what a KH1 violator has to
survive: if \(5s<2\Delta\) then either \(m\le s<2\Delta/5\) — the residues cluster
near the bottom of the conductor — or \(m\ge\Delta-2s>\Delta/5\), with every
residue then confined to \([\Delta-2s,\Delta)\). It does not by itself give the
\(2/5\) floor (its least slack over \(s\) is \(1/7\) of the conductor, at
\(w=1100\)), and no sentence here claims otherwise. Exact check: the inequality
holds on all 26,405 nontrivial subcritical words through \(p\le14\), with
119,022 branch-A and 68,947 branch-B zero-steps observed.

A companion exact identity, from summing (12) around the rotation cycle: writing
\(2r_{j+1}=3^{w_j}r_j-\varepsilon_j\Delta\) and
\(A=\sum_{w_j=1}r_j\), \(B=\sum_{w_j=0}r_j\),

\[
A-B=\Delta\sum_j\varepsilon_j ,
\]

since \(2\sum_jr_j=3A+B-\Delta\sum_j\varepsilon_j\). Verified on all 112,876
nontrivial subcritical words through \(p\le16\), where
\(\varepsilon_j\in\{-1,0\}\) at a \(0\) letter and \(\varepsilon_j\in\{-1,0,1,2\}\)
at a \(1\) letter. So the signed carry-residue sum is an exact multiple of the
conductor — a second unconditional constraint on any hypothetical violator.

**Lemma W (the extremal family, closed form).** For \(k\ge2\) let
\(w_k=1\,1\,(0\,1)^{k-2}\,0\,0\), of length \(p=2k\) with \(k\) ones and
conductor \(\Delta_k=4^k-3^k\). Its canonical carry residues are exactly

\[
r_0=2^{2k-1}-3^{k-1},\quad r_1=2^{2k-2},\quad
r_{2+2t}=2^{2k-3-2t}3^{t+1},\quad r_{3+2t}=2^{2k-4-2t}3^{t+1}
\ (0\le t\le k-3),
\]
\[
r_{2k-2}=2\cdot3^{k-1},\qquad r_{2k-1}=3^{k-1}.
\]

Hence \(\min_jr_j=3^{k-1}\),
\(\max_jr_j=\max\bigl(2^{2k-1}-3^{k-1},\,3\cdot2^{2k-3}\bigr)\) — the first
argument winning exactly for \(k\ge4\), by \(2^{2k-3}>3^{k-1}\iff(4/3)^{k-1}>2\)
— and therefore

\[
\operatorname{spr}_{\Delta_k}(w_k)=
\begin{cases}
3\cdot2^{2k-3}-3^{k-1},&k\in\{2,3\},\\
2^{2k-1}-2\cdot3^{k-1},&k\ge4,
\end{cases}
\qquad
37\operatorname{spr}-15\Delta_k=
\begin{cases}
6,&k=2,\\
0,&k=3,\\
\tfrac72 4^k-29\cdot3^{k-1}>0,&k\ge4 .
\end{cases}
\]

**Consequently \(\rho(w_k)\ge15/37\) for every \(k\), with equality exactly at
\(k=3\)** — i.e. exactly at \(w_3=110100\), a rotation of \(001101\).

*Candidate proof.* Anchor: the one-positions of \(w_k\) are \(0,1\) and the odd
\(2t+1\) for \(1\le t\le k-2\), so by (1)
\(c_{w_k}=3^{k-1}+2\sum_{t=0}^{k-2}3^{k-2-t}4^t=2^{2k-1}-3^{k-1}\), which is
below \(\Delta_k\) (equivalent to \(2\cdot3^{k-1}<2^{2k-1}\)) and hence equals
\(r_0\). Each listed value is likewise below \(\Delta_k\). It remains to check the
rotation recurrence \(2r_{j+1}=3^{w_j}r_j-\varepsilon_j\Delta_k\) at each step,
which is pure algebra: at \(j=0\) (letter 1),
\(3r_0-2r_1=3\cdot2^{2k-1}-3^k-2^{2k-1}=\Delta_k\); at \(j=1\) (letter 1),
\(3r_1=3\cdot2^{2k-2}=2r_2\); at \(j=2+2t\) (letter 0), \(r_{2+2t}=2r_{3+2t}\);
at \(j=3+2t\) with \(t\le k-4\) (letter 1),
\(3r_{3+2t}=2^{2k-4-2t}3^{t+2}=2r_{4+2t}\); at the last one letter
\(j=2k-3\), \(r_{2k-3}=4\cdot3^{k-2}\) and \(3r_{2k-3}=4\cdot3^{k-1}=2r_{2k-2}\);
at \(j=2k-2\) (letter 0), \(r_{2k-2}=2r_{2k-1}\); and closing the cycle at
\(j=2k-1\) (letter 0), \(2r_0-r_{2k-1}=2^{2k}-3\cdot3^{k-1}=\Delta_k\). Every
\(\varepsilon_j\in\{-1,0,1\}\) as required, so the list is the residue cycle.
\(\square\)

This makes the \(15/37\) value's status exact rather than empirical: the very
family that caps every universal floor constant at \(15/37\) satisfies the sharp
floor \(\mathrm{KH1}^{\sharp}\) at every one of its members, with equality at a
single one. The remaining open question is unchanged — whether some word outside
this family dips below \(15/37\) — and Lemma W does not answer it.

**Lemma U\(''\) (run-length sharpening).** If \(w\) has a cyclic run of \(z\)
consecutive zero letters, then \((2^z-1)m\le s\) or \(m+2s\ge\Delta\).
*Proof.* Along the run, each step is \(r_j=2r_{j+1}\) or
\(r_j=2r_{j+1}-\Delta\); if any step takes the second branch the argument of
Lemma U gives \(m+2s\ge\Delta\), and if all \(z\) take the first then
\(r_{j}=2^zr_{j+z}\), so \(r_j-r_{j+z}=(2^z-1)r_{j+z}\ge(2^z-1)m\) while
\(r_j-r_{j+z}\le s\). \(\square\)
So a KH1 violator with a long zero run must have an extremely small least
residue: \(m\le s/(2^z-1)<2\Delta/\bigl(5(2^z-1)\bigr)\), or else every residue
lies in \([\Delta-2s,\Delta)\). Checked exactly on all 26,405 nontrivial
subcritical words through \(p\le14\), no violation.

## 9. Truth domains

The two prongs are independently decidable research targets.

- **KH1 / K0:** exponential Diophantine arithmetic, subgroup-coset
  distribution modulo the S-unit conductors \(2^p-3^k\), and equivalently
  the \(\times2,\times3\) circle-coordinate dynamics in Section 8a. The
  concrete object is the finite carry ensemble
  \(\{[c_{\sigma^j w}]_\Delta:0\le j<p\}\); KH1 asks for a uniform lower bound
  on its canonical-coordinate spread. This is a min-gap/spread problem, not
  an orbit predicate.
- **KH2 / K1:** 2-adic digit combinatorics of the inverse parity map
  \(w\mapsto\nu(w)\) restricted to the positional DIV* subshift. KH2 asks
  whether every sufficiently late geometric binary window meets the support.
  A truth certificate must carry the word-dependent onset \(N_0(w)\). Through the
  L690--L692 decoder rows at tier 0, finite digit windows can also be
  expressed in keyhole residues, but those rows are not support for (13).

KH1 and KH2 may be attacked separately. Falsity of either does not affect
the certificate (13); it only falsifies this particular sufficient premise.

## 10. Published-frontier survey and exact delta

No novelty is claimed for the base conditions, cylinder algebra, or the fact
that a stronger premise can imply the conjecture. The possible new object is
the particular cyclic-spread/digit-window pair; no priority claim is made.

1. **Korec--Znám sufficient residue classes.** [[../library/korec_znam_1987_note_3x1/_index|Korec and Znám,
   *A Note on the 3x+1 Problem*, Amer. Math. Monthly 94 (1987), 771--772
   (card claims checked)]],
   prove sufficiency of classes \(a\pmod{p^n}\) when \(p\) is an odd prime
   with \(2\) a primitive root modulo \(p^2\) and \(p\nmid a\); these have
   density \(p^{-n}\), arbitrarily small. A later survey records an announced
   density-zero set without supplied details, so it is not counted as a
   published theorem.
   Their hypothesis is orbit-shaped: proving convergence on a set whose
   orbits merge with all others suffices. \(K^{\mathrm s}\) instead has no
   restricted-orbit premise and speaks only about conductor residues and
   2-adic digits.

2. **Monks sufficient sets.** [[../library/monks_2006_ap_sufficiency/_index|Kenneth M. Monks,
   *The Sufficiency of Arithmetic Progressions for the 3x+1 Conjecture*,
   Proc. Amer. Math. Soc. 134 (2006) (card claims checked)]],
   proves every nonconstant arithmetic
   progression \(A+B\mathbb N\), \(B\ne0\), is sufficient; the paper gives
   analogous divergence and cycle sufficiency. This subsumes the
   arbitrary-small-density progression phenomenon. It is still an orbit
   intersection/merging theorem. The present condition changes domain:
   its truth cell is a residue/digit theorem, not verification on starting
   integers.

3. **Böhm--Sontacchi cycle equations.** [[../library/bohm_sontacchi_1978_cycles_given_length/proposition_5|Corrado Böhm and
   Giovanna Sontacchi, *On the existence of cycles of given length in
   integer sequences like ...*, Atti Accad. Naz. Lincei, Rend. 64 (1978),
   260--264 (card claims checked)]], give the rational
   fixed-point/cycle criterion obtained from parity exponents. \(K_0\) is
   essentially that criterion rewritten as \(\Delta\nmid c_w\), and no
   novelty is claimed for it. KH1 adds a quantitative lower bound on the
   spread of all cyclic carry residues; it is more than mere nonintegrality.

4. **Simons--de Weger and the finite \(m\)-cycle frontier.** Simons and de
   Weger, Acta Arith. 117 (2005), 51--70, carded with the authors' 2010
   revision v1.44 (the published text has \(m\le68\)), whose Theorem
   3(b) excludes nontrivial \(m\)-cycles for \(m\le75\) using Archimedean
   linear forms and computational Diophantine approximation. The strongest published rung
   recorded in the library is Hercher's 2023 extension to \(m\le91\).
   KH1, if true, covers every word length and number of local minima at once.
   No anchored Baker/Stewart/Yu/Bugeaud estimate enters its statement,
   certificate, or evidence; those works are survey frontier only under CV1.

5. **Berg--Meinardus functional equations.** [[../library/berg_meinardus_1994_functional_equations/_index|Berg and Meinardus,
   *Functional Equations Connected with the Collatz Problem*, Results Math.
   25 (1994), 1--12 (card claims checked)]],
   give two exact analytic equivalents involving forward
   generating functions and a linear functional equation; their 1995
   follow-up ([[../library/berg_meinardus_1995_collatz_functional_equations/_index|Rostock.
   Math. Kolloq. 48, 11--18; card claims checked]]) develops the same
   frame and restates both without proof. A Dirichlet-series
   version with a one-dimensional-nullspace condition generated by
   \(\zeta\), attributed to Meinardus, is in neither print: they have
   no Dirichlet series and no zeta function; the corpus holds no source for
   it, so that clause is unchecked.
   These are exact reformulations, not easier sufficient premises.
   \(K^{\mathrm s}\) is a stronger arithmetic/digit condition with a direct
   pillar-factored implication; it makes no function-space claim.

6. **Bernstein and Bernstein--Lagarias.** Bernstein, Proc. AMS 121 (1994),
   gives a non-iterative 2-adic statement; Bernstein--Lagarias, Canad. J.
   Math. 48 (1996), gives the full conjugacy of \(T\) on \(\mathbb Z_2\) to
   the Bernoulli shift and the explicit parity-vector map. This is the
   closest published body to \(K_1\). The base statement uses their classical
   seed coordinate on the restricted DIV* class; KH2 strengthens exclusion
   of nonnegative integers to one nonzero digit in every dyadic window. The
   conjugacy alone cannot prove this because \(\mathbb Z_{\ge0}\) is Haar-null
   in \(\mathbb Z_2\).

Primary or cataloged source locations used for this survey include
library/bernstein_1994_noniterative_2adic/,
library/bernstein_lagarias_1996_conjugacy_map/,
library/simons_de_weger_2010_mcycles_bounds/,
and library/hercher_2023_no_mcycles_91/hercher_2023_no_mcycles_91.pdf. Bibliographic
cross-checks: [Korec--Znám DOI](https://doi.org/10.1080/00029890.1987.12000716),
[Monks author PDF](https://monks.scranton.edu/files/pubs/SufficiencyRev4.pdf),
[Böhm--Sontacchi primary scan](https://www.bdim.eu/item?id=RLINA_1978_8_64_3_260_0),
and [Berg--Meinardus DOI](https://doi.org/10.1007/BF03323136).

## 11. Delta from neighboring corpus leads

- tape_coordinate_spine and keyhole_shell_rendering give equivalence-grade
  renderings. This lead does not re-derive them: it files a stronger
  sufficient premise and proves its implication without consuming their
  tier-0 bridge rows.
- bare_spine_composition enumerates exact reading fibers and preserves all
  shell difficulty. KH1/KH2 instead assert new truth on residue/digit
  coordinates; the fiber enumeration is neither assumed nor needed.
- keyhole_coordinate_intrinsics and L690--L692 describe fidelity of the
  coordinate. Here they provide only the optional reading of KH2 in keyhole
  coordinates.
- conditional_routes_market assesses possible theorem suppliers. KH1 is the
  deliverable a subgroup-coset truth theorem would have to decide, not an
  import of any market channel.
- L568's orbit_selection_functional and endpoint_height_reach concern
  anchored completion windows and integer-lift/height data. KH1 is a finite
  cyclic carry-residue spread with no completion inventory, lift, or orbit
  height. order_coupling_law is explicitly \(+1\)-blind; KH1 contains the
  affine carry and its sign-site.

Thus the lead is not another coordinate equivalence, not the refuted L419
inventory, and not an anchored effective-engine import.

## 12. Exact evidence scope and limitation

The full driver exhausts every nonzero word of length \(p\le18\):

- 453,148 subcritical words, of which exactly 18 are rotations of powers of
  \(10\), and exactly those 18 have \(\Delta\mid c_w\);
- 453,130 nontrivial subcritical words and 26,902 nontrivial cyclic necklaces;
- per-\((p,k)\) minimum nonzero residues, recorded in output/results.json;
- KH1 on every censused necklace, with smallest recorded margin
  \(5\operatorname{spr}-2\Delta=1\), attained at
  \(p=4,k=2,\Delta=7,w=1100\).

It also checks 453,148 instances of the exact carry-rotation identity (12),
512 actual-seed cylinder prefixes, 152 constructed arbitrary
word prefixes, 653 2-adic compatibility reductions, 512 exact DIV* squeeze
instances, all fifteen rotations of the three signed twin cycles, and seven
integer-power sign corners. A fifth rigidity block separately checks Lemma R
on five explicit blocks through six repetitions and on every subcritical base
word through period 10 at repetitions two and three, the \((001101)^m\) family,
the primitive KH1 census through \(p\le22\), both residue engines through
\(p\le14\), Lemma S through \(p\le24\), and the circle congruence through
\(p\le12\), together with the exact `100` coordinate-versus-metric control.
Thirteen planted mutations cover every top-level check and are required to die.

These computations establish only their declared finite instances. They do
not prove KH1 beyond \(p=22\), do not prove
\(\mathrm{KH1}^{\sharp}\) beyond that cap, do not sample the universal
quantifier in KH2, and do not prove the Collatz conjecture. The exact open
obligations are the truth of KH1 for all nontrivial subcritical words and KH2
for all DIV* words. Conditional on those two statements, (13) is the claimed
implication.

## How to verify

From the evidence directory run

~~~sh
python main.py
~~~

or, without writing into the preserved output snapshot,

~~~sh
python main.py /tmp/integrality-floor-check
~~~

Exit zero means every standard check and every mutation-death requirement
passed in that run.

## 13. Base-K reverse assembly

**Status: candidate proof awaiting adversarial audit; tier 0.**  The base
clauses are equivalence-grade, and the reverse assembly is displayed here
explicitly:

\[
 K \quad\Longleftrightarrow\quad \mathrm{CollatzConjectureC}.
\]

*Candidate proof.*  The forward direction is this card's filed
\(K\Rightarrow\) Collatz chain (via L315, proved, tier 2).  For the
reverse, suppose no positive orbit diverges and \(K_1\) failed: the failing
word \(w\) has DIV* (9) and \(\nu(w)\) a nonnegative integer with finite
binary support.  \(\nu(w)=0\) is impossible — Lemma 1's converse would
force the all-zero word, whose scale \(P_N(1+S_N)=2^{-N}\to0\) is not
DIV*.  Thus \(\nu(w)\ge1\); Lemma 1's converse makes it realize all of
\(w\), and the left inequality of Lemma 2 sends its orbit to infinity — a
divergent positive orbit, contradiction.  Hence no-divergence implies
\(K_1\).  Similarly, failure of \(K_0\) gives the positive fixed point
\(c_w/\Delta\) of a nontrivial periodic word by L260(T1), a positive
periodic point outside \(\{1,2\}\); so the cycle kill implies \(K_0\).
With L315, \(K\Longleftrightarrow\mathrm{CollatzConjectureC}\) at
candidate-proof standing. \(\square\)

This is an iff-component; \(K^s\Rightarrow K\) remains a strictly stronger
*proposed* premise whose truth is open.

## 14. Adversarial standing and fresh-parameter pass record

**Standing.**  This card's chain has survived one hostile fresh-parameter
refutation pass: an independent implementation of
the displayed definitions (imports no filed evidence code) attacked the
rotation identity at fresh periods (25, 29, 31), the full period-25
necklace census (the first unfiled period — 1,188,151 eligible words, 0
KH1 violations, 0 sharp-floor violations, 0 divisible carries, with the
census scope certified against Burnside's count and the fixed-weight
necklace formula), repetition scaling with the exact \(15/37\) attainment
at \((001101)^{37}\) and \((001101)^{41}\), and the KH1-to-\(K_0\) seam —
and refuted nothing.  The leg is preserved runnable at
`evidence/verify/fresh_params.py`.  Author-side scrutiny under the tier
law — one refutation pass, not independent fresh-context verification — and
the card stays **tier 0**.

**Facts of record.**

1. **Cell grades:** \(K_0\Longleftrightarrow\) L526's cycle kill
   (iff-component, via L260 T1–T2 at tier 0, kernel-shaped);
   \(K_1\Longleftrightarrow\) no divergent positive \(T\)-orbit
   (iff-component — forward filed, reverse in §13, self-contained route
   kernel-shaped; identifying it with the existing L601 tape
   declaration stays WAIT-blocked but is unnecessary);
   \(K\Longleftrightarrow\) Collatz (full base iff, §13);
   \(K^s\Rightarrow K\Rightarrow\) Collatz (sufficient implication, not an
   iff — KH1/KH2 are the open content).
2. **Universal floor constants \(c>15/37\) are dead:** \((001101)^m\)
   attains exactly \(15/37\) for every \(m\) (Lemma R plus the exact base
   computation, both tier-0 in-tree; prose judgment, not a theorem-cited
   wall).  The universal sharp floor \(c=15/37\) (\(37\,\mathrm{spr}\ge
   15\Delta\)) is an open truth cell no finite census can close.
3. **\(K_0\) and the anchor card's \(K_C\) are one condition under two
   names**
   ([[research/spine_potential/reaching_one_iff_kills_l315/leads/anchor_coordinate_sufficiency/_index|anchor card]] §2):
   the three sufficiency families on this ladder are one truth cell in
   three coordinates with a shared cycle clause, not three independent
   routes.
