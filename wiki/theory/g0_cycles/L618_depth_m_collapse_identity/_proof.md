---
name: theory/g0_cycles/L618_depth_m_collapse_identity/_proof
title: 'L618 — proof dossier: the depth-\(m\) collapse identity package'
desc: Proof dossier for L618, the depth-m collapse identity package -- imports only L372(iii) Theorem CG and L375(i); the shared (2,3)-deformed continuant recurrence, the adjacent Wronskian, and the cross-conductor divisor law are proved inside the dossier; L337(N1)/(N2)/(N6) are cited as lineage only, never as warrant; every clause is verified by two preserved independent implementations.
tags: []
sources: []
created: 2026-07-30T02:24:28Z
updated: 2026-10-07T20:29:18Z
---

# L618 — proof dossier: the depth-\(m\) collapse identity package

***

**Standing: candidate proof, author-recorded (tier 0); two batch
fresh-context verifications returned refuted-as-stated, the first on the
declared dependencies and the second on this dossier's implementation-count
sentence, all four clauses surviving both; both repairs stand here, and no
verification of the repaired dossier is recorded.** Imports: L372(iii)
Theorem CG (tier 0, author-recorded) — the uniqueness of the nontrivial
cross-level gcd through \(j=16\), consumed by clause (iii)'s
exact-instance sentence; L375(i) (tier 0, author-recorded; its kernel
declaration is retained) — \(\gcd(\rho_j,D_j)=1\). Everything else is proved
inside this dossier: the shared \((2,3)\)-deformed continuant recurrence
(section 1), the adjacent Wronskian (section 1), and the cross-conductor
divisor law (section 4). L337(N1)/(N2)/(N6) record those results' prior
corpus occurrences and are cited as lineage only, never as warrant (the
N2 closed form is also identity (4) inside L372's proof dossier,
checked exactly at \(j=2..13\) by its evidence). No novelty is claimed
for those inputs. Clauses verified by the two preserved independent
implementations — the author evidence (`evidence/main.py`) and the
independent verifier (`evidence/verify/`) — with a methodologically
distinct cross-check (exact rational elimination of the continuant
from the \((\rho,D)\) pairs) riding the evidence.

**Sign-site.** The affine \(+1\) enters this transfer through \(\rho\), the
Böhm--Sontacchi numerator that accumulates the branch carries;
\(D=2^p-3^q\) contains no such datum. In the adjacent determinant its
fingerprint is the Wronskian monomial \(\pm2^{p_{r+1}+p_r-2}\) (proved in
section 1; prior occurrence L337(N2));
after a depth-\(m\) transfer it is that same fingerprint multiplied by the
continuant \(K_{r,j}\). The transported \(+1\) fingerprint's residue class
modulo \(D_j\) is settled below (clause (iii)); its Archimedean size is NOT
— that separation is exactly the usable-collapse obligation on the
[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/_index|area_r_usable_depth_collapse]]
door, and no size bound is part of this claim.

## 1. Notation and the shared recurrence

For the standard ladder

\[
s_n=s_{n-1}^{a_n}s_{n-2},\qquad
(\lvert s_n\rvert,E(s_n))=(q_n,p_n),
\]

write \(\rho_n=\rho(s_n)\), \(D_n=2^{p_n}-3^{q_n}\), and

\[
H_n:=\sum_{t=0}^{a_n-1}
  3^{(a_n-1-t)q_{n-1}}2^{tp_{n-1}},
\quad
A_n:=3^{q_{n-2}}H_n,\quad
B_n:=2^{a_np_{n-1}}.
\]

The bilinear concatenation laws for \(\rho\) and \(D\) give, for
\(G=\rho\) and \(G=D\),

\[
G_n=A_nG_{n-1}+B_nG_{n-2}. \tag{1}
\]

For completeness, if \(u,v\) have length/exponent pairs
\((q_u,p_u),(q_v,p_v)\), direct separation of the two blocks in the
Böhm--Sontacchi sum gives

