---
name: models_computation/L19_immortal_tag_configurations/leads/minimal_gap_object
desc: |
  Open lead: the minimal-gap object for the commissioning door. The
  mechanism is residue-decoded prime-exponent simulation; the axis
  card prices six extension axes with the +1's placement on each;
  the bridge obligation states exactly what a family-to-instance
  hardness transfer would need. Three fences: no prime-power branch
  modulus admits a step-exact separable two-counter simulation
  (single-completion fence, with its exact arithmetic criterion);
  the modulus axis has no decidable floor above m = 1, so the band
  from the instance to Kascak's 396 is open on both sides; and
  state sharing is exactly bisimulation reduction -- the DEC case
  closed, the least modulus exactly 6 b(P), and the closure
  grade-sharp (false at orbit-only correctness). The explicit published route is decided: Ivanov's U_2 quotients to
  270 classes, so the route prices at 1620 > 396, dead by exact
  computation; the below-side floor is b(P) >= 6 (no five-class
  machine is weakly universal), so the residual window is b(P) in
  [6, 65] at candidate-proof grade on both sides; and a single
  completion is enterable at orbit grade by an explicit modulus-3
  witness on a designated finite orbit. Tier 0.
tags: []
sources: []
status: open
created: 2026-07-30T00:00:00Z
updated: 2026-07-30T06:50:56Z
---

# models_computation/L19_immortal_tag_configurations/leads/minimal_gap_object

[[models_computation/L19_immortal_tag_configurations/leads/_index|..]]

[[models_computation/L19_immortal_tag_configurations/leads/minimal_gap_object/evidence/_index|evidence/]]: Machine evidence for the minimal-gap object: the residue decoder;
the offset compiler built from its displayed formulas, step-exact
on two toys and five machines it was not tuned on, with
integrality and positivity on whole residue classes and 6Q
confirmed as the least semantic period; mutation falsifiability;
the sign-site counts plus the machine that produces a +1
intercept; the purely multiplicative compiler with all intercepts
zero; the single-completion fence on 1458 prime-power tuples; the
modulus-axis facts; the completed state-sharing fence's exact
six-phase slope table, 22400-row DEC-target grid, bisimilar
division-cascade control, solved re-derivation with nothing
hard-coded, and 75005-compiler non-vacuous sweep; the least
modulus attained at exactly 6 b(P); and the grade boundary --
the certified orbit-only witness at m = 6 against 6 b(P) = 12,
the 27000-case profile grid, and the 3897-witness census.

***

**Status: open.** The first pass at bar (a) of the commissioning door
[[models_computation/L19_immortal_tag_configurations/doors/minimal_programmable_extension/_index|minimal_programmable_extension]].
Everything below is tier 0, author-recorded: the compiler theorem and the fence are
candidate arguments awaiting adversarial audit, the sign-site counts are
computations, and the published-boundary statements are cited literature, not
results of this tree. Nothing here beats Kaščák's modulus-396 record.

## The object

A generalized Collatz function (GCF) of modulus \(m\) is a map
\(g:\mathbb Z_{>0}\to\mathbb Z_{>0}\) carrying one rational affine rule
\(g(n)=a_rn+b_r\) on each class \(n\equiv r\pmod m\), the coefficients chosen so
every value is a positive integer. This is Conway's 1972 definition. The exact
map is the modulus-2 point: \(g(2u)=u\), \(g(2u+1)=3(2u+1)+1\).

The **minimal programmable extension** is not a single integer until an encoding
discipline is fixed. It is a Pareto boundary between the exact point and the
classes admitting an effective compiler for a universal machine, and the axis
card below is the boundary's chart. Three exactness grades separate claims that
look alike: a **step-exact compiler** outputs \((g,E,H)\) with
\(g(E(C))=E(\operatorname{step}_P(C))\) and halting iff the encoded halt set is
reached; an **orbit embedding** may spend a computable number of microsteps per
machine step with a decidable synchronization section; a **reachability
reduction** preserves only the halting biconditional. Claims at a lower grade
never inherit the higher one.

**The mechanism: residue-decoded prime-exponent simulation.** Unbounded counters
occupy prime exponents; finite control is either another prime track
(Conway/FRACTRAN) or an additive state offset; divisibility of a denominator
performs a zero test; residue branching turns first-applicable rational
instructions into one affine rule per residue. Conway's theorem says rational
games built this way compute every partial recursive function **with every
\(b_r=0\)**. That last clause is the whole sign story of this lead: the family's
computational power never reads an affine defect.

## The three fences

**Fence 1 (single completion).** Fix \(A,B\ge2\), \(Q\ge1\), \(C\in\mathbb Z\),
one bounded label \(\ell_s\) per state, and the one-step separable encoding
\(E(s,x,y)=Q(C+A^xB^y)+\ell_s\). If \(m=p^e\) is a prime power, no modulus-\(m\)
GCF step-exactly simulates a two-counter machine that zero-tests both counters.

