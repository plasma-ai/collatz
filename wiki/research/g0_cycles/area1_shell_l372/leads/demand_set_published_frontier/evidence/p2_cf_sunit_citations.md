---
name: research/g0_cycles/area1_shell_l372/leads/demand_set_published_frontier/evidence/p2_cf_sunit_citations
title: P2 citation audit
desc: |
  Primary-source citation audit for the continued-fraction growth,
  S-unit, and mixed-exponent prime-factor rows (Rhin/L328, Wu, Wu-Wang,
  Jackson-Matthews, Evertse-Gyory kin, Bajpai-Bennett, Shorey,
  Bugeaud, Stewart) -- each row with hypotheses, quantifiers,
  effectivity, and verification status.
tags: []
sources: []
created: 2026-07-30T23:06:40Z
updated: 2026-11-25T09:54:56Z
---

# P2 citation audit

***

Only rows reopened at a primary source are used below.  Search misses are
reported as bounded-search results, never as proofs that no paper exists.

## Continued-fraction / Lévy-growth strand

- G. Rhin, *Approximants de Padé et mesures effectives
  d'irrationalité*, Séminaire de Théorie des Nombres, Paris 1985–86,
  Progress in Mathematics 71 (1987), 155–164, Proposition p. 160.  The primary is
  carded in-tree at `library/rhin_1987_pade_effective_measures/`, its PDF not held;
  L328's live ledger statement derives the explicit all-\(q\) measure
  \[
  |\log_2 3-p/q|>1/(360q^{14.3})
  \]
  and \(q_{j+1}<360q_j^{13.3}\).  This is an upper-growth/digit-cap input,
  not a lower-growth theorem.
- Q. Wu, *On the linear independence measure of logarithms of rational
  numbers*, Math. Comp. 72 (2003), 901–911,
  S 0025-5718(02)01442-4; the primary is carded at
  `library/wu_2003_linear_independence_logs/`, its PDF not held.
  Page 911 gives the asymptotic measure
  \(\nu(1,\log2,\log3)\le7.6155\).  The source does not print a validity
  threshold, so this proved asymptotic row is not substituted for L328's
  explicit constants.
- Q. Wu and L. Wang, *On the irrationality measure of \(\log 3\)*,
  J. Number Theory 142 (2014), 264–273, DOI 10.1016/j.jnt.2014.03.007;
  the primary is carded at `library/wu_wang_2014_irrationality_measure_log3/`,
  its PDF not held (statement read on the page image; proof not checked).
  Theorem 1 (page 266) gives the asymptotic measure
  \(|p+q_1\log2+q_2\log3|\ge H^{-4.1163051-\varepsilon}\) for
  \(H=\max(|q_1|,|q_2|)\ge H_0(\varepsilon)\), a smaller exponent than
  Wu's, with \(H_0(\varepsilon)\) effectively computable and not printed,
  so this row is not substituted for L328's explicit constants either.