\[
\rho(uv)=3^{q_v}\rho(u)+2^{p_u}\rho(v).
\]

The same formula holds with \(\rho\) replaced by \(D\), since

\[
3^{q_v}(2^{p_u}-3^{q_u})
+2^{p_u}(2^{p_v}-3^{q_v})
=2^{p_u+p_v}-3^{q_u+q_v}.
\]

Induction on \(a\) therefore gives \(G(u^a)=H_a(u)G(u)\), with
\(H_a(u)=\sum_{t=0}^{a-1}3^{(a-1-t)q_u}2^{tp_u}\); applying the
concatenation formula once more to \(u^av\) proves (1). Thus (1) is derived
here independently; the L337 reference records prior corpus occurrence and
prevents a false novelty claim.

This is exactly L337(N1)'s filed \((2,3)\)-deformed continuant recurrence,
with \(A_n=c_n\), \(B_n=d_n\).

The adjacent Wronskian is likewise proved here. Put \(v_n=(\rho_n,D_n)\)
and \(W_n=\det(v_n,v_{n-1})\). The recurrence just proved gives

\[
W_n=\det(A_nv_{n-1}+B_nv_{n-2},v_{n-1})
    =-B_nW_{n-1}.
\]

From \(s_0=(1)\), \(s_1=(2)\) one has
\(\rho_0=\rho_1=1,\ D_0=-1,\ D_1=1\), hence
\(W_1=-2=(-1)^1 2^{p_1+p_0-2}\).  Since
\(B_n=2^{a_np_{n-1}}\) and
\(p_n=a_np_{n-1}+p_{n-2}\), induction yields

\[
\boxed{\rho_nD_{n-1}-\rho_{n-1}D_n
=(-1)^n2^{p_n+p_{n-1}-2}.}
\]

Thus the adjacent Wronskian used in clause (i) is proved inside L618.
L337(N2) and L372(4) are prior occurrences, not load-bearing premises.

## 2. The exact determinant continuant

Fix \(0\le r<j\).  Define

\[
K_{r,r}=0,\qquad K_{r,r+1}=1,\qquad
K_{r,n}=A_nK_{r,n-1}+B_nK_{r,n-2}\quad(n\ge r+2). \tag{2}
\]

Then

\[
\boxed{\;
\rho_jD_r-\rho_rD_j
=(-1)^{r+1}2^{p_{r+1}+p_r-2}K_{r,j}.
\;} \tag{3}
\]

**Proof.**  Regard \(v_n=(\rho_n,D_n)\).  Iterating (1) from the basis
\((v_{r+1},v_r)\) shows

\[
v_j=K_{r,j}v_{r+1}+L_{r,j}v_r
\]

for some integer \(L_{r,j}\): (2) is precisely the recurrence of the first
coefficient.  Taking the determinant with \(v_r\) kills the second term.
The adjacent Wronskian at level \(r+1\) — proved at the end of section 1 —
is

\[
\det(v_{r+1},v_r)
=\rho_{r+1}D_r-\rho_rD_{r+1}
=(-1)^{r+1}2^{p_{r+1}+p_r-2},
\]

which gives (3).  No division or modular inverse occurs. \(\square\)

An explicit S-unit-sum form follows from (2).  On the path with vertices
\(\{r+2,\ldots,j\}\), choose any matching of adjacent vertices.  Give a
matched edge \((n-1,n)\) weight \(B_n\) and each unmatched vertex \(n\)
weight \(A_n\).  The sum of the products of these weights over all matchings
is \(K_{r,j}\).  Expanding each \(H_n\) makes every summand a \(2,3\)-monomial
with coefficient \(1\).  This is the exact "explicit S-unit sum" a
depth-transfer obligation consumes.

## 3. Depth two and depth three

For \(r=j-2\), (2) gives \(K_{j-2,j}=A_j\), so (3) is exactly L576's W2S:

