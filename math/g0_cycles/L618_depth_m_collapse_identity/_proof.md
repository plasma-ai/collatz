---
name: g0_cycles/L618_depth_m_collapse_identity/_proof
title: 'L618 — proof dossier: the depth-\(m\) collapse identity package'
desc: ...
tags: []
sources: []
created: 2026-07-30T02:24:28Z
updated: 2026-07-30T02:24:28Z
---

# L618 — proof dossier: the depth-\(m\) collapse identity package

**Standing: candidate proof, author-recorded (tier 0); the independent
adversarial audit is the Roadmap's open act.** Imports: L337(N1) (tier 0) —
the shared \((2,3)\)-deformed continuant recurrence; L337(N2) (tier 0 claim;
the identical closed form is also identity (4) inside L372's tier-1 proof
dossier, checked exactly at \(j=2..13\) by its evidence) — the adjacent
Wronskian; L375(i) (tier 2) — \(\gcd(\rho_j,D_j)=1\). No novelty is claimed
for those inputs. Clauses verified by three independent implementations
(different continued-fraction derivations, different \(\rho\) evaluations,
same integers); a fourth, methodologically distinct check (exact rational
elimination of the continuant from the \((\rho,D)\) pairs) rides the
evidence.

**Sign-site.** The affine \(+1\) enters this transfer through \(\rho\), the
Böhm--Sontacchi numerator that accumulates the branch carries;
\(D=2^p-3^q\) contains no such datum. In the adjacent determinant its
fingerprint is the Wronskian monomial \(\pm2^{p_{r+1}+p_r-2}\) (L337(N2));
after a depth-\(m\) transfer it is that same fingerprint multiplied by the
continuant \(K_{r,j}\). The transported \(+1\) fingerprint's residue class
modulo \(D_j\) is settled below (clause (iii)); its Archimedean size is NOT
— that separation is exactly the usable-collapse obligation on the
[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/_index|area_r_usable_depth_collapse]]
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
The adjacent Wronskian at level \(r+1\) — L337(N2)'s claim statement (the
identical closed form is identity (4) inside L372's tier-1 proof dossier) —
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

L375(i), tier 2, gives \(\gcd(\rho_j,D_j)=1\) for the standard
Christoffel necklace and every rotation.  Cancelling \(\rho_j\) in the gcd
gives (7). \(\square\)

Thus a depth-transfer gcd request is not an independent property of the
S-unit sum.  It is exactly the old cross-level conductor problem.  In
particular the universal reading "\(\gcd(K_{r,j},D_j)=1\) for all depths"
is false:

\[
\gcd(D_4,D_{11})=23
\quad\Longrightarrow\quad
\gcd(K_{4,11},D_{11})=23
\qquad(m=7). \tag{8}
\]

L337(N6), tier 0, already records the left equality, and L372(iii)
Theorem CG (tier 1) states this is the unique nontrivial cross-level gcd
through \(j=16\); the exhaustive pair sweep in the evidence is a control
against that row, not a finding.