- T. Jackson and K. Matthews, *On Shanks' algorithm for computing the
  continued fraction of \(\log_b a\)*, Journal of Integer Sequences 5 (2002),
  Article 02.2.7, [primary HTML](https://cs.uwaterloo.ca/journals/JIS/VOL5/Jackson/matthews3.html).
  It gives a practical/heuristic algorithm and publishes a 1000-term
  \(\log_2 3\) list; its own wording says the common output is “likely” to be
  partial quotients.  It is finite computation, not a certified tail-growth
  theorem.
- Metric Lévy/Khinchin results are theorems for Lebesgue-almost every real
  number.  A representative primary metric source is D. Hensley, *Metric
  Diophantine Approximation and Probability*, NYJM 4 (1998), 249–257,
  [journal page](https://nyjm.albany.edu/j/1998/4-16.html).  No source checked
  places the specific number \(\log_2 3\) in the full-measure set.
- J. Simons and B. de Weger, *Theoretical and computational bounds for
  \(m\)-cycles of the \(3n+1\) problem*, Acta Arith. 117 (2005), 51–70,
  [primary PDF](https://www.impan.pl/shop/en/publication/transaction/download/product/82263).
  The paper computes a long finite prefix and explicitly uses Rhin for the
  two-log lower bound; it proves no asymptotic Lévy constant for
  \(\log_2 3\).

## S-unit strand

- J.-H. Evertse and K. Győry, *Effective results for unit equations over
  finitely generated domains*, Math. Proc. Cambridge Philos. Soc. 154
  (2013), 351–380,
  [arXiv:1107.5756](https://arxiv.org/abs/1107.5756).  The main effective
  finiteness theorem treats \(a\varepsilon+b\eta=c\) over an arbitrary domain
  finitely generated over \(\mathbb Z\) and gives an explicit size bound in
  the defining parameters.  This is the genuine two-variable S-unit row.
- J.-H. Evertse, H. P. Schlickewei, W. M. Schmidt, *Linear equations in
  variables which lie in a multiplicative group*, Ann. Math. 155 (2002),
  807–836, [primary preprint](https://arxiv.org/abs/math/0409604).  The theorem
  gives an explicit **number** of nondegenerate solutions depending on term
  count and rank; it does not give a height bound or an effective enumeration.
- P. Bajpai and M. A. Bennett, *Effective S-unit equations beyond three
  terms: Newman's Conjecture*, Acta Arith. 214 (2024), 421–458,
  DOI 10.4064/aa230725-14-9,
  [current author preprint](https://arxiv.org/html/2308.05162).  Theorem 1
  supplies an effectively computable height bound for nondegenerate
  five-term equations with **fixed coefficients** and \(|S|\le3\).  For
  \(K=\mathbb Q\) and \(\{2,3\}\)-units, \(S=\{\infty,2,3\}\), so the
  place-count condition fits.  The fixed-coefficient condition does not fit
  the unrestricted quotient \(C=tD\); it does fit each separately fixed
  bounded \(t\)-slice.

## Greatest-prime-factor strand

- T. N. Shorey, *On the greatest prime factor of
  \(ax^m+by^n\)*, Acta Arith. 36 (1980), 21–25,
  DOI 10.4064/AA-36-1-21-25.  The primary is held in-tree at
  `library/shorey_1980_greatest_prime_factor/shorey_1980_greatest_prime_factor.pdf` on
  [[../library/shorey_1980_greatest_prime_factor/_index|the Shorey (1980)
  card]] (a journal scan with no text layer, read for this audit only at
  the Corollary).  Its effective corollary fixes \(n\); the constants
  depend on \(a,b,n\).  As read on the page image, the Corollary
  (page 22) gives, for \(|x|>1\), \((ax,by)=1\) and \(m>e^e\),
  \(P(ax^m+by^n)\gg_{a,b,n}((\log m)(\log\log m))^{1/2}\) with an
  effectively computable implied constant depending only on \(a,b,n\);
  Bugeaud's note below improves the power to \(\log m\).
- Y. Bugeaud, *Sur le plus grand facteur premier de
  \(ax^m+by^n\)*, C. R. Acad. Sci. Paris 326 (1998), 661–665,
  DOI 10.1016/S0764-4442(98)80026-8,
  [primary abstract](https://www.sciencedirect.com/science/article/pii/S0764444298800268).
  For fixed \(a,b,n\), the largest prime factor is bounded below by an
  effectively computable positive constant (depending on \(a,b,n\)) times
  \(\log m\).  Setting \(x=2,y=3,m=A,n=K\) makes the supposedly fixed
  parameter \(n\) vary, so the result is not uniform on the Collatz corridor.
- C. L. Stewart, *On divisors of Lucas and Lehmer numbers*, Acta Math. 211
  (2013), 291–314, [arXiv:1008.1274](https://arxiv.org/abs/1008.1274).
  For a Lucas/Lehmer sequence, the greatest prime factor of its \(n\)-th term
  is bounded below on the scale
  \(n\exp(\log n/(104\log\log n))\) for large \(n\).  The specialization
  \(3^n-2^n\) has a common exponent; it is not the mixed,
  near-critical \(2^A-3^K\) family.

## Quarantine

Search snippets for single-log bounds on \(\log 3\), uncited claims about an
irrationality measure of the ratio, and generic “Stewart-type” mixed-exponent
claims are `UNVERIFIED` unless represented by a row above.  In particular a
measure for \(\log 3\) alone is not transferred to
\(\log 3/\log 2\).  Wu and Wang's \(\mu(\log 3)\le5.1163051\) is read off the
joint measure of their row above, and that joint measure, not the corollary,
is what bears on \(\log 3/\log 2\).
