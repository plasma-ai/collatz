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
updated: 2026-07-30T23:06:40Z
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
| Cohen–Sonn lower bound | J. Cohen, J. Sonn, *On \(\gcd(\Phi_N(a^n),\Phi_N(b^n))\)*, [arXiv:1103.2207](https://arxiv.org/abs/1103.2207). Its introduction records the unconditional \(N=1\) lower bound extracted from Adleman–Pomerance–Rumely: for fixed \(a,b\), infinitely many \(n\) have \(\log\gcd(a^n-1,b^n-1)>\exp(c\log n/\log\log n)\); their arbitrary-\(N\) extension is under GRH. | PROVED, unconditional for \(N=1\); CONDITIONAL (GRH) for the stated arbitrary-\(N\) generalization | explicit asymptotic lower-bound form, but not a threshold usable by the three consumers | Rules out any hope that all sufficiently large \(H_n\) are \(1\), even though it remains compatible with the BCZ subexponential upper bound. |
| Nguyen-Dang local structure | K.-H. Nguyen-Dang, *On the sequence \(\gcd(a^n-1,b^n-1)\)*, [arXiv:2606.07959](https://arxiv.org/html/2606.07959), Theorem/§5 summary: for \(p\nmid ab\), \(L_p=\operatorname{lcm}(\operatorname{ord}_p(a),\operatorname{ord}_p(b))\), and \(p\mid g_n\) iff \(L_p\mid n\); for odd \(p\), \(v_p(g_n)=c_p+v_p(n)\) on that progression. | UNVERIFIED 2026 PREPRINT (author-stated theorem; not independently proof-audited here) | EFFECTIVE locally once the relevant prime is known; not a finite prime-search bound | Sharpens the support description of \(H_d\), but does not bound or force the absence of relevant primes. |
| Grieve–Wang moving targets | N. Grieve, J. T.-Y. Wang, *Greatest common divisors with moving targets and consequences for linear recurrence sequences*, Trans. AMS 373 (2020), 8095–8126, DOI 10.1090/tran/8220; [arXiv:1902.09109](https://arxiv.org/html/1902.09109). Theorems 1.2/3.1–3.2 bound logarithmic gcds of moving polynomials evaluated at moving \(S\)-unit points, under slow-growth and nondegeneracy alternatives, via the moving Subspace Theorem. | PROVED, unconditional under the paper's hypotheses | INEFFECTIVE in the threshold/exceptions needed here | Nearest structural match to \(\gcd(\rho(w),2^A-3^K)\), but the Collatz staircase \(\rho(w)\), growing rank, exceptional locus, and uniformity have not been bridged to its hypotheses. |
| Silverman/Vojta generalized gcd | J. H. Silverman, *Generalized Greatest Common Divisors, Divisibility Sequences, and Vojta's Conjecture for Blowups*, [arXiv:math/0407415](https://arxiv.org/abs/math/0407415). Generalized gcd-height bounds are deduced from Vojta's conjecture for blowups. | CONDITIONAL on Vojta | INEFFECTIVE / no computable threshold of the required form | Conceptual upper-bound kin, but conditional and no direct moving-\(\rho\) bridge. |

## Exact finite stratum

For \(d\le667\), no asymptotic theorem is needed to compute
\[
H_d=\gcd(2^d-1,3^d-1).
\]
Binary powering and the Euclidean algorithm give an unconditional, terminating,
fully effective calculation.  The CP identity in
`collatz/research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/demand_set.md`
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