*Proof.* One lemma covers every case. Suppose four configurations
\((s,x_1,0),(s,x_2,0),(s,x_1,w),(s,x_2,w)\) — with \(x_1\ne x_2\), \(w\ge1\), and
\(s\) a state whose instruction is `DECJZ` on the \(B\)-exponent counter — share a
residue class mod \(m\). They then share one rule \(f(n)=(an+b)/d\), whose slope
is forced by any two prescribed input/output pairs. The \(y=0\) family forces
\(a/d=Q(A^{x_2}-A^{x_1})/Q(A^{x_2}-A^{x_1})=1\); the \(y=w\) family, whose targets
carry \(B^{w-1}\) against inputs carrying \(B^{w}\), forces \(a/d=1/B\). Since
\(B\ge2\) these differ. The collision exists in each of three exhaustive cases:
if \(p\mid A\) take \(x_1=e,x_2=e+1,w=1\) (all four products vanish mod \(p^e\));
if \(p\mid B\) run the mirrored lemma on the other counter; if \(p\nmid AB\) take
\(x_1=L_A,x_2=2L_A,w=L_B\) for the multiplicative orders of \(A,B\) in
\((\mathbb Z/p^e)^\times\) (all four products are \(\equiv Q\)). \(\square\)

**Fence 1′ (the exact criterion).** The lemma's hypothesis is purely arithmetic
and can be solved. Say \((m,Q,A,B)\) *fails the \(y\)-test* when
\(m\mid QA^{x}(A^{\delta}-1)\) and \(m\mid QA^{x}(B^{w}-1)\) for some \(x\ge0\),
\(\delta,w\ge1\) — exactly the conditions that put the Lemma's four points in one
class, since only the products \(QA^xB^y\) vary. Then:

> \((m,Q,A,B)\) fails the \(y\)-test **iff** no prime \(p\) has \(p\mid B\),
> \(p\nmid A\), and \(v_p(m)>v_p(Q)\).

*Proof.* With \(G_x=\gcd(m,QA^x)\) and \(M_x=m/G_x\), every prime has zero
valuation in one of \(M_x\), \(QA^x/G_x\), so those are coprime and
\(m\mid QA^xt\iff M_x\mid t\). The \(y\)-test therefore asks that some power of
\(A\) and some power of \(B\) be \(\equiv1\pmod{M_x}\), i.e. that both be
invertible there. \(M_x\) stabilizes at
\(M_\infty=\prod_{q\mid m,\;q\nmid A}q^{\max(0,v_q(m)-v_q(Q))}\), in which \(A\) is
always invertible; so the test fails iff \(\gcd(B,M_\infty)=1\), which is the
stated condition. \(\square\)

Hence a step-exact simulator of a machine zero-testing both counters forces two
primes \(p\ne r\) with \(p\mid B,\;p\nmid A,\;v_p(m)>v_p(Q)\) and
\(r\mid A,\;r\nmid B,\;v_r(m)>v_r(Q)\). Fence 1 is the prime-power corollary: a
prime power admits at most one such prime. Further consequences: \(m\) is
divisible by \(r^{\,v_r(Q)+1}p^{\,v_p(Q)+1}\); the two bases must have distinct
prime supports in both directions; \(m\ge6\), and \(m=6\) forces
\(\{r,p\}=\{2,3\}\) with one prime in each base. **The probe compiler's
\((m,Q,A,B)=(6Q,Q,2,3)\) satisfies the criterion with \(r=2\), \(p=3\) at every
stride** — so the factor 6 in its modulus is not a design choice but the least
legal value of the forced part, spent exactly on the two zero tests.

Since branch selection by \(n\bmod p^e\) is exactly a locally constant function of
\(n\)'s image in \(\mathbb Z_p\), Fence 1 reads: **no single-completion branch
criterion programs a two-counter machine in this discipline.** The exact
instance's criterion, \(n\bmod2\), is single-completion. Along the branching axis
the cheapest programmable extension is therefore not "more residues" but a second
completion.

This re-aims the area's never-built decidable-island instrument: the
[[models_computation/_index|area index]]'s ISLAND-23 recipe points its mandatory
first node at 2-adic continuity (power-of-2 branching moduli), and Fence 1 says
that target is not distinguished — every single-prime continuity class fails the
same way, so an island attempt must attack one of the reopening conditions on
the fence's face, never a different prime.

*Named gap, on the fence's face.* The hypothesis is step-exactness on **every**
configuration; the colliding families use configurations a particular machine
need not reach. A simulation required to be correct only on the forward orbit of
a designated start is not excluded. That is a fifth reopening condition beside
the four the discipline already admits: nonseparable encodings, encodings whose
zero/nonzero configurations stay distinguishable by low digits, microcoded or
multi-step simulation, and encodings that change between phases.

