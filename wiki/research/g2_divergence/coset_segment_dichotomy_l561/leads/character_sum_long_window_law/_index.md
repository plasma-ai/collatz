---
name: research/g2_divergence/coset_segment_dichotomy_l561/leads/character_sum_long_window_law
desc: |
  Open lead (literature): Korobov's (1972) bounds for exponential
  functions at prime-power moduli q = p^alpha, restated by
  Shparlinski (2014) -- here q = 3^n with 2 a primitive root --
  force equidistribution of windowed segments of L561's
  inverse-cube orbit once the window length passes an explicit
  power of the order, so above the crossover a floor on a window
  of M consecutive exponents is at most about q^{3/2+o(1)}/M; a
  floor that grows more slowly than that is not excluded by this
  cap.  Tier-0 context.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-12-04T06:52:07Z
---

# research/g2_divergence/coset_segment_dichotomy_l561/leads/character_sum_long_window_law

[[research/g2_divergence/coset_segment_dichotomy_l561/leads/_index|..]]

***

**Status: open.**

**The observation.** S. V. Konyagin and I. E. Shparlinski, *Character Sums
with Exponential Functions and their Applications*, Cambridge Tracts in
Mathematics 136, Cambridge University Press, 1999 (not held), is the standard
source for bounds on character and exponential sums
\(\sum_{k\in W}\chi(a g^k)\), \(\sum_{k\in W}e_q(a g^k)\) over windows \(W\)
of consecutive exponents, but its core chapters work at prime moduli, and
[[research/g2_divergence/coset_minimum_reduction_l568/leads/prime_power_conductor_frontier/_index|L568's
prime-power conductor frontier]] records no statement in it at a fixed
prime-power modulus.  The regime this lead needs — \(p\) fixed, the exponent
\(\alpha\) growing — is Korobov's (1972), carded on the shelf as recorded
under "What it rests on".  This claim's modulus family sits in that regime:
\(q=3^n\) with \(g=2\) a primitive root, so
the exponential function \(2^k\) has the maximal order \(2\cdot3^{n-1}\), and
L561's orbit rides it directly — in discrete-log-base-2 coordinates
\(M_n(k)=\operatorname{rep}_{3^n}(2^{-(3k+1)})\), so a window of \(L\)
consecutive \(k\) is a length-\(L\), stride-3 arithmetic progression of
exponents.  Korobov's bounds go nontrivial once the window length passes an
explicit power of the modulus, and a nontrivial windowed bound forces
equidistribution of the value multiset \(\{M_n(k):k\in W\}\) across the
available residues — which
[[research/g2_divergence/coset_segment_dichotomy_l561/leads/coset_is_full_mod9_fiber/_index|the
full-fiber lead]] pins as exactly the classes \(4,5\bmod9\) below the
conductor, before asking for precisely a positional statement for this orbit.
Above the crossover length, display (2) below caps the windowed minimum: the
count of hits in a residue window \([1,N]\) is positive once \(MN/q\) exceeds
the error \(q^{1/2+o(1)}\), so a floor on a window of \(M\) consecutive
exponents is at most about \(q^{3/2+o(1)}/M\).  The cap bounds the size of a
floor, not its growth, and it grows with \(q\) on every proper window: a
conductor-growing floor on a window longer than the crossover that grows more
slowly than \(q^{3/2+o(1)}/M\) is not excluded by this cap.  That is a
positional visitation law for the long-window side, cited as literature:
tier-0 context, and nothing here re-proves or grades Korobov's bounds.

**Where it points.** On the kernel branch — where the F1 weld of
[[theory/g2_divergence/L548_pointwise_strata_floor_repair/_index|L548]] makes
\(M_n(k)\) the same object as F1's end-class minimand, so proper-segment
floors for this orbit are the kernel face of the windowed coset-minimum
genre — the zone split of
[[research/g2_divergence/coset_minimum_reduction_l568/leads/window_zone_localization/_index|L568's
window-zone localization]] gains what it lacks from above: past an explicit
window length, a cap of about \(q^{3/2+o(1)}/M\) on the size of the missing
repulsion object on a window of \(M\) exponents, which leaves a floor growing
more slowly than the cap open on long windows as well as short ones.  That
complements
[[theory/wall/wallk/L564_backward_walk_duality_certificates/_index|L564]], whose
monotone least representatives and census certificates are floors from below
at bounded depth, with a cap from above at long windows.  The consumer is
[[research/spine_potential/g2_prime_top_density_kill_l528/doors/coset_minimum_gate/_index|L528's
coset-minimum center gate]], where one repulsion increment would advance
three programs together only through an inventory theorem that is not
proved — navigation only: the gate's conductors are the S-units
\(|2^A-3^K|\), this lead's are the 3-powers, and no weld of the two families
is asserted, matching L548's own fence.

