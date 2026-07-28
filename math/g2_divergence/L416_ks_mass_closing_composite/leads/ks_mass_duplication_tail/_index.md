---
name: g2_divergence/L416_ks_mass_closing_composite/leads/ks_mass_duplication_tail
desc: |
  Open lead: level-j window classes are Haar tubes of mass 2^(-j), so
  KS mass is dwell-charge times tube volume and a 2^(theta j) cap is a
  sub-duplication statement. Krasikov-Lagarias height counts do not transfer to
  equal-mass tubes without the three-leg bridge below. A bare weighted
  sub-duplication inequality is vacuous; all content lies in a level-uniform
  lower weight on property classes. Tier-0 lead material.
tags: []
sources: []
status: open
created: 2026-07-26T09:15:00Z
updated: 2026-07-26T09:15:00Z
---

# g2_divergence/L416_ks_mass_closing_composite/leads/ks_mass_duplication_tail

[[g2_divergence/L416_ks_mass_closing_composite/leads/_index|..]]

***

**Status: open.** The G2 door's tail (beyond-census
j > 100000, currently riding the analytic per-level estimate at recorded
standing) re-read in the volume register. A level-j window class is a
residue tube of Haar measure 2^(-j)
(the words-to-residues bijection of
[[wall/wallb/d1/L260_schedule_rigidity/_index|L260]], tier 2, cited); the
KS-mass sum is literally dwell-charge times tube-volume -- a
mass-transport bound. Inverse Collatz branches duplicate mass (preimages
2x always, (2x-1)/3 on one residue class -- branching factor 4/3 per odd
level in standard backward-tree bookkeeping), so per-level window counts
bounded by 2^(theta j) with theta < 1 are exactly
sub-duplication-rate statements. The published engine of this shape is
the Krasikov-Lagarias difference-inequality method (Acta Arith. 109
(2003) 237-258, density exponent x^0.84; Applegate-Lagarias density
bounds -- citations verified against the published record,
author-recorded).

**Cheapest decisive probe: the transfer certificate comes first.**  A
Krasikov--Lagarias difference-inequality computation can be finite while its
conclusion is unconditional: the finite object is an inductive certificate for
specified counting functions, not a sample of large integers.  The counting
functions recorded by that engine, however, are height-cutoff/preimage counts
below \(x\).  The target here is different: at each exact word level \(j\),
count the residue tubes whose \(v_2(x+1)\)-window lies beyond \(\Theta(j)\).
The published density exponent therefore does not transfer by changing
variables.

The missing bridge is a **density-to-window transfer lemma** with three
uniform legs:

1. map every counted level-\(j\) beyond-\(\Theta\) tube to a state of an
   augmented difference-inequality recurrence at a height cutoff \(X_j\), with
   a bounded fibre independent of \(j\);
2. compare the recurrence's height normalization with Haar tube mass
   \(2^{-j}\), without assuming that residue cylinders have comparable least
   positive representatives; and
3. preserve the window threshold and the sign gate through the induction, so a
   finite base certificate propagates to **all** \(j\ge100000\).

The second leg is the main price: preimage counts below \(x\) weight a tube by
how many representatives it contributes below a height cutoff, whereas the
KS-mass target gives every level-\(j\) tube the same mass \(2^{-j}\).
Neither an injection nor a bounded-multiplicity comparison is recorded here.
Accordingly, “run the existing inequalities and obtain
\(2^{0.96j}\)” is not yet a well-posed bounded probe.  The first executable
increment is to write the augmented state recurrence and prove the
bounded-fibre/normalization lemma; only then can a finite linear-program
certificate test a sub-duplication exponent.  A finite table of levels without
the inductive propagation leg would be calibration, not the advertised tail
bound.  No such probe has been run.


**Why bare sub-duplication is vacuous; the correct tube form.** On any
countable deterministic map, choose a positive summable seed measure mu and
1<lambda<2, let P push mass along the map, and set
w=sum_(n>=0) lambda^(-n) P^n mu.  Then w is positive and summable and
P w=lambda(w-mu)<=lambda w.  Thus existence of a point weight with branch
factor below 2 distinguishes no dynamics.

The usable statement lives instead on the word tree of level-j residue
classes, where both refinements always exist.  If P_j is the set of property
classes, child mass is at most lambda times parent mass, and
m_j=min_{u in P_j} w(u), then

    #P_j <= lambda^j w(root)/m_j.

To obtain #P_j<=2^(theta j), the bridge must prove the level-uniform lower
bound m_j>=w(root)(lambda/2^theta)^j.  This is the nonvacuous clause; without
it the resolvent construction above manufactures a weight for free.

A per-root fibre version cannot replace the tube statement.  Realizability of
word u over root x is one congruence modulo 3^a(u), and double counting gives

    sum_(x mod 3^j) #fibre_words_j(x) = sum_(|u|=j) 3^(j-a(u)).

Root aggregation therefore carries exponential multiplicity.  Uniformity must
be proved on the level-j tube classes themselves.  The odd inverse branch
(2x-1)/3 is the additive sign-site retained by this word-tree typing.

**Sign-site in the bridge.**  The odd inverse branch is available exactly at
\(x\equiv2\pmod3\), where \(y=(2x-1)/3\) is the odd predecessor.  The augmented
recurrence must retain that gate together with the \(v_2(x+1)\) threshold.
Erasing either while passing from tubes to height counts produces a
sign-blind density certificate and cannot carry the KS window conclusion.

**Registers.** Volume/duplication register native. State-machine price:
the backward-tree automaton whose (2x-1)/3 branch is the +1 site.

**Sign-site.** Depth events are v_2(x+1) events -- the +1 sits inside
the window definition itself; the duplication reading prices how much
backward mass the +1 branch feeds per level.

**Fences.** DIV-face only by construction; no Fourier object; nothing
rides the L417 RIDER; the walls are consumed only through the cited
bijection.