**Fence 2 (no decidable floor above \(m=1\)).** Reachability for modulus-1 GCFs is
decidable: positivity forces \(a\ge0\) and \(a+b\ge1\) over \(\mathbb Z\), and each
of \(a=0\) (constant), \(a=1\) (arithmetic progression), \(a\ge2\)
(\(g(n)-n=(a-1)(n-1)\ge0\), strictly increasing past the fixed point) is settled
by bounded search. But the exact map is a modulus-2 GCF in both its standard
presentations, and \(\mathrm{GCF}(2)\subseteq\mathrm{GCF}(m)\) whenever
\(2\mid m\). So for **every even** \(m\) up to and including Kaščák's 396, a
decidability proof for that class would decide Collatz reachability uniformly.

Consequence: the boundary along the modulus axis is not a threshold between a
known-decidable and a known-undecidable regime. It is an **open band** —
\(m=1\) decidable, \(m=396\) undecidable, everything between open — whose lower
endpoint is pinned by the instance itself. The two ways to narrow it are
asymmetric: from above by a construction at modulus \(<396\); from below by a
decidability result, which is blocked at every even \(m\). The least modulus in
the band whose class avoids the instance is \(m=3\), which makes
\(\mathrm{GCF}(3)\) reachability the only small-modulus decidability question that
does not have to settle a Collatz-type problem first. Stated as a target, not a
claim about its difficulty.

**Fence 3 (state sharing cannot cut the modulus; the DEC case is
closed).** Work at the probe's fixed parameters
\(E(s,x,y)=Q(C+2^x3^y)+\ell_s\), branch modulus \(6Q\), and step-exactness on
every configuration. Define \(s\sim_Qt\) iff
\(\ell_s\equiv\ell_t\pmod Q\). Then \(\sim_Q\) is a machine bisimulation.

The missed constraint is cross-status residue overlap. The possible product
residues \(2^x3^y\bmod6\) are \(0,1,2,3,4\). The four residues
\(0,2,3,4\) each contain two configurations with distinct products and fixed
zero/nonzero status, so they force the branch slopes:
\[
\begin{array}{c|cccc}
\text{instruction}&0&2&3&4\\ \hline
\operatorname{HALT}&1&1&1&1\\
\operatorname{INC}(0)&2&2&2&2\\
\operatorname{INC}(1)&3&3&3&3\\
\operatorname{DECJZ}(0)&1/2&1/2&1&1/2\\
\operatorname{DECJZ}(1)&1/3&1&1/3&1.
\end{array}
\]
If \(\ell_t-\ell_s=Qh\), comparing the common residue rules at phase
\(h\bmod6\) gives exactly: `HALT`, `INC(0)`, and `INC(1)` can pair only with
themselves at every phase; `DECJZ(0)` can pair only with itself and only at
phases \(0,2,4\); `DECJZ(1)` can pair only with itself and only at phases
\(0,3\). Thus related states have the same instruction type.