**What it rests on.** L561 clauses (a)-(b) — the order of \(8\), and with it
the full order of \(2\), modulo every 3-power, and the mod-9 localization —
on the corpus side; Korobov's prime-power bounds on the literature side.
The tract is not on the shelf, but those bounds are:
[[../library/number_theory_exponential_sums|the exponential-sums shelf]]
records
[[../library/shparlinski_2014_exponential_functions_prime_power/_index|Shparlinski
(2014)]], which restates (page 225) Korobov's 1972 bounds, carded at
[[../library/korobov_1972_sbornik/_index|Korobov (1972)]], at
\(q=p^\alpha\) for fixed \(p\) and \(g\): for \(M\le\tau\) and \(N<q\) the
number of \(m\) in a length-\(M\) exponent window with \(ag^m\) in a
length-\(N\) residue window is \(MN/q+O(q^{1/2+o(1)})\) (display (2)),
nontrivial once \(\min\{M,N\}>q^{1/2+\varepsilon}\), and display (3) reaches
\(M\le\tau^{2/3}\) with a weaker saving.  The shelf's other cards (the
Bourgain-Konyagin-Shparlinski coset estimates, Kowalski's account of BGK) run
modulo \(p\) prime.

**Fence.**
[[theory/g2_divergence/L545_kernel_exact_aggregate_and_pricing/_index|L545]]'s
pricing clause, an open row quoted with no proof in this tree, records the
Fourier, moment, and completion detours as closed away from pointwise
minima, and this lead does not reopen them: character-sum
equidistribution buys only a cap on the long-window side — it bounds how large
the repulsion object can be there, never that it exists — and the short-window
clause is untouched.  Making the crossover explicit is the
L545 fence rendered quantitative at power-of-three conductors, not an evasion
of it.  Nothing here proves or implies anything about Collatz divergence, and
the literature carries no standing in this tree.

**What would upgrade it.** Recompute Korobov's exponents at \(q=3^n\) —
prime-power reduction at maximal order, starting from display (2)
at \(p=3\), \(g=8\), \(a=2^{-1}\), which already gives a windowed count
for this orbit past window length \(q^{1/2+\varepsilon}\) with constants not
made explicit — and state the crossover window
length explicitly against the wall-relevant window scale, the scope-fence
seam window-zone localization names as its load-bearing unknown.  Crossover
below that scale: the cap then prices any segment-based approach at the
windows that matter — a needed floor above about \(q^{3/2+o(1)}/M\) is
excluded, a smaller one is not — the upper side, on long windows, of the
two-sided bound the full-fiber lead asks for.  Crossover above it: the
lead is inert on the windows that matter — an outcome worth recording in its
own right, as the L545 pricing made explicit at these conductors.  The
section below reports the first of these steps: its statement (c) is
display (2) for this orbit with the explicit error
\((1+\log P)\sqrt q\,\log q\), by the characters modulo \(q\) and without
Korobov's theorem.  The crossover does not move, and the wall-relevant
scale is not identified there.

## Reported: the count of a window by characters, with explicit errors

This section reports four statements on the windows of this lead.  They
are caps on the minimum of a window, from above: none is a floor, nothing
in the corpus uses them, and nothing here has a tier.

*Report.*  The statements come from a working note.  A second reader, who
did not write it, judged each of them: (a) and (c) stand as the note has
them, and (b) and (d) stand after a repair, which is stated under each.
The arguments below were derived again for this page; the bound (GS) is
taken from its library card.  That is one reading and not a review.

