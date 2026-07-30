# Adversarial audit: Garcia--Tal implies the reciprocal-sum floor

Status in this scratch record: candidate tier-0 composition, not a corpus
claim.  Source: M. V. P. Garcia and F. A. Tal, *A note on the generalized
3n+1 problem*, Acta Arith. 90 (1999), 245--250, DOI
10.4064/aa-90-3-245-250.  The staged source is `source.pdf`; its complete
numbered extraction is `source_numbered.txt`.

## Exact theorem obtained

Let
\[
T(x)=\begin{cases}x/2,&2\mid x,\\(3x+1)/2,&2\nmid x.\end{cases}
\]
If a positive \(T\)-orbit is infinite, then its set of values
\(\mathcal O\) satisfies, for some constants \(C>0\) and
\(\alpha\in(0,1)\) depending only on the map,
\[
 \#(\mathcal O\cap[a,a+k-1])\le C(1+\log k)k^\alpha
 \quad(a,k\ge1).
\]
Consequently
\[
 \sum_{y\in\mathcal O}\frac1y<\infty.
\]
For a divergent orbit the time sequence is injective, and its odd points are
a subsequence of \(\mathcal O\); hence this is exactly `FLOOR` in L393.

## Source chain, checked link by link

1. For \(d=2,m=3,R_2=\{0,-1\}\), Garcia--Tal's Hasse map is exactly the
   shortcut \(T\).  Its hypotheses hold:
   \(\gcd(2,3)=1\) and \(3<2^{2/(2-1)}=4\)
   (`source_numbered.txt`:80--85; the classical specialization is stated on
   source page 245).
2. Lemma 1 gives exact transport by \(2^k\)-shifts
   (`source_numbered.txt`:108--126).  The induction is valid in both parity
   branches; `audit.py` checks it exhaustively on the stated bounded domain.
   Lemma 2 is immediate (`source_numbered.txt`:127--129).
3. Imported Proposition 1 (Heppner) supplies
   \(\delta_1,\delta_2\in(0,1)\) and
   \(g(k)=O(k^{\delta_2})\) for the \(N(k)=\lfloor\log_2k\rfloor\)
   exceptional drop census (`source_numbered.txt`:132--137).  All hypotheses
   were checked in item 1.  An independent classical-case derivation is
   given below, so the composition does not need an unread constant from
   Heppner.
4. Proposition 2 is a direct pigeonhole: after removing the at most \(g(k)\)
   exceptions, more than \(k^{1-\delta_1}\) inputs land among fewer than
   \(k^{1-\delta_1}\) positive integers
   (`source_numbered.txt`:140--146).
5. Fundamental Lemma 3 is sound (`source_numbered.txt`:153--178).  The
   load-bearing exponent is
   \(\beta=2^{\lfloor\log_2 k\rfloor}\le k\), visually confirmed on source
   page 248.  If \(z_1\beta<x\le(z_1+1)\beta\), every
   \(y\in[x,x+k-1]\) has either \(y-z_1\beta\in[1,k]\) or
   \(y-(z_1+1)\beta\in[1,k]\): if the first residual exceeds \(k\), it also
   exceeds \(\beta\), while the second is positive and at most \(k-1\).
   The two pigeonholes and Lemma 2 then give a synchronous collision.
   Boundary repair: for \(x\le\beta\), the printed `z1 in N*` must read
   \(z_1=0\in\mathbb N\); the proof and Lemma 2 remain valid (the zero shift
   is identity).  This is typographical, not substantive.  The ceiling
   mutation is false and fires in `audit.py`, confirming that the printed
   floor is essential.
6. A complete representative set \(P\) has no two points colliding at the
   same iterate, so the contrapositive of Lemma 3 yields the uniform bound
   \[
   \#(P\cap[a,a+k-1])
   \le2(\lfloor\log_2k\rfloor+1)
        (k^{1-\delta_1}+g(k))
   \tag{GT6}
   \]
   for every \(a,k\) (`source_numbered.txt`:180--193).
7. If an orbit is infinite, two distinct orbit points cannot collide
   synchronously, since that would make the forward orbit eventually
   periodic and hence finite.  Therefore one may choose \(P\) containing the
   whole orbit (`source_numbered.txt`:194--200).  The periodic mutation in
   `audit.py` shows why the infinite-orbit condition is essential.
8. Put \(a=k=2^j\) in (GT6).  Since
   \(g(2^j)\le C_0\,2^{\delta_2j}\) eventually,
   \[
   \begin{aligned}
   \sum_{y\in\mathcal O\cap[2^j,2^{j+1})}\frac1y
   &\le2^{-j}\#(\mathcal O\cap[2^j,2^{j+1}))\\
   &\le2(j+1)\bigl(2^{-\delta_1j}
          +C_0\,2^{-(1-\delta_2)j}\bigr).
   \end{aligned}
   \]
   Both series over \(j\) converge because
   \(\delta_1>0\) and \(1-\delta_2>0\).  The finitely many omitted blocks
   contribute finitely.  This is the unprinted three-line composition to
   reciprocal summability.