\[
\rho_jD_{j-2}-\rho_{j-2}D_j
=(-1)^{j-1}3^{q_{j-2}}H_j
 2^{p_{j-1}+p_{j-2}-2}. \tag{4}
\]

When \(a_j=1\), \(H_j=1\), reproducing the pure-monomial instance used by
L576.  This equality is checked predicate-vs-predicate by the evidence,
not merely compared as printed text.

For \(r=j-3\),

\[
K_{j-3,j}=A_jA_{j-1}+B_j
=3^{q_{j-2}+q_{j-3}}H_jH_{j-1}
 +2^{a_jp_{j-1}}, \tag{5}
\]

and hence

\[
\boxed{\;
\rho_jD_{j-3}-\rho_{j-3}D_j
=(-1)^{j-2}2^{p_{j-2}+p_{j-3}-2}
\left(
3^{q_{j-2}+q_{j-3}}H_jH_{j-1}
+2^{a_jp_{j-1}}
\right).
\;} \tag{6}
\]

The cofactor in parentheses is odd and prime to \(3\): its first summand is
odd and divisible by \(3\), while its second is a positive power of \(2\).
Equation (6), rather than a guessed \(\pm3^a2^bT\), is the pinned depth-3
identity.

## 4. The gcd clause is exactly a cross-conductor clause

For every \(r<j\),

\[
\boxed{\quad
\gcd(K_{r,j},D_j)=\gcd(D_r,D_j).
\quad} \tag{7}
\]

All gcds mean positive gcds.

**Proof.**  The power of two multiplying \(K_{r,j}\) in (3) is a unit
modulo odd \(D_j\), so

\[
\gcd(K_{r,j},D_j)
=\gcd(\rho_jD_r-\rho_rD_j,D_j)
=\gcd(\rho_jD_r,D_j).
\]

L375(i), author-recorded at tier 0, gives \(\gcd(\rho_j,D_j)=1\) for the
standard Christoffel necklace and every rotation.  Canceling \(\rho_j\) in
the gcd gives (7). \(\square\)

Thus a depth-transfer gcd request is not an independent property of the
S-unit sum.  It is exactly the old cross-level conductor problem.  The
governing divisor law is likewise proved here.  Let \(g=\gcd(D_i,D_j)\)
and \(d=|p_iq_j-p_jq_i|\).  Modulo \(g\),
\(2^{p_i}\equiv3^{q_i}\) and
\(2^{p_j}\equiv3^{q_j}\).  Raising these congruences to \(q_j,q_i\)
respectively and canceling the unit power of \(2\) gives
\(2^d\equiv1\pmod g\) (\(g\) is odd, every \(D\) being odd).  Raising them
to \(p_j,p_i\) and canceling the unit power of \(3\) gives
\(3^d\equiv1\pmod g\) (\(3\nmid g\), since \(3\mid g\) would force
\(3\mid2^{p_j}\)).  Therefore

\[
\boxed{\gcd(D_i,D_j)\mid\gcd(2^d-1,3^d-1).}
\]

For consecutive levels \(d=1\) (the continued-fraction determinant), so
their conductors are coprime.

In particular the universal reading "\(\gcd(K_{r,j},D_j)=1\) for all
depths" is false:

\[
\gcd(D_4,D_{11})=23
\quad\Longrightarrow\quad
\gcd(K_{4,11},D_{11})=23
\qquad(m=7). \tag{8}
\]

The left equality is an exact finite computation, re-derived by the
evidence; the divisor law proved above ties it to
\(d=|p_4q_{11}-p_{11}q_4|\), and L372(iii)
Theorem CG (tier 0, author-recorded) states this is the unique nontrivial
cross-level gcd through \(j=16\); the exhaustive pair sweep in the
evidence is a control against that row, not a finding.  (L337(N6) records
the divisor law's prior occurrence.)
