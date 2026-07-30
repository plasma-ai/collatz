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
  state sharing never beats bisimulation reduction, decrement-routed
  chains excepted. Tier 0.
tags: []
sources: []
status: open
created: 2026-07-30T00:00:00Z
updated: 2026-07-30T04:34:05Z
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
zero; the single-completion fence on 1458 prime-power tuples; and
the modulus-axis facts.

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

**Fence 3 (state sharing cannot cut the modulus).** If \(\ell_s\equiv\ell_{s'}
\pmod m\) then \(E(s,x,y)\equiv E(s',x,y)\) for every \((x,y)\), so one affine rule
serves both states and they must carry the same instruction type. Each type pins
that rule's intercept — \(\ell_t=A_i\ell_s+\beta_i\) for `INC(i,t)`,
\(A_i\ell_{\rm nz}-\ell_s=\gamma_i\) for `DEC(i)`, \(\ell_z-\ell_s=\delta_i\) for
`ZERO(i)` — so differencing the relation at \(s\) against the one at \(s'\) sends
the congruence to the targets: exactly, along `INC` and `ZERO` edges; weakened by a
factor \(A_i\) along `DEC` edges. Hence sharing demands type-matched forward
orbits, and distinct states with identical forward behaviour are bisimilar,
mergeable without changing the machine. Sharing therefore never drops the class
count below the number of bisimulation-inequivalent states, and
\(m\ge6\cdot(\text{bisimulation classes})\).

Instantiated: the six-state doubling toy's only same-type pair is its two `INC(1)`
states, whose targets are a `DECJZ(0)` and an `INC(1)`. Sharing them forces
\(\ell_0\equiv\ell_2\pmod m\), which would demand slope \(1/2\) and slope \(3\) of
one rule — checked for every \(m<400\) and every congruent label pattern, with no
exception. So \(m=36\) is optimal for that toy inside this discipline. *Named gap:*
a sharing chain routed through decrements loses a factor \(A_i\) of congruence per
step and is not excluded here; that case is the one open route to a modulus below
396 that this lead leaves standing.

All three fences name the same resource as the boundary's content: **branch
selection that reads a single prime, and one residue per behaviourally distinct
state.** The instance reads one prime and has one state; the family's known
universality mechanisms need at least two primes and, so far as this discipline
goes, one residue per state.

## Extension-axis card

Each row: the anchor, where the exact \(+1\) sits after the extension, the tool
class that placement opens, and the price.

| Axis | Anchor | Where the \(+1\) sits | Tool class | Price / finding |
|---|---|---|---|---|
| **M — branch modulus and completion** | Conway 1972 (rational-game denominators fix the period); Kaščák 1992 (modulus-396 universal one-state benchmark); the [[g2_divergence/L417_carry_four_gap_reduction/leads/complexity_transfer_ledger/_index\|L417/L566 complexity_transfer_ledger]] for placement discipline. Sub-axis **M2**: prime-power moduli = single-completion branch selection. | At the exact point, the odd-residue affine term. Conway's multiplicative compiler has no \(+1\) at all. In the offset compiler it dissolves into a table of target-label corrections plus baselines \((1-p)Q\) — an incidental coefficient \(+1\) there is not a distinguished Collatz carry. | Mixed-modulus residue arithmetic, CRT, rational games; on M2, \(p\)-adic dynamics and automata. | The toys compile at \(m=24,36\); at power-of-two state stride, \(m=24=3\cdot8\) and \(48=3\cdot16\), isolating 3 as the sole odd factor — spent exactly on the second counter's zero test. Fence 1′ prices the axis exactly inside the discipline: the modulus must carry one prime from each base beyond its valuation in \(Q\), so no prime-power modulus works and \(m\ge6\) with \(6\) forcing bases split across \(\{2,3\}\). Fence 2 shows the whole band \(2\le m<396\) is open, with the even part blocked from below by the instance. |
| **B — additive constants** | Conway 1972 obtains unpredictability with every \(b_r=0\); the exact map has one \(b_{\rm odd}=+1\); the L417 costume table requires the defect's placement to stay visible. | Conway: nowhere — sign-site idle, and this is structural (every \(b_r=0\) by construction). Offset compiler: arbitrary signed label and baseline corrections on many branches. Exact map: one fixed \(+1\), consumed on every odd step. | Affine conjugacies, Diophantine congruences, finite-control compression. | On the four-state toy the multiplicative compiler costs modulus 770 where arbitrary offsets cost 24 — a toy axis price, not a universal-modulus comparison. Restricting the whole correction table to the exact singleton \(+1\) destroys the state-update invariant; no repair is known. **The offset tables' zero count of intercept-exactly-\(+1\) branches is a labelling artifact, not evidence of \(+1\)-idleness**: a machine whose `DECJZ` zero target is its source label plus one produces such branches immediately (checked). The structural \(+1\)-idleness claim rests on the multiplicative compiler alone. |
| **S — state and register coupling** | Conway encodes control as an exponent coordinate; Kaščák shows one state already suffices at the benchmark. | An external finite state merely relocates the \(+1\) to a selected transition; the offset compiler folds the state into \(n\bmod Q\), but its corrections still carry control. | Minsky machines, FRACTRAN, finite-control transducers. | Extra named states are not where the power lives — they arithmetize. The price is paid instead in residue labels, state primes, or additive corrections, so a multi-state simulation alone supplies no family-to-instance bridge. Inside the offset discipline the labels must be distinct, so \(Q\ge q\) and \(m=6Q\ge6q\). Lifting that confinement — letting distinct states share a residue class through congruent labels — is the only way \(6q\) could fall, and Fence 3 mostly closes it: the intercept relations propagate the congruence forward along `INC` and `ZERO` edges without loss, so sharing needs type-matched forward orbits and therefore never beats bisimulation reduction. `DEC` edges weaken the propagation by a factor \(A_i\) per decrement; that case is the one open sub-396 lead on this route. |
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
(66 ties). The route must therefore either cross the 65-state threshold or
compile richer instructions without expanding them into elementary states. That
is a sharp obligation inside this compiler, not a lower bound for all GCF
constructions.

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
