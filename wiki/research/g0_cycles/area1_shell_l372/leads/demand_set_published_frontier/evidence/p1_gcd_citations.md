---
name: research/g0_cycles/area1_shell_l372/leads/demand_set_published_frontier/evidence/p1_gcd_citations
title: P1 citation audit
desc: |
  Primary-source citation audit for the gcd frontier rows: BCZ,
  Ailon-Rudnick, Corvaja-Zannier/Levin kin, conditional strata,
  effective linear-forms rows, the lower-bound obstruction, and the
  quarantined 2026 order-support preprint -- each row with hypotheses,
  quantifiers, effectivity, and verification status.
tags: []
sources: []
created: 2026-07-30T23:06:40Z
updated: 2026-11-25T15:17:23Z
---

# P1 citation audit

***

The rows below were reopened at the linked primary source during this
experiment.  “Effective” means that the cited statement supplies a computable
threshold/constants in the displayed asymptotic assertion, not merely that a
fixed instance can be evaluated by an elementary algorithm.

| row | primary source and exact statement checked | status | effectivity | consumer comment |
| --- | --- | --- | --- | --- |
| Bugeaud–Corvaja–Zannier | Y. Bugeaud, P. Corvaja, U. Zannier, *An upper bound for the G.C.D. of \(a^n-1\) and \(b^n-1\)*, Math. Z. 243 (2003), 79–84, DOI 10.1007/s00209-002-0449-z. The theorem is restated verbatim as Theorem 2.2 in [Nguyen-Dang, §2](https://arxiv.org/html/2606.07959#S2): for multiplicatively independent integers \(a,b\ge2\), every \(\varepsilon>0\) admits \(N(a,b,\varepsilon)\) with \(\gcd(a^n-1,b^n-1)<e^{\varepsilon n}\) for every \(n\ge N\). | PROVED, unconditional | INEFFECTIVE for the needed threshold; the subspace-theorem proof does not produce \(N(a,b,\varepsilon)\) | Fits neither CP nor DE(c) nor the moving \(\rho\)-gcd door as stated. |
| Ailon–Rudnick | N. Ailon, Z. Rudnick, *Torsion points on curves and common divisors of \(a^k-1\) and \(b^k-1\)*, Acta Arith. 113 (2004), 31–38, DOI 10.4064/aa113-1-3; [arXiv abstract](https://arxiv.org/abs/math/0202102). For multiplicatively independent \(a,b\) with \(\gcd(a-1,b-1)=1\), the integer assertion \(\gcd(a^k-1,b^k-1)=1\) infinitely often is explicitly a conjecture. The bounded-gcd theorem is over \(\mathbf C[T]\). | OPEN over the integers; PROVED over the function field | not applicable to the open integer row | Even the conjectured “infinitely often” conclusion would not select the continuant determinants demanded by DE(c). |
| Cohen–Sonn lower bound | J. Cohen, J. Sonn, *On \(\gcd(\Phi_N(a^n),\Phi_N(b^n))\)*, [arXiv:1103.2207](https://arxiv.org/abs/1103.2207v4), read at v4: the abstract, §1, and §2 with the proof of Theorem 2.1 in full. Its introduction records the unconditional \(N=1\) lower bound extracted from Adleman–Pomerance–Rumely (Theorem 1.2): for fixed \(a,b\), infinitely many \(n\) have \(\log\gcd(a^n-1,b^n-1)>\exp(c\log n/\log\log n)\), \(c\) absolute. Theorem 1.5 reports Cohen's Ph.D. thesis for \(N=2\): for positive non-squares \(a,b\), the same bound holds for \(\gcd(a^n+1,b^n+1)\) and for \(\gcd(a^n+1,b^n-1)\), \(c\) depending on \(a,b\). Theorem 2.1, labeled “contingent on GRH”, gives it for \(\gcd(\Phi_N(a^n),\Phi_N(b^n))\) at every \(N\), for positive \(a,b\) prime to \(N\) that are not \(\ell\)th powers for any prime \(\ell\mid N\), \(c\) depending on \(a,b,N\). Its only conditional step is the effective Chebotarev theorem of Lagarias–Odlyzko in Serre's form, used under the Riemann hypothesis for the Dedekind zeta functions of the fields \(F_d=\mathbf Q(\mu_{NdN_0},a^{1/N_0},b^{1/N_0})\), \(N_0\) the product of the primes dividing \(N\), \(d\) squarefree and prime to \(N\). | PROVED, unconditional for \(N=1\) (Adleman–Pomerance–Rumely's theorem, as Bugeaud–Corvaja–Zannier apply it) and for \(N=2\) with any positive non-squares \(a,b\), \((2,3)\) included (Cohen's thesis, as Theorem 1.5 reports it; the thesis was not read here). For \(N=2^s\), \(s\ge2\), and odd positive non-squares \(a,b\), the fields \(F_d\) are abelian and the bound follows from [[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index\|the Lean proof of the Riemann hypothesis for every Dirichlet L-function, which supplies that hypothesis for abelian fields]] once the paper's degree count is repaired; that deduction is the corpus's own, author-recorded and not independently reviewed (see below). CONDITIONAL when \(N\) has an odd prime factor, on the Riemann hypothesis for the Dedekind zeta functions of the fields \(F_d\), which are then non-abelian. For \((2,3)\) the Riemann hypothesis for Dirichlet L-functions adds nothing: Theorem 2.1 needs \(N\) prime to 6, and past \(N=1\) every such \(N\) has a prime factor at least 5, so Theorem 2.1's proof of the bound for \(\gcd(\Phi_N(2^n),\Phi_N(3^n))\) uses the Riemann hypothesis for the Dedekind zeta functions of the non-abelian fields \(\mathbf Q(\mu_{NdN_0},2^{1/N_0},3^{1/N_0})\). | explicit asymptotic lower-bound form, but not a threshold usable by the three consumers | Rules out any hope that all sufficiently large \(H_n\) are \(1\), even though it remains compatible with the BCZ subexponential upper bound. |
| Nguyen-Dang local structure | K.-H. Nguyen-Dang, *On the sequence \(\gcd(a^n-1,b^n-1)\)*, [arXiv:2606.07959](https://arxiv.org/html/2606.07959), Theorem/§5 summary: for \(p\nmid ab\), \(L_p=\operatorname{lcm}(\operatorname{ord}_p(a),\operatorname{ord}_p(b))\), and \(p\mid g_n\) iff \(L_p\mid n\); for odd \(p\), \(v_p(g_n)=c_p+v_p(n)\) on that progression. | UNVERIFIED 2026 PREPRINT (author-stated theorem; not independently proof-audited here) | EFFECTIVE locally once the relevant prime is known; not a finite prime-search bound | Sharpens the support description of \(H_d\), but does not bound or force the absence of relevant primes. |
| Grieve–Wang moving targets | N. Grieve, J. T.-Y. Wang, *Greatest common divisors with moving targets and consequences for linear recurrence sequences*, Trans. AMS 373 (2020), 8095–8126, DOI 10.1090/tran/8220; [arXiv:1902.09109](https://arxiv.org/html/1902.09109). Theorems 1.2/3.1–3.2 bound logarithmic gcds of moving polynomials evaluated at moving \(S\)-unit points, under slow-growth and nondegeneracy alternatives, via the moving Subspace Theorem. | PROVED, unconditional under the paper's hypotheses | INEFFECTIVE in the threshold/exceptions needed here | Nearest structural match to \(\gcd(\rho(w),2^A-3^K)\), but the Collatz staircase \(\rho(w)\), growing rank, exceptional locus, and uniformity have not been bridged to its hypotheses. |
| Silverman/Vojta generalized gcd | J. H. Silverman, *Generalized Greatest Common Divisors, Divisibility Sequences, and Vojta's Conjecture for Blowups*, [arXiv:math/0407415](https://arxiv.org/abs/math/0407415). Generalized gcd-height bounds are deduced from Vojta's conjecture for blowups. | CONDITIONAL on Vojta | INEFFECTIVE / no computable threshold of the required form | Conceptual upper-bound kin, but conditional and no direct moving-\(\rho\) bridge. |

## Cohen–Sonn when N is a power of 2

For \(N=2^s\) the fields of Theorem 2.1 are
\(F_d=\mathbf Q(\mu_{2^{s+1}d},\sqrt a,\sqrt b)\), composita of a cyclotomic
field and quadratic fields, so they are abelian. The Dedekind zeta function of
an abelian field is a product of Dirichlet L-functions, so
[[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the
Lean proof of the Riemann hypothesis for every Dirichlet L-function]] leaves
\(\zeta_{F_d}\) no zero with real part above \(1/2\). That is all the effective
Chebotarev step needs, by the first remark after Théorème 4 in §2.4 of J.-P.
Serre, *Quelques applications du théorème de densité de Chebotarev*, Publ.
Math. IHÉS 54 (1981), 123–201
([Numdam](https://www.numdam.org/item/PMIHES_1981__54__123_0/)), read at the
statement. When \(N\) has an odd prime factor \(\ell\), \(F_d\) contains
\(\mathbf Q(\mu_\ell,a^{1/\ell})\), which is not abelian because \(a\) is not an
\(\ell\)th power. The zeta function of \(F_d\) then has factors that are Artin
L-functions of dimension at least 2, not Dirichlet L-functions, and the Riemann
hypothesis for it remains a hypothesis. A reference Lean form of that
hypothesis is
[[../library/mccorvie_2026_lean_formalization_masullo_music_primes/dedekind_zeta_zeros_on_line|the definition DedekindZetaZerosOnLine of a community Lean formalization of Masullo's manuscript]],
a statement and not a proved result: the conditional step of Theorem 2.1's
proof uses its restriction to the fields \(F_d\) (the corpus's reading, not
independently reviewed).

The printed proof needs a repair at the prime 2. It takes the Galois group
\(G_d\) of \(F_d\) to have order \(\phi(Nd)\prod_i\ell_i^{e_i}\), which assumes
that \(\sqrt a\) and \(\sqrt b\) stay independent over
\(\mathbf Q(\mu_{NdN_0})\). That can fail when \(d\) contains the odd primes
of the squarefree part of \(a\), \(b\) or \(ab\). For \(a=5\) and \(5\mid d\),
quadratic reciprocity makes 5 a square
modulo every prime \(p\equiv1\pmod 5\), so the set of primes the proof counts is
empty, while the printed count gives it positive density. The repair, the
corpus's own, takes \(K\) to be the product of the primes \(p\le\delta\log x\)
not dividing \(Nab\), where the paper excludes only the primes dividing \(N\),
so that every \(d\mid K\) is prime to \(ab\). For odd positive non-squares
\(a,b\) and such \(d\), none of \(\sqrt a\), \(\sqrt b\), \(\sqrt{ab}\) lies in
\(\mathbf Q(\mu_{2^{s+1}d})\) unless it is rational: the conductor of
\(\mathbf Q(\sqrt t)\), for \(t>1\) odd and squarefree, is divisible by the
primes of \(t\), which divide \(ab\) and not \(2^{s+1}d\). So \(|G_d|\) and
\(|C_d|\) are as printed, and \(\omega(K)\) drops by at most \(\omega(ab)\),
which changes only the constant \(c\). The same gap and repair occur at the
prime 2 for every even \(N\).

The rest of the proof was checked at \(N=2^s\). The divisibility step is loosely
worded, but its conclusion holds: for a counted prime \(p\) and \(n=m(p-1)/N\)
with \(m\) odd, Euler's criterion gives
\(a^{nN/2}=(a^{(p-1)/2})^m\equiv-1\pmod p\), so \(p\) divides
\(a^{n2^{s-1}}+1=\Phi_{2^s}(a^n)\). Two slips change only constants: \(\delta\)
must be taken below \(1/2\) for the error term to stay below the main term, and
the closing chain of inequalities uses a lower bound for \(|C_d|/|G_d|\) that is
too large by up to the factor \(N_0/\phi(N_0)\).

So, for \(N=2^s\) with \(s\ge2\) and odd positive non-squares \(a,b\),
infinitely many \(n\) satisfy
\[
\log\gcd\!\left(a^{n2^{s-1}}+1,\,b^{n2^{s-1}}+1\right)>
\exp\!\left(\frac{c\log n}{\log\log n}\right),
\]
with \(c>0\) depending on \(a,b,s\). This is the corpus's own deduction from the
paper's proof, author-recorded and not independently reviewed. At \(s=1\)
Theorem 1.5 already gives the bound for every pair of positive non-squares. The
case excludes \((2,3)\), and no consumer of this lead reads it.

## Exact finite stratum

For \(d\le667\), no asymptotic theorem is needed to compute
\[
H_d=\gcd(2^d-1,3^d-1).
\]
Binary powering and the Euclidean algorithm give an unconditional, terminating,
fully effective calculation.  The CP identity in
`wiki/research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/demand_set.md`
then reduces the conductor gcd to
\[
\gcd\!\left(H_d,D_r\bmod H_d,D_j\bmod H_d\right).
\]
This is an effective algorithmic bridge, not a claim that \(H_d=1\) or that an
asymptotic paper supplies a uniform theorem.

## Quarantine

The survey brief also named Corvaja–Zannier / Levin / Luca / Fuchs “kin.”
No row from those names is used as support here unless it appears above with an
opened primary source.  In particular, remembered claims about effective
linear-forms bounds or large-prime consequences are `UNVERIFIED` and are not
consumer matches.
