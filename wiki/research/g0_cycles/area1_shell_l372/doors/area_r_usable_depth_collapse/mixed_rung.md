---
name: research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/mixed_rung
title: 'Theorem M21-X: the mixed 2+1 rung (bar item 6)'
desc: |
  Candidate Theorem M21-X: at every level j >= 3, every rotation of the
  standard word, and every letter-valid mixed magnitude-2 + magnitude-1
  configuration on its cyclic necklace, D_j does not divide rho(w') --
  uniform over every letter-valid site for j >= 7 (the adjacent carries
  coalesce to one binomial defect before the Wronskian; frames T/H
  close it), definition-first checks at j = 3,4,5,6 in both census
  conventions. Discharges bar item 6 at candidate; a non-author
  re-verification reproduced the mathematics and returned
  refuted-as-stated on the exit contract alone (pre-adjudication,
  contract repaired); bar item 7's audit stays open.
tags: []
sources: []
created: 2026-07-30T02:24:28Z
updated: 2026-10-07T21:24:50Z
---

# Theorem M21-X: the mixed 2+1 rung (bar item 6)

***

**Standing: candidate proof, author-recorded (tier 0); the non-author
audit (bar item 7) is the open act before any tier motion.** A batch
fresh-context non-author re-verification of the dossier as it stood on
2026-07-30
([[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/verify/corner_rescope_report|corner_rescope_report]],
Subject 6) returned **refuted-as-stated**, a pre-adjudication finding
that moves no tier: the two-family classification, coalescence, wrap
transport, endpoint bounds, T/H frames, all-\(j\) closure and both census
conventions were independently reproduced, and the sole deciding defect
was the exit contract of `per_site_certificate.py`, repaired in section 4.
The repaired text has had no further audit.

## Statement

Let

\[
\alpha=\log_2 3,\qquad
\frac{p_j}{q_j}=[1;a_1,\ldots,a_j],\qquad
D_j=2^{p_j}-3^{q_j},
\]

and let \(s_j=(e_0,\ldots,e_{q_j-1})\) be the standard word, with cyclic
indices and heights \(E_0=0,\ E_r=\sum_{i<r}e_i\).  A seam move \((r,d)\)
replaces

\[
(e_{r-1},e_r)\longmapsto(e_{r-1}+d,e_r-d).
\]

A mixed \(2+1\) configuration uses two distinct seams, one with
\(|d|=2\), the other with \(|d|=1\), and has all letters positive.

**Theorem M21-X (candidate proof).** For every \(j\ge 3\), every rotation
of \(s_j\), and every letter-valid mixed \(2+1\) configuration on that
cyclic standard necklace, \(D_j\nmid\rho(w')\).  Equivalently, the
quantifier runs over every absolute cyclic seam pair of \(s_j\).  For every
\(j\ge7\) the
exclusion is uniform over every letter-valid site in the two families
below.  At \(3\le j\le6\) the letter-valid statement is an exact finite
verification.

Consequently this mixed component of the metric area-\(3\) shell supplies
no integer cycle of \(x\mapsto(3x+c)/2^e\), for either \(c=+1\) or
\(c=-1\), on either sign of the integers, at a standard convergent cell.

This says nothing about the three-distinct-unit component of area \(3\),
about area \(4\), about nonconvergent cells, or about L526.

## 1. Classification and the sign-site

The \(+1\) in \(3x+1\) enters the cycle equation through the carry sum

\[
\rho(w)=\sum_{i=0}^{q-1}3^{q-1-i}2^{E_i}.
\]

A seam move changes exactly the summand at its moved height.  If \(d=+1\)
the increment is \(+2^{E_r}3^{q-1-r}\); if \(d=-1\) it is
\(-2^{E_r-1}3^{q-1-r}\).  For \(|d|=2\), the factors
\(2^{\pm2}-1\) give \(+3\) and \(-3/4\).  This is the sign-site: the
coefficient \(13\) and the negative shifted monomial below are produced
by the carry summands, not appended after the fact.

Because every letter of \(s_j\) is \(1\) or \(2\), a magnitude-\(2\)
move creates a nonpositive letter unless the unit move repairs the same
letter.  Hence the seams must be cyclically adjacent, and (after naming
the first seam \(r\)) exactly two oriented patterns remain:

\[
\begin{array}{c|c|c}
\text{family}&\text{moves}&\text{letter-validity}\\ \hline
P_r&(r,+2),(r+1,+1)&e_r=e_{r+1}=2,\\
N_r&(r,-1),(r+1,-2)&e_{r-1}=e_r=2.
\end{array}
\]

Conversely those displayed local conditions make every resulting letter
positive.  Thus these are exactly the mixed \(2+1\) configurations:
two formal patterns at each of the \(q\) cyclic adjacent pairs.

When the two seams are interior in the displayed cut, adding their two
carry increments gives the exact identities

\[
\begin{aligned}
\rho(P_r)-\rho(s_j)
 &= 13\,2^{E_r}3^{q-r-2}, \tag{M+}\\
\rho(N_r)-\rho(s_j)
 &=-2^{E_r-1}3^{q-r}.       \tag{M-}
\end{aligned}
\]

For example, in (M+) the two terms are
\(3\cdot2^{E_r}3^{q-r-1}\) and
\(2^{E_r+2}3^{q-r-2}\), hence the coefficient \(9+4=13\).
In (M-) they are \(-3\) and \(-6\) times
\(2^{E_r-1}3^{q-r-2}\), hence \(-9\).

At a wrap site these are **not** asserted as literal differences of the
two carry numerators in the original cut: changing the first letter changes
all later displayed heights.  What survives, and what divisibility needs, is
the following equivalent hit congruence.  If \(w=uv\), \(|u|=i\),
\(E(u)=h\), then the concatenation identity gives

\[
3^i\rho(uv)-2^h\rho(vu)=-D_j\rho(u).
\]

Thus rotation changes \(\rho\) by a \(2\)-\(3\) unit modulo \(D_j\).
Rotate both the base word and the perturbed word by the same cut
\(i=r-1\pmod q\), choosing the representative for which the two seams
become \(1,2\).  Divisibility of the perturbed numerator is unchanged by
this rotation, even though its transport unit can differ from the base
word's unit.  In the rotated cut (M+)/(M-) is an exact local identity.
Multiplying its hit congruence by the *base word's* transport unit
\(2^h3^{-i}\) changes the rotated base numerator back to \(\rho_j\) and
changes the defect to a single Laurent monomial.  Hence it proves an
equivalence of hit conditions of the form (2), rather than an equality
between the original-cut numerator difference and that Laurent monomial.

This also shows invariance of the defect representative under

\[
(r,E_r)\longmapsto(r+q,E_r+p),
\]

because \(2^p3^{-q}\equiv1\pmod {D_j}\).  All inverse powers here live
only in \((\mathbb Z/|D_j|\mathbb Z)^\times\), where
\(\gcd(6,D_j)=1\).
For (M+) choose the unique lift

\[
-1\le r\le q-2,\quad c=13,\quad V=E_r,\quad B=q-r-2;
\]

for (M-) choose

\[
1\le r\le q,\quad c=1,\quad V=E_r-1,\quad B=q-r.
\]

In both cases

\[
0\le B\le q-1,\qquad q-B=r+\delta\ge1,
\quad
\delta=\begin{cases}2&(M+),\\0&(M-),\end{cases}                 \tag{1}
\]

and the hit condition has the form

\[
\rho_j+\eta c2^V3^B\equiv0\pmod {D_j},\qquad \eta\in\{\pm1\}.   \tag{2}
\]

The endpoint \(r=-1\) in (M+) means \(E_{-1}=E_{q-1}-p=-e_{q-1}\);
the endpoint \(r=q\) in (M-) means \(E_q=p\).  No rational
divisibility assertion is being made: negative powers occur only as
units in the displayed residue ring and are cleared by the normalization
below.

## 2. Inputs and the binomial collapse

Write

\[
p=p_j,\ q=q_j,\quad p'=p_{j-1},\ q'=q_{j-1},\quad
q^+=q_{j+1},\quad D=D_j,\ U=D_{j-1},
\]

\[
A=p+p'-2,\qquad Q=\log_3q^+,\qquad M=|D|.
\]

The proof consumes the following named facts from L372 (live ledger:
proved, tier 0):

\[
\rho_jU-\rho_{j-1}D=(-1)^j2^A,                               \tag{W}
\]

\[
\frac3{10}\frac{3^q}{q^+}<M,\qquad
|U|<\frac45\frac{3^{q'}}q,                                  \tag{S}
\]

\[
r\alpha-\frac{21}{10}\le V\le r\alpha+\frac{11}{10},          \tag{V}
\]

and, for every \(j\ge7\),

\[
q-q'\ge\frac{16}{5}Q+12.                                    \tag{LC}
\]

Provenance, for the audit: all four are proof-internal facts of L372's
tier-0 dossier, not clauses of its statement — (W) is its `_proof.md`
identity (4); (S) is its "Size facts used throughout" block (the lower
bound at level \(j\), the upper bound at level \(j-1\)); (V) is the
balanced-path corollary there, for \(v_m\in\{E_m,E_m-1\}\) exactly as
lifted here; (LC) is its master condition Cond+(\(j\)), whose \(j\ge7\)
coverage (numerically at \(7\le j\le13\), via L328 for all \(j\ge14\))
is L372's own chain.  A fidelity audit of this rung reads those proof
sites, not L372's statement block.

For interior \(r\), (V) is L372's balanced-path bound for
\(V\in\{E_r,E_r-1\}\).  At the three possible endpoints it follows
directly: \(E_0=0\), \(E_{-1}\in\{-2,-1\}\), and
\(E_q-1=p-1=q\alpha+\theta_j-1\), with
\(|\theta_j|\le1/12\).  The same continued-fraction bound gives
\(|p'-q'\alpha|\le1/12\).  Both \(\theta\) bounds are the standard
best-approximation inequality \(|p_n-q_n\alpha|<1/q_{n+1}\) with
\(q_{n+1}\ge q_4=12\) for every \(n\ge3\); the evidence machine-checks
\(\theta_{j-1}\) per level, and the top level's \(\theta_j\) rests on
exactly this displayed bound.

At \(j\ge7\), \(q\ge306\), so (S) gives the coefficient estimate

\[
c|U|\le13|U|<\frac{52}{5q}3^{q'}<3^{q'}.                     \tag{3}
\]

Multiplying (2) by \(U\) and using (W), a hit would force

\[
C:=\varepsilon2^A+\eta cU2^V3^B\equiv0\pmod D,               \tag{4}
\]

where \(\varepsilon=(-1)^j\); only the magnitudes and the facts
\(2\nmid cU\), \(3\nmid cU\) will matter.  The apparent three-monomial
L576 problem has therefore collapsed to a binomial: adjacency made the
two defect terms coalesce before the Wronskian was applied.

## 3. The two normalization frames

The normalization rule is elementary and is proved here rather than
consumed from L576 (open).  In a monomial of (4), replacing
\((a,b)\) by \((a+tp,b-tq)\) does not change its residue modulo \(D\),
because \(2^p3^{-q}\equiv1\).  A common \(2^\lambda3^\mu\) is a unit
and may then be removed.

Before splitting frames, note that \(A-V\ge1\) uniformly, including
the lifted endpoints.  In (M+), \(r=-1\) gives \(V<0\), while for
\(0\le r\le q-2\) the \(q-r\) remaining positive letters give
\(V=E_r\le p-(q-r)\le p-2\).  In (M-), for \(1\le r\le q\),
\(V=E_r-1\le p-(q-r)-1\le p-1\).  Thus respectively
\(A-V\ge p'\) or \(A-V\ge p'-1\), and the latter is positive for
\(j\ge7\).

### Frame T

Use T when

\[
r\ge q'+Q+4.                                                  \tag{5}
\]

Divide (4) by \(2^V\):

\[
C_T=\varepsilon2^{A-V}+\eta cU3^B.                            \tag{6}
\]

This integer is nonzero.  If \(B\ge1\), its first term is nonzero
modulo \(3\) and the second vanishes modulo \(3\).  If \(B=0\), its
first term is even and its second term is odd.

Let \(\ell=\log_3 2<1\).  From the lower half of (V) and
\(|\theta_j|,|\theta_{j-1}|\le1/12\),

\[
\log_3 2^{A-V}
\le q+q'-r+\ell\left(\theta_j+\theta_{j-1}+\frac1{10}\right)
<q+q'-r+1.                                                    \tag{7}
\]

By (3), the other term is \(<3^{q'+B}\), which is at most
\(3^{q+q'-r}\) in either family.  Hence (5) puts both magnitudes below
\(3^{q-Q-3}\), and

\[
0<|C_T|<2\,3^{q-Q-3}
=\frac2{27}\frac{3^q}{q^+}
<\frac3{10}\frac{3^q}{q^+}<M.                                \tag{8}
\]

### Frame H

If (5) fails, trade the defect monomial once:

\[
(V,B)\longmapsto(V+p,B-q).
\]

Remove the common \(3^{B-q}\) and the smaller of
\(2^A,2^{V+p}\).  There are two cases.

If \(V\le p'-2\), the normalized integer is

\[
C_H=\varepsilon2^{p'-2-V}3^{q-B}+\eta cU.                     \tag{9}
\]

If \(V\ge p'-2\), it is

\[
C_H=\varepsilon3^{q-B}+\eta cU2^{V-p'+2}.                     \tag{10}
\]

(At equality the displays agree.)  Both are nonzero modulo \(3\):
by (1) the first term is divisible by \(3\), while the second is not.

For (9), (V) gives

\[
\log_3\!\left(2^{p'-2-V}3^{q-B}\right)
<q'-r+1+r+\delta\le q'+3,
\]

and \(c|U|<3^{q'}\).  For (10), its first term is at most
\(3^{r+2}\), while

\[
V-p'+2
\le(r-q')\alpha+\frac{191}{60}
<(r-q')\alpha+4
\]

and (3) put its second term below \(3^{r+4}\).  Since H means
\(r<q'+Q+4\), every H-term is therefore below
\(3^{q'+Q+8}\).  Finally (LC) gives

\[
q-Q-(q'+Q+8)
\ge\frac65Q+4>4,
\]

so

\[
0<|C_H|
<2\,3^{q'+Q+8}
<2\,3^{q-Q-4}
=\frac2{81}\frac{3^q}{q^+}
<\frac3{10}\frac{3^q}{q^+}<M.                                \tag{11}
\]

Thus neither frame can be divisible by \(D\).  T and H partition every
letter-valid M21 site, proving the \(j\ge7\) statement.

The case split at \(j=7\) is forced, not stylistic: the per-site
certificate (section 4) shows the H-frame size leg genuinely FAILS at
five sites of \(j\in\{3,4,6\}\), and the coefficient budget (3) fails
at \(j=3\) (\(j=5\) passes both, matching L372's note that Cond+ holds
at \(j=5\)).  The finite base below \(j=7\) is therefore closed by the
exact tables, never by the frames.

## 4. Exact base and computation

The finite base \(j=3,4,5,6\) is checked definition-first.  Two
conventions are stated separately:

1. **cyclic:** \(P_r,N_r\) for every \(r\in\mathbb Z/q\mathbb Z\),
   exactly \(2q\) formal configurations;
2. **interior fixed-cut:** the subset \(1\le r\le q-2\), exactly
   \(2(q-2)\) formal configurations; rotations are not multiplied in.

The evidence lives in `evidence/mixed_rung/`, four independent exact
programs (stdlib only, deterministic). Exit contract, repaired after
an independent verification report (`evidence/verify/corner_rescope_report.md`,
which exhibited the archived per-site checker exiting 0 under a
mutation creating 104 analytic size failures): `census.py`,
`independent_audit.py`, and `kill_tests.py` exit 0 iff all their
checks pass; `per_site_certificate.py` exits 0 iff its failure set
equals EXACTLY the certified baseline — the five base-level size
failures named in section 3, nothing else — so any analytic-level
failure, any witness failure, and any deviation at the base levels
flips it to exit 1 (`kill_tests.py` in its tracked-layout mode takes
`--proof ../../mixed_rung.md`):

- `census.py` independently certifies the continued-fraction prefix by
  integer power comparisons, constructs the standard words, enumerates
  both conventions through \(j=13\), and tests divisibility with integer
  arithmetic.  It also checks the wrap transport identity, (W), (S),
  (LC), every coordinate and witness predicate, and the exact H/T
  envelope inequalities per analytic level \(7\le j\le13\).
- `per_site_certificate.py` upgrades the per-level envelopes to a
  per-site certificate: at every letter-valid site it classifies the
  frame by exact power comparison and verifies the exact integer size
  bound against \(M\) together with the mod-2/mod-3 nonvanishing
  witness.
- `independent_audit.py` rebuilds perturbed words directly at
  \(3\le j\le8\) and constructs actual T/H integers at the analytic
  levels, sharing no code with `census.py`; it also records the one
  deliberate letter-invalid mismatch (the rejected strengthening below).
- `kill_tests.py` runs bar item 7's five mechanical kill tests against
  the recorded artifacts (a document/artifact audit, not an independent
  recomputation).

Executed results (reproduced byte-identically across independent re-runs):

- cyclic letter-valid configurations over \(3\le j\le13\):
  \(146{,}008\), zero hits;
- interior letter-valid configurations: \(145{,}996\), zero hits;
- per-site certificate: all \(146{,}008\) sites certified
  (\(64{,}711\) frame T, \(81{,}297\) frame H), zero witness failures,
  zero size failures at every analytic level \(7\le j\le13\) — the only
  size failures anywhere are the five base-level sites named in
  section 3;
- zero wrap-transport or normalization failures;
- an independent direct-word audit exhibits the known letter-invalid
  formal hit at \(j=3\), while every letter-valid row remains hit-free;
- all four planted controls flip (coefficient divisible by \(3\),
  lost parity bit, strict-size equality, planted divisibility hit).

Re-run, from this directory:

```sh
python3 evidence/mixed_rung/census.py evidence/mixed_rung/output
python3 evidence/mixed_rung/per_site_certificate.py
python3 evidence/mixed_rung/independent_audit.py evidence/mixed_rung/output/independent
python3 evidence/mixed_rung/kill_tests.py evidence/mixed_rung/output/kill \
  --proof mixed_rung.md --census-dir evidence/mixed_rung/output
```

The machine part proves only the stated finite range and exact algebraic
predicates.  Uniformity for \(j\ge14\) is the displayed proof using
L372's (LC), not extrapolation from the census.

**Rejected strengthening.** An early draft said (M+)/(M-) and the exclusion
held at all \(2q\) *formal* sites, including letter-invalid moves.  The
independent direct-word audit refuted that extension at
\((j,\mathrm{branch},r)=(3,N,3)\): the moved word
\((2,1,1,0,4)\) is a direct hit, while the coalesced M- formula is not.
The reason is exact: the coefficient \(-9\) uses the local condition
\(e_r=2\), which letter validity supplies.  The theorem above is therefore
restricted to the intended M21 letter-valid family.

## 5. Fences and rename test

- **L5:** the proof consumes the integer closure congruence and the seam
  position jointly; it is not an Archimedean real relaxation.
- **L118:** every exclusion couples the global conductor-size window to
  a residue witness; no local parity cylinder is claimed restrictive.
- **L167:** no descent functional or finite-observable certificate is
  constructed.
- **Twin and \(c\)-scaling:** \(c=\pm1\) factors outside \(\rho\) in
  \(xD=c\rho\), so divisibility is unchanged.  The known nonconvergent
  \(3n-1\) twin cycle is outside the statement.
- **Predicate-vs-predicate:** at depth \(m=2\) this proof uses only the
  adjacent Wronskian (W); no L618 depth predicate is silently renamed.
- **Novelty/rename test:** this is not L576's two-defect size table with
  constants renamed.  The decisive new observation is that the legal
  adjacent \(2+1\) pair coalesces to one carry monomial *before*
  collapse, reducing the problem from three collapsed monomials to two.
  The remaining T/H normalization is a self-contained one-defect
  transport with the new coefficient bound \(13|D_{j-1}|<3^{q_{j-1}}\).