9. A divergent positive orbit is not eventually periodic and has pairwise
   distinct values (also L325(a), tier 1).  Thus its time-indexed reciprocal
   sum equals the set sum; the odd-point sum in `FLOOR` is a subseries.

## Independent classical-case proof of the Heppner input

This subsection is optional redundancy but removes the only external
proof dependency.  Fix \(\delta_1=1/20\), let
\(N=\lfloor\log_2k\rfloor\), and write
\[
 2^N T^N(n)=3^q n+c,
\]
where \(q\) is the number of odd steps.  Induction gives
\(0\le c\le3^N-2^N\), so \(c/2^N<(3/2)^N\).

Split \(n\le k^{4/5}\) (at most \(k^{4/5}\) choices).  If
\(n>k^{4/5}\), \(k\ge2^{29}\), and
\(T^N(n)\ge nk^{-1/20}\), then
\[
(3/2)^N\le k^{7/10}\le\tfrac12 k^{3/4}
 <\tfrac12nk^{-1/20};
\]
here \(3^{10}<2^{17}\) certifies
\(\log_2(3/2)<7/10\).  Hence
\[
3^q>\tfrac14 k^{19/20}.
\]
Because \(3^5<2^8\), if \(q<11N/20\) then
\(3^q<2^{(22/25)N}\), whereas the preceding lower bound is at least
\(2^{(19/20)N-2}\); these contradict for \(N\ge29\).
Thus \(q\ge(1/2+1/20)N\).

Each length-\(N\) parity word is one residue class modulo \(2^N\).
Indeed, its odd count \(q\) and carry \(c\) are determined by the word, so
two integers with that word satisfy
\(3^q(n-n')\equiv0\pmod {2^N}\), hence \(n\equiv n'\pmod {2^N}\).
Conversely, induction through the first \(N\) parity decisions shows that
congruent inputs have the same word.  Thus the \(2^N\) residue classes and
the \(2^N\) binary words are in bijection.  Since \(k<2^{N+1}\), each class
occurs at most twice among \(1,\ldots,k\).  For
\(X\sim\mathrm{Bin}(N,1/2)\), the elementary
Chernoff bound
\[
\Pr(X-N/2\ge N/20)\le e^{-N/200}
\]
follows from Markov's inequality and
\(\cosh u\le e^{u^2/2}\).  Therefore the large-\(n\) exceptions number at
most
\[
2\sum_{q\ge11N/20}\binom Nq
\le2^{N+1}e^{-N/200}
\le2k^{199/200}.
\]
For the last inequality, \(2^N\le k\) and, when \(N\ge29\),
\(\log k<(N+1)\log2\le N\), so
\(e^{-N/200}\le k^{-1/200}\).
Together with the small \(n\)'s this gives
\[
g(k)\le3k^{199/200}\qquad(k\ge2^{29}),
\]
which is Proposition 1 with explicit
\((\delta_1,\delta_2)=(1/20,199/200)\).  `audit.py` checks the affine/carry
induction, parity bijection, exponent certificates, and exact finite census
through its command-line bound.  No numerical experiment is used in the
infinite deduction.

## Barrier and lens audit

- This is per-orbit uniform sparsity, not an almost-all-starters inference;
  it therefore does not cross the corpus's counting-grade wall.
- It consumes exactly the Archimedean seed-size/drop census named by L393(c)
  as an escape from the finite-depth \(2\)-adic fence.
- The L34 ghost is consistent: a geometric ghost already has convergent
  reciprocal sum.  The argument does not exclude divergence or any cycle.
- The proof is twin-safe and sign-blind in the legitimate sense: for every
  negative-drift Hasse map in the paper's range it forces sparse infinite
  orbits, not convergence.  It therefore “proves” no false twin statement.
- Consequence in corpus coordinates: `FLOOR`, hence both `kill(DIV)` and
  `kill(FD)` in L393(a).  It does not prove L526, L527, L528, L529, or the
  Collatz conjecture.

## Remaining audit risk

No mathematical gap remains in the composition above.  The result is still a
candidate tier-0 lead until an independent fresh-context verifier checks the
paper statement, the internal census proof, and the L393 convention bridge.
The reciprocal-sum corollary was not found stated explicitly in the searched
literature; novelty is therefore **not claimed**--it is an elementary
consequence of a published 1999 bound and may be known implicitly.