Equality of the common affine intercepts now propagates \(\sim_Q\) to every
corresponding target. For related sources \(s,s'\) with `INC(i)` targets
\(u,u'\),
\[
\ell_{u'}-\ell_u=A_i(\ell_{s'}-\ell_s).
\]
For `DECJZ(i)` sources \(s,s'\), the zero-target difference is unchanged,
while their nonzero targets \(u,u'\) satisfy
\[
A_i(\ell_{u'}-\ell_u)=\ell_{s'}-\ell_s.
\]
The phase table makes \(2\mid h\) for `DECJZ(0)` and \(3\mid h\) for
`DECJZ(1)`, so the divided difference is still a multiple of \(Q\).
A rich zero family paired with the unique both-zero configuration supplies
the zero-intercept equality in the nonzero phases. These are exactly the
deterministic bisimulation clauses.

Consequently a pair shared modulo \(6Q\) is bisimilar, every
modulo-\(Q\) label class lies inside one behavioral class, and
\[
Q\ge\#(\text{bisimulation classes}),\qquad
6Q\ge6\#(\text{bisimulation classes}).
\]
In the prior DEC notation \(\ell_s-\ell_{s'}=6kQ\), a nonzero target with
\(A_i\nmid k\) ceases to share modulo \(6Q\) but remains congruent modulo
\(Q\), so it remains bisimulation-matched. The apparent loss of a factor
weakens literal residue equality, not behavioral equivalence. There is no
DEC-routed exception.

The evidence reconstructs the complete phase table in exact arithmetic,
re-derives it independently by exact linear elimination with nothing
hard-coded, checks 22,400 alleged target-type escapes with zero mismatch
survivors, sweeps 75,005 genuinely table-compatible whole compilers with
zero congruent non-bisimilar pairs, and realizes a bisimilar six-state
division cascade as a non-vacuity control. The proof is stronger than the
encoding-injectivity cascade: injectivity is not assumed.

The hypothesis "step-exact on **every** configuration" is sharp, not a
convenience. Confine a state to a reachable-orbit profile and its unused
branches never enter the encoding's image, so the slopes that force the
instruction type are no longer forced: a `DECJZ(i)` state whose counter
\(i\) is never positive is an unconditional jump on that orbit and can share
a residue class modulo \(6Q\) with a `HALT`, an `INC`, or the other
`DECJZ` — the forced relation being only \(\ell_{z}=\ell_s\) on its zero
target. Over the fifteen counter-status profiles per state, all six phases
and all twenty ordered cross-type pairs, 6,126 of the 27,000 cases admit
genuine cross-type sharing (a common class modulo \(6Q\) served by one
rule), against none at all when both states are unrestricted.

**The closure is exactly as wide as its grade.** With step-exactness demanded
on every configuration the sharing axis is shut, and with the compiler probe
the least modulus is exactly \(6b(P)\). One grade down — correctness only on
the reachable set, the grade most published universality constructions
actually use — the bound is **false**. Take state 0 = `DECJZ(0)` with
nonzero target 0 and zero target 1, state 1 = `HALT`, so \(b(P)=2\); run it
from \((0,x_0,0)\) for \(x_0\le4\); its six reachable configurations are
compiled by \(E(s,x,y)=20+2^x3^y+\ell_s\), \(\ell=(0,-4)\), with the
modulus-\(6\) table \(n\mapsto n/2+10\) on classes \(0,4\),
\(n\mapsto n/3+10\) on class \(3\), and the identity on classes \(1,2,5\) —
every rule integral and positive on its whole class. So \(m=6<12=6b(P)\).
The same table breaks at \((0,0,1)\), off the reachable set: the compression
exists precisely because the configurations that force the instruction-type
distinction are absent. Exhaustively, over all two- and three-state programs
at \(Q\in\{1,2\}\) — orbit-truncated programs and programs with an
unreachable state both excluded — 3,897 such witnesses exist, 3,889 of them
needing no degenerate zero-slope rule.

All three fences name the same resource as the boundary's content: **branch
selection that reads a single prime, and one residue per behaviourally distinct
state.** The instance reads one prime and has one state; the family's known
universality mechanisms need at least two primes and, exactly in this discipline,
one modulo-\(Q\) label per behavioral bisimulation class.

## The orbit-grade witness: a single completion is enterable at orbit grade

Fence 1's named gap — a simulation required to be correct only on the forward
orbit of a designated start is not excluded — is answered in the direction
**enterable**, at toy finite-orbit grade (candidate proof, explicit
existential witness, tier 0). The modulus-3 generalized Collatz function
\[
g(n)=
\begin{cases}
(n+84)/3,&n\equiv0\pmod3,\\
(n+83)/3,&n\equiv1\pmod3,\\
n,&n\equiv2\pmod3
\end{cases}
\]
— a genuine GCF, each branch integral on its whole class, branch modulus a
prime power, hence a single completion — reproduces step for step the whole
encoded forward orbit
\[
52\longmapsto45\longmapsto43\longmapsto42\longmapsto42
\]
of the two-state program \(0:\operatorname{DECJZ}(1,\to1,\to0)\),
\(1:\operatorname{DECJZ}(0,\to1,\to0)\) from \((0,1,1)\), under the lead's
separable offset encoding \(E(s,x,y)=2(20+2^x3^y)+s\); the four steps
exercise the zero and the nonzero branch of `DECJZ` on each counter, and
\(E\) is injective on the orbit.

The claim is exactly as wide as its grade, and three boundaries hold it
there. It does not touch Fence 1 or Fence 1′, whose step-exact statements
force two branch primes and \(6\mid m\) — the witness's correctness is
demanded on one designated finite orbit only, where the arbitrary defects
\(84/3\) and \(83/3\) can be fitted to the orbit's five values. It is not an
unbounded universal orbit simulation — whether an orbit-grade
single-completion GCF can carry unbounded universal computation is open, and
that question, not this witness, is what a family-to-instance bridge would
need. And on the same search's declared domain (169 two-state programs, 25
seeds, the fixed encoding \(C=20\), \(Q=2\), the stated fitter), modulus 2
admits **no** such witness while modulus 3 admits exactly this one —
computational evidence bounded to that domain, not a global modulus-2
impossibility. This is the same orbit-only grade at which the sharing
closure's \(6\,b(P)\) bound fails (the grade boundary above), and the two
facts point the same way: the orbit-restricted regime is genuinely cheaper
than the step-exact one, on both the completion axis and the sharing axis.

## Extension-axis card

Each row: the anchor, where the exact \(+1\) sits after the extension, the tool
class that placement opens, and the price.

| Axis | Anchor | Where the \(+1\) sits | Tool class | Price / finding |
|---|---|---|---|---|
| **M — branch modulus and completion** | Conway 1972 (rational-game denominators fix the period); Kaščák 1992 (modulus-396 universal one-state benchmark); the [[g2_divergence/L417_carry_four_gap_reduction/leads/complexity_transfer_ledger/_index\|L417/L566 complexity_transfer_ledger]] for placement discipline. Sub-axis **M2**: prime-power moduli = single-completion branch selection. | At the exact point, the odd-residue affine term. Conway's multiplicative compiler has no \(+1\) at all. In the offset compiler it dissolves into a table of target-label corrections plus baselines \((1-p)Q\) — an incidental coefficient \(+1\) there is not a distinguished Collatz carry. | Mixed-modulus residue arithmetic, CRT, rational games; on M2, \(p\)-adic dynamics and automata. | The toys compile at \(m=24,36\); at power-of-two state stride, \(m=24=3\cdot8\) and \(48=3\cdot16\), isolating 3 as the sole odd factor — spent exactly on the second counter's zero test. Fence 1′ prices the axis exactly inside the discipline: the modulus must carry one prime from each base beyond its valuation in \(Q\), so no prime-power modulus works and \(m\ge6\) with \(6\) forcing bases split across \(\{2,3\}\). Fence 2 shows the whole band \(2\le m<396\) is open, with the even part blocked from below by the instance. |
| **B — additive constants** | Conway 1972 obtains unpredictability with every \(b_r=0\); the exact map has one \(b_{\rm odd}=+1\); the L417 costume table requires the defect's placement to stay visible. | Conway: nowhere — sign-site idle, and this is structural (every \(b_r=0\) by construction). Offset compiler: arbitrary signed label and baseline corrections on many branches. Exact map: one fixed \(+1\), consumed on every odd step. | Affine conjugacies, Diophantine congruences, finite-control compression. | On the four-state toy the multiplicative compiler costs modulus 770 where arbitrary offsets cost 24 — a toy axis price, not a universal-modulus comparison. Restricting the whole correction table to the exact singleton \(+1\) destroys the state-update invariant; no repair is known. **The offset tables' zero count of intercept-exactly-\(+1\) branches is a labelling artifact, not evidence of \(+1\)-idleness**: a machine whose `DECJZ` zero target is its source label plus one produces such branches immediately (checked). The structural \(+1\)-idleness claim rests on the multiplicative compiler alone. |
| **S — state and register coupling** | Conway encodes control as an exponent coordinate; Kaščák shows one state already suffices at the benchmark. | An external finite state merely relocates the \(+1\) to a selected transition; the offset compiler folds the state into \(n\bmod Q\), but its corrections still carry control. | Minsky machines, FRACTRAN, finite-control transducers. | Extra named states are not where the power lives — they arithmetize. The price is paid instead in residue labels, state primes, or additive corrections, so a multi-state simulation alone supplies no family-to-instance bridge. Inside the offset discipline the labels must be distinct, so \(Q\ge q\) and \(m=6Q\ge6q\). Allowing labels outside \([0,Q)\) does not lower the behavioral price: cross-status residue overlap makes congruence modulo \(Q\) itself a bisimulation. Hence \(Q\) is at least the number of behavioral bisimulation classes and \(m=6Q\) is at least six times that number, with no DEC-edge exception. The six-state division-cascade control shows that literal residue sharing can occur, but only between bisimilar copies. |
| **D — branching geometry** | GCFs branch on congruences; Koiran--Cosnard--Garzon 1994 make 2-D piecewise-affine reachability undecidable while the general 1-D interval problem stays open; De Mol 2008/2009 locate tag simulation and the small-system frontier; [[models_computation/L17_tag_system_equivalence/_index\|L17]]--[[models_computation/L19_immortal_tag_configurations/_index\|L19]] carry the in-tree tag costume; Stérin--Woods give string presentations of the instance. | Congruence costume: an affine branch constant. Interval costume: an interval-selected translation. Word costume: the carry, output, or extra production symbols. A construction that forgets the marked translation is sign-blind. | CRT and rational games; polyhedral reachability; rewriting, automata, transducers. | Changing geometry is not a reduction. It earns ground only with an effective simulation back to the exact parity branches where the marked \(+1\) is actually read. |
| **E — encoding discipline** | Conway gives a computation embedding through rational games; the probe here gives a direct step identity for a program-specific affine GCF; L17 distinguishes native from bridged clocks. | At step-exact grade the branch formula names every use of an additive correction. At orbit or reachability grade the \(+1\) may hide inside a synchronization section, which must then be named and checked. | Bisimulation and invariant proofs, compiler correctness, reachability reductions. | Boundary statements must carry their grade. The probe is step-exact but only for the enlarged affine class; family-level undecidability may use the weaker grade and cannot be silently upgraded. |
| **F — definability fence** | [[models_computation/L274_per_r_buchi_definability/_index\|L274]]: fixed-length realized-word registers are existentially definable in base-2 Büchi arithmetic; [[models_computation/L275_per_r_decider_artifact/_index\|L275]] is the tier-0 finite decider. Dhiman--Pandey (arXiv:2602.06066v2) prove unparameterized reachability for \(T_{q,d}\) (\(q,d\) odd, \(q+d\) a power of two, so \(T_{3,1}\) included) is not definable in \(\langle\mathbb N,+,V_q\rangle\) — base \(q\), not base 2 — by Cobham's theorem, with no universality embedding. | In L274 the sign sits in the suffix congruence tower; in Dhiman--Pandey the fixed \(+d\) helps isolate the halving cycle that extracts powers of two. Neither turns the \(+1\) into a program register. | Büchi arithmetic, automatic structures, Cobham-type nonrecognizability. | Per-length automaticity does not give uniform reachability, and nondefinability is not universality. This fence keeps either side from being mislabelled as the programmable boundary. |

## The priced bridge obligation

There is **no live family-to-instance transfer identity** in the arsenal. To
infer hardness of the exact instance from family hardness one needs an effective
reduction landing in the single fixed map \(T\), not in a program-dependent GCF.
Concretely it must supply:

1. a computable encoding of arbitrary machine/input pairs into starting integers
   for that one map;
2. a step-exact invariant, or an orbit embedding with a decidable synchronization
   section and computable timing;
3. a halt marker with both directions proved and no accidental hits; and
4. a **sign-consuming clause** — the transition at which the odd-branch \(+1\) is
   indispensable. A construction whose proof still works with every \(b_r=0\), or
   after replacing \(+1\) by the \(-1\) twin, has not crossed the bridge.
   The previously priced DEC-sharing collision equation
   \(Q(2^x3^y-2^{x'}3^{y'})=km\) would read the integrality coordinate of the
   same \(2\)-versus-\(3\) datum as \(\Delta=2^A-3^K\), but Fence 3's complete
   phase table closes state sharing before that global equation is reached; the
   closure therefore consumes no sign of \(\Delta\) and supplies no
   family-to-instance transfer.

Conway spends freely chosen denominator primes and residue branches; the offset
compiler spends an odd counter prime, \(Q\) state labels, and an arbitrary table
of corrections. The exact map supplies none of those freedoms beyond parity and
one affine defect. The gap is precisely the missing compiler that replaces those
resources by dynamics generated by that fixed defect — and Fence 1 says why the
substitution is hard rather than merely unattempted: in this discipline the
resource being spent is a second prime in the branch criterion, and the instance
has one.

## The compiler probe

The mechanism instantiated, and the state-count target it produces.

For a deterministic \(q\)-state two-counter machine and any \(Q\ge q\), the
encoding \(E(s,x,y)=Q(1+2^x3^y)+s\) and the branch table

\[
\begin{array}{c|c}
\text{outcome}&g(n)\\ \hline
\operatorname{INC}(0,s')&2n-Q+(\ell'-2\ell)\\
\operatorname{INC}(1,s')&3n-2Q+(\ell'-3\ell)\\
\operatorname{DEC}(0,s')&(n+Q+2\ell'-\ell)/2\\
\operatorname{DEC}(1,s')&(n+2Q+3\ell'-\ell)/3\\
\operatorname{ZERO}(i,s')&n+(\ell'-\ell)\\
\operatorname{HALT},\ \text{unused}&n
\end{array}
\]

give a step-exact GCF of modulus \(6Q\), the decoder being
\(n\bmod Q=s\) together with \((1+2^x3^y)\bmod6\in\{2\},\{3,5\},\{4\},\{1\}\) for
the four counter statuses. Each denominator divides \(6Q\), so integrality on a
representative gives it on the whole class; substituting the encoding proves each
row; and \(6Q\) is the least semantic period of the generated table whenever the
machine has a non-`HALT` instruction (an all-`HALT` machine compiles to the
identity, of modulus 1). This is a candidate proof, and it is **not** a new
universality theorem: Conway 1972 already proves a stronger computability result
by a purely multiplicative rational game. Its value is the explicit
small-modulus probe and the axis price.

At the minimal stride \(Q=q\) the modulus is \(6q\), so this route beats 396
exactly when a compatible universal two-counter machine has at most 65 states
(66 ties) — sufficient, not sharp; the class currency below sharpens it, and
the decision it prices is recorded in the 65-class section. The route must therefore either cross the 65-state threshold or
compile richer instructions without expanding them into elementary states. That
is a sharp obligation inside this compiler, not a lower bound for all GCF
constructions.

**The bound is attained: the least modulus is exactly \(6b(P)\).** Fence 3
gives \(Q\ge b(P)\) for every step-exact separable offset compiler of \(P\),
where \(b(P)\) counts the classes of \(P\)'s coarsest bisimulation. The probe
above supplies the other direction. Apply it to \(P\)'s bisimulation quotient
\(\bar P\), which has \(b(P)\) states, at the minimal stride \(Q=b(P)\), and
label each state of \(P\) by its class, \(\ell_s:=\operatorname{class}(s)\).
Bisimilar states have class-equal targets, so the generated table satisfies
\(g(E(s,x,y))=E(\operatorname{step}_P(s,x,y))\) for \(P\) itself, not merely
for \(\bar P\). Hence, over the discipline's coupled parameters (stride
\(Q\), branch modulus \(6Q\)),
\[
\min\{\,6Q : \text{a step-exact separable offset GCF at stride } Q
\text{ simulates } P\,\}=6\,b(P).
\]
The attaining compiler *uses* label sharing — the states of one bisimulation
class occupy one residue — so the two halves of the sharing axis close
against each other: sharing is possible, and possible exactly up to
bisimulation, never past it. Inside this discipline the modulus question for
universality therefore reduces to a state-minimisation question: the least
modulus of a step-exact offset compiler for a universal two-counter machine
is \(6\min\{b(P):P\text{ universal}\}\), and the 65-state threshold above
sharpens to a 65-**class** threshold — this route beats 396 exactly when a
compatible universal two-counter machine with at most 65 bisimulation
classes exists (66 ties). No value for that minimum is claimed here, and no
comparison to Kaščák's 396 follows — that record is for an unrestricted GCF
construction and this discipline's floor is not known to be comparable to
it. The exhaustive check (all 169 two-state and all 15,625 three-state
programs compile at \(Q=b(P)\), labels equal to the bisimulation class) is
computational evidence for \(q\le3\); the argument above is the general
statement and is a candidate proof.

## The 65-class decision and the below-side floor

The compiler probe's obligation is decided against its explicit published
route, and the below side of the band now carries a floor of its own.
Everything here is tier 0: the class counts are finite computer-assisted
candidate proofs, the quotient and floor arguments are candidate proofs
awaiting adversarial audit, and the decision against the explicit route is a
conditional result riding the exact-floor theorem above.

**The explicit route prices out at 1620.** Ivanov's published 278-state weakly
universal elementary two-register machine \(U_2\) (Ivanov 2015, §5.2 and
Appendix; 165 `INC` + 112 `DECJZ` + 1 `HALT`) has coarsest
instruction-labelled bisimulation with exactly
\[
b(U_2)=b(U_2/{\sim})=270
\]
classes — computed by two independent algorithms (signature refinement and
greatest-fixed-point deletion) that agree on the partition, with exactly four
non-singleton classes,
\(\{45,150,270\}\), \(\{46,151,271\}\), \(\{200,230,256\}\),
\(\{201,231,257\}\), and the `HALT` class a singleton (candidate proof, finite
computer-assisted). The quotient retains \(U_2\)'s weak universality
(candidate proof, argument): the projection onto classes commutes with every
machine step, preserves both counters verbatim, and leaves the sole halt
state a singleton, so the same total recursive encoder and decoder witness
universality — and the argument uses nothing specific to \(U_2\), so it holds
for any elementary two-counter machine. Ivanov's universality theorem is
imported, never re-proved here. Hence, conditional on the exact-floor theorem
above,
\[
m_{\min}(U_2/{\sim})=6\cdot270=1620>396 :
\]
**the published-\(U_2\) route does not beat Kaščák's modulus.** That route is
dead, and its walling brick is this exact computation — behavioural size, not
logical incompatibility; it excludes nothing in the residual window below,
so the door stays open. The comparison itself carries a currency qualifier:
the two records differ in instruction discipline, encoded-input convention,
partial-function convention, and halting convention, so \(1620\) against
\(396\) compares branch moduli of universal reachability mechanisms, not
isomorphic machine formats. Kaščák's primary 1992 chapter is access-walled
and unread in this tree — the value 396 rides Lagarias's annotated
bibliography at authoritative-secondary grade; Ivanov's thesis was reached at
primary. The generic route through a universal register machine compiled to
two counters stays dead qualitatively: mechanical macro expansion inflates
the state space far past the published \(U_2\), which is the sharper
compatible control (qualitative obstruction; no figures are recorded for it).

**The below-side floor: \(b(P)\ge5\) (candidate proof).** Let \(P\) be an
elementary two-counter machine weakly universal in the sense of Korec 1996,
Definition 2.3(v) (with Kleene equality, so \(f\) total pulls a halting
decision for \(P\) back to the halting problem). There are exactly five
observations — `INC 0`, `INC 1`, `DECJZ 0`, `DECJZ 1`, `HALT` — and no
bisimulation class mixes two of them, so \(b(P)\) is at least the number of
observations \(P\) carries; and a weakly universal \(P\) carries all five,
because omitting any one makes halting decidable: with no `HALT` the
transition function is total; with no `DECJZ` on a counter, that counter is
never read and \(P\) is a one-counter machine with a passenger; with no `INC`
on a counter, that counter is non-increasing, so at most initial-value-many
successful decrements of it occur, cutting the run into finitely many
segments that are each one-counter computations in the other counter. One-counter halting is decided by
two facts: two zero-branches at one state repeat a configuration and the run
is periodic; and inside a zero-branch-free segment the control walk is
functional, so it cycles, and one complete zero-branch-free traversal of the
cycle with net counter delta \(\ge0\) dominates its predecessor pointwise and
replays forever (the pumping step is stated on a whole traversal, never on
the net delta alone — a delta-zero cycle can dip). Hence
\(b(P)\ge5\) and \(m=6\,b(P)\ge30\).

**The floor is 6 (candidate proof).** No elementary two-counter machine with
\(b(P)=5\) is weakly universal. Such a \(P\) has a one-state-per-observation
quotient — six targets over five classes, \(5^6=15{,}625\) shapes — that
inherits weak universality by the general quotient argument above, so it
suffices that every shape's halting relation is decidable. The \(4^6=4{,}096\)
`HALT`-free shapes halt from no configuration. For the remaining \(11{,}529\),
the monotone certificate — a revisit of a state with each counter unchanged,
or grown with no zero branch on it in between, replays forever — is sound,
and a case analysis on an infinite run shows it always fires: if neither zero
branch fires infinitely often the tail control walk cycles with non-negative
traversal deltas; if exactly one does, its zero events pin that counter at
zero and the other counter's values at those events cannot decrease forever;
and if both do, the zero events force both counters unbounded, so both `INC`
states recur, `HALT` can sit on neither a zero target nor an `INC` target,
and a `HALT` on a nonzero branch freezes its counter against the recurrence —
so that case needs a `HALT`-free shape, already dead. Hence halting is
decidable for every shape,
\[
b(P)\ge6,\qquad m=6\,b(P)\ge36 .
\]
The finite screen — all \(15{,}625\) shapes over a seed grid, every run
decided except in exactly three shapes, all three `HALT`-free, worst decided
run 186 steps at counter bound 20 — stands as independent computational
corroboration of the certificate's termination, no longer the carrier of the
bound.

**The residual window, two-sided at candidate-proof grade.** A compatible
universal two-counter machine strictly beating 396 through this route must
have
\[
b(P)\in[6,65],\qquad m=6\,b(P)\in[36,390],
\]
and \(b(P)=66\) ties at exactly 396. Both ends are candidate proofs of this
tree; \(b(U_2)=270\) sits far above the window. Open, in both directions:
whether \(b(P)=6\) is realizable at all — the six observations being
necessary is not sufficient, and the 6-class shape space (one observation's
class doubled) is the next finite question, sized at roughly \(6^7\) shapes
per choice of doubled observation but not run — and whether any compatible
universal machine exists in the window. Nothing filed here beats 396.

## Anchors

- J. H. Conway, *Unpredictable Iterations* (1972) — the GCF definition and the
  rational-game construction, additive constants all zero.
- S. A. Kurtz and J. Simon, *The Undecidability of the Generalized Collatz
  Problem* (2007), DOI 10.1007/978-3-540-72504-6_49 — \(\Pi^0_2\)-completeness.
- F. Kaščák, *Small Universal One-State Linear Operator Algorithm* (1992),
  DOI 10.1007/3-540-55808-X_31 — the modulus-396 benchmark.
- L. De Mol, *Tag Systems and Collatz-like Functions*, TCS 390 (2008), 92--101,
  DOI 10.1016/j.tcs.2007.10.020, and *On the boundaries of solvability and
  unsolvability in tag systems* (2009), arXiv:0906.3329 — both on the shelf.
- P. Koiran, M. Cosnard, and M. Garzon, *Computability with Low-Dimensional
  Dynamical Systems*, TCS 132 (1994), 113--128.
- P. Michel and M. Margenstern, *Generalized \(3x+1\) Functions and the Theory of
  Computation*, in Lagarias (ed.), *The Ultimate Challenge*.
- T. Stérin and D. Woods, *The Collatz Process Embeds a Base Conversion
  Algorithm*, arXiv:2007.06979.
- M. Dhiman and R. Pandey, *Non-Definability of Reachability in Büchi Arithmetic
  for a Family of Generalized Collatz Maps*, arXiv:2602.06066v2.
- In-tree: [[models_computation/L17_tag_system_equivalence/_index|L17]],
  [[models_computation/L18_regular_over_approximation/_index|L18]], and
  [[models_computation/L19_immortal_tag_configurations/_index|L19]] (tag
  costume and regular fences),
  [[models_computation/L274_per_r_buchi_definability/_index|L274]] and
  [[models_computation/L275_per_r_decider_artifact/_index|L275]] (definability),
  [[models_computation/L347_automatic_certificate_kills/_index|L347]]
  (automatic certificate kills), the
  [[g2_divergence/L417_carry_four_gap_reduction/leads/complexity_transfer_ledger/_index|L417/L566 complexity_transfer_ledger]]
  costume table, and the [[models_computation/_index|area index]]'s ISLAND-23
  record.

"396 is still the smallest published universal modulus" rests on the commissioned
survey plus a secondary benchmark page, not on an exhaustive bibliographic
proof, and must not be upgraded to a novelty theorem without that audit. The
state count of the published two-register machine used to price the naive
instantiation is a cited external number whose primary source has not been read
in this tree.