**Notation.**  \(n\ge2\), \(q=3^n\), \(P=P_n=2\cdot3^{n-2}=2q/9\), and
\(M_n(k)\) is as in L561.
[[theory/g2_divergence/L561_coset_segment_dichotomy/_index|L561 (tier 0) gives the order P of 8 modulo q, the classes 4 and 5 modulo 9 of the values, and the minimum 4 of a full period]].
\(I\) is a set of \(M\) consecutive integers,
\(1\le M\le P\), and \(m_I=\min_{k\in I}M_n(k)\).  For an integer
\(1\le N<q\) put \(T=\#\{k\in I:M_n(k)\le N\}\), and

\[
 c(N)=\Big\lfloor\frac{N+5}{9}\Big\rfloor+\Big\lfloor\frac{N+4}{9}\Big\rfloor ,
 \qquad S_\chi(N)=\sum_{1\le y\le N}\chi(y)
\]

for a character \(\chi\) modulo \(q\); \(c(N)\) counts the \(y\le N\) that
are 4 or 5 modulo 9.  Logarithms are natural, and
\(H_j=1+1/2+\dots+1/j\).

**Statement (a): the count.**  \(T=Mc(N)/P+E\) with

\[
 |E|\le\big(1+\log(P/2)\big)\max_{\chi(8)\ne1}|S_\chi(N)| .
\]

**Statement (c): an error and a cap without hypothesis.**  Put
\(B=(1+\log P)\sqrt q\,\log q\).  Then

\[
 |E|\le B,\qquad m_I\le\min\{q-1,\ 4+\lfloor qB/M\rfloor\}.
\]

So \(m_I\le q^{3/2+o(1)}/M\), uniformly in the window: the cap of this lead,
with its error made explicit.

**Statement (b), as repaired: under a square-root bound.**  Suppose (SR):
for every \(t>0\) there is \(D_t\) such that
\(|S_\chi(x)|\le D_t\sqrt x\,q^t\) for every \(n\ge2\), every nonprincipal
character \(\chi\) modulo \(3^n\) and every \(1\le x\le q\).  Then for
every \(\varepsilon>0\)

\[
 |E|\le A_\varepsilon\sqrt N\,q^\varepsilon,\qquad
 m_I\le\max\{9,\ C'_\varepsilon\,q^{2+\varepsilon}/M^2\}+1,
\]

with \(A_t=D_{t/2}(1+2/(et))\), where \(e=\exp(1)\), and
\(C'_\varepsilon=16A_{\varepsilon/2}^2\).  The cap is below \(q\) when
\(M>q^{1/2+\varepsilon}\) and
\(q\ge\max\{11,(2C'_\varepsilon)^{1/\varepsilon}\}\).  *The repair.*  The
note said that the cap is below \(q\) once \(M>q^{1/2+\varepsilon}\), at
every modulus.  No constant allows that.  At \(\varepsilon=1/10000\) and
\(q=3^{41}\), the window of length \(M=3169275858943096869\) that starts at
\(3831598068256050905\) has the minimum 158, so the cap needs
\(C'_\varepsilon\ge157M^2/q^{2+\varepsilon}>110/101\).  At \(q=243\) and
\(M=16>q^{1/2+\varepsilon}\), a cap below \(q\) needs
\(C'_\varepsilon<242\cdot16^2/243^2<21/20\).

**Statement (d), as repaired: windows of a fixed share of the period.**
Suppose (GS): there is \(K\) such that
\(|S_\chi(x)|\le K\,\Psi(x,Y)\) with \(Y=(\log q)^2(\log\log q)^{20}\), for
every \(n\ge2\), every nonprincipal \(\chi\) modulo \(q=3^n\) and every
\(1\le x\le q\), where \(\Psi(x,Y)\) counts the positive integers up to
\(x\) with no prime factor above \(Y\).  Then for each fixed
\(0<\eta\le1\) there is \(C_\eta\) with

\[
 m_I\le\exp\big(C_\eta(\log\log q)^2\big)\qquad\text{whenever }M\ge\eta P .
\]

For large \(q\), \(C_\eta=109\) serves.  The bound still grows with \(q\);
a full period has the minimum 4, by L561 (c).  *The repair.*  The note
drew this rate from (GS) without an estimate of
\((1+\log(P/2))\,\Psi(N,Y)/N\), which the count (a) needs; the second
reader supplied it, as in the argument below.

**Where the two hypotheses stand.**
[[../library/granville_soundararajan_2001_large_character_sums/theorem_2|The library has (GS) as the second display of Theorem 2 of Granville and Soundararajan, which assumes the Riemann hypothesis for the L-function of the character; the statement was checked on the page image of the preprint and the proof was not verified]].
(GS) gives (SR), by the argument below.
[[research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier/_index|L568's import-triviality frontier records both bounds for the characters of a general conductor, and the square-root form there is taken from no source read for it]].
So (b) and (d) are conditional on their hypotheses as stated here.

**Argument for (a).**  By L561 (a) and (b), 8 has order \(P\) modulo
\(q\), the subgroup \(\langle8\rangle\) has index 3 in the units, and the
\(P\) values of \(M_n\) are the \(y\) of \([1,q-1]\) that are 4 or 5
modulo 9.  So three characters have \(\chi(8)=1\), and each
\(e^{2\pi ij/P}\) with \(1\le j<P\) is \(\chi(8)\) for three characters.
Orthogonality of the \(3P\) characters, with
\(\overline{\chi(2^{-1}8^{-k})}=\chi(2)\chi(8)^k\), gives

\[
 T=\frac1{3P}\sum_\chi\chi(2)\,S_\chi(N)\sum_{k\in I}\chi(8)^k .
\]

For the three characters with \(\chi(8)=1\) the inner sum is \(M\), and
\(\sum\chi(2)S_\chi(N)\) over them is three times the number of
\(y\le N\) with \(2y\in\langle8\rangle\), that is, of the values of
\(M_n\) up to \(N\), which is \(3c(N)\).  That is the term
\(Mc(N)/P\).  For \(\chi(8)=e^{2\pi ij/P}\) the inner sum is
geometric, of modulus at most \(P/(2\min(j,P-j))\).  Summing over \(j\),
with three characters for each,

\[
 |E|\le\max_{\chi(8)\ne1}|S_\chi(N)|\sum_{j=1}^{P-1}\frac1{2\min(j,P-j)}
 =\Big(H_{P/2}-\frac1P\Big)\max_{\chi(8)\ne1}|S_\chi(N)| ,
\]

and \(H_{P/2}\le1+\log(P/2)\).

**Argument for (c).**  A character with \(\chi(8)\ne1\) is not principal.
It has a conductor \(f=3^r\), \(1\le r\le n\), and it equals, at every
integer, the primitive character modulo \(f\) that induces it, since both
vanish at the multiples of 3.  So let \(\chi\) be primitive modulo \(f\)
and \(G(a)=\sum_{x\bmod f}\chi(x)e^{2\pi iax/f}\).  For \(a\) prime to 3,
\(G(a)=\overline{\chi(a)}G(1)\).  For \(3\mid a\), \(G(a)=0\): there is a
unit \(u\equiv1\pmod{f/3}\) with \(\chi(u)\ne1\), and replacing \(x\) by
\(ux\) leaves the exponentials and multiplies the sum by \(\chi(u)\).
Parseval's identity then gives \(|G(1)|=\sqrt f\).  Inverting,
\(\chi(y)=f^{-1}\sum_aG(a)e^{-2\pi iay/f}\), and summing over
\(y\le N\), where each geometric sum is at most
\(f/(2\min(a,f-a))\),

\[
 |S_\chi(N)|\le\sqrt f\,H_{(f-1)/2}<\sqrt f\,\log f\le\sqrt q\,\log q ,
\]

because \(1/a<\log\big((2a+1)/(2a-1)\big)\).  This is the inequality of
Pólya and Vinogradov with the constant 1; the corpus holds no card of it,
and it is derived here.  With (a), \(|E|\le B\).  For the cap,
\(9c(N)\ge2N-6\) for every integer \(N\ge0\), so
\(Mc(N)/P\ge M(N-3)/q\).  Take \(N=4+\lfloor qB/M\rfloor\).  If
\(N\ge q\) the cap is \(q-1\).  Otherwise \(M(N-3)/q>B\ge|E|\), so
\(T>0\) and \(m_I\le N\).

**Argument for (b).**  Since \(\log q\le2q^{t/2}/(et)\), (a) and (SR) at
\(t/2\) give \(|E|\le A_t\sqrt N\,q^t\).  Let \(N\) be the least integer
that is at least \(\max\{9,C'_\varepsilon q^{2+\varepsilon}/M^2\}\).  If
\(N\ge q\), then \(m_I\le q-1<N\).  Otherwise \(c(N)\ge N/9\), so
\(Mc(N)/P\ge MN/(2q)\), and the bound for \(E\) at \(t=\varepsilon/2\) is
at most \(MN/(4q)\) exactly when \(N\ge C'_\varepsilon q^{2+\varepsilon}/M^2\).
So \(T>0\) and \(m_I\le N\).  If \(M>q^{1/2+\varepsilon}\) and
\(q^\varepsilon\ge2C'_\varepsilon\), then
\(C'_\varepsilon q^{2+\varepsilon}/M^2<q/2\).

**Argument for (d), and from (GS) to (SR).**  For \(\sigma>0\), bounding
each term by \((x/m)^\sigma\) gives Rankin's inequality
\(\Psi(x,Y)\le x^\sigma\prod_{p\le Y}(1-p^{-\sigma})^{-1}\), and for
\(\sigma\ge1/2\) the logarithm of the product is at most
\(4\sum_{2\le j\le Y}j^{-\sigma}\).  With \(\sigma=1/2+\delta\) and a fixed
\(0<\delta<1/2\) that sum is \(O_\delta(Y^{1/2-\delta})=o(\log q)\), so
\(\Psi(x,Y)\le\sqrt x\,q^{\delta+o(1)}\) for \(x\le q\): this is (SR).
For (d) put \(\ell=\log\log q\) and let \(N\) be the least integer that is
at least \(\exp(108\ell^2)\).  For \(\ell\ge100\), \(N<q\) and
\(2\le\log Y\le3\ell\).  With \(\sigma=1-1/\log Y\), \(p^{-\sigma}\le e/p\)
for \(p\le Y\), so the logarithm of the product is at most
\(4e\log Y<33\ell\), while \(N^{\sigma-1}\le e^{-36\ell}\).  So
\(\Psi(N,Y)\le N(\log q)^{-3}\), and by (a) and (GS)
\(|E|\le K(1+\log q)(\log q)^{-3}N\), which is below \(\eta N/9\) for
large \(q\).  As \(Mc(N)/P\ge\eta c(N)\ge\eta N/9\), \(T>0\) and
\(m_I\le N\le\exp(109\ell^2)\).  The finitely many other \(q\) are covered
by a larger \(C_\eta\), since \(m_I\le q-1\).

**Minima that grow on long windows.**  The second reader adds a family.
For an integer \(t\ge2\) let \(q=3^{4t}\), \(M=3^{3t}\) and
\(N=(3^t-1)/2\).  Then \(c(N)=3^{t-2}\), so \(3^{t-2}\) places of a period
have a value at most \(N\), each lies in \(M\) of the \(P\) cyclic
windows of length \(M\), and \(M\,3^{t-2}=P/2\).  So at least half of the
windows of length \(q^{3/4}\) have a minimum above \((q^{1/4}-1)/2\).  At
\(q=3^{16}\) the window of length \(3^{12}\) that starts at 1459167 has
the minimum 130.  This agrees with the reading of the cap above: it
bounds a floor on long windows and does not exclude one that grows.

**Computed.**  For this page: the count (a) and the bound and cap of (c)
on every window and every \(N\) for \(2\le n\le5\), and on a sample at
\(n=6\); the inequality for \(S_\chi\) at every nonprincipal character for
\(n\le6\); the two windows named above, with the minima 158 and 130; and
the largest minimum of a window of half a period at \(n=14\), which is 14.
The second reader checked the same statements on wider ranges, among them
every window and \(N\) for \(n\le5\), and found the largest minimum of a
window of half a period to be 22, 23, 13, 14 and 22 at
\(n=20,64,128,256,512\).  No program for these is in the repository.

**What the second reader did not check.**  The proof of Theorem 2 of
Granville and Soundararajan, and the reading by which its hypothesis is
supplied; and the theorems of Korobov and of Shparlinski behind displays
(2) and (3), which (a) to (d) do not use.  It did not search every page
of the corpus for a use of these caps; among the pages that the note
names, none uses them.
