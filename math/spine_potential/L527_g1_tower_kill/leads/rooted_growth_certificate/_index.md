---
name: spine_potential/L527_g1_tower_kill/leads/rooted_growth_certificate
desc: |
  A rooted-path soundness wrapper for the two-post-tape weld demand:
  exact witnesses settle every threshold through 27; K-path turns a
  safe rooted reverse path below 2^h into two post-tape compliant pd
  anchors; K-count gives the exact binomial count needed to force such
  a path.  The exit-register, ternary-digit-loss, and one-sided
  saturation obstructions pin the missing guarded three-lift theorem,
  and the width identity with the freeze theorem re-poses it as a
  positive pass-density demand: the guarded rooted reverse tree
  provably freezes at the probed root.  Tier 0 throughout.
tags: []
sources: []
status: open
created: 2026-07-31T07:59:34Z
updated: 2026-07-31T07:59:34Z
---

# spine_potential/L527_g1_tower_kill/leads/rooted_growth_certificate

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/rooted_growth_certificate/evidence/_index|evidence/]]: Exact standard-library verification of the finite rooted witnesses,
count-to-size paths, and the guard-closure obstruction fixtures.

***

**Status: open. Tier 0 throughout.** The finite frontier is exact
computational evidence.  K-path, K-count, and the guarded-undercount lemma are
candidate proofs awaiting an independent adversarial pass.  The two closure
obstructions are elementary candidate proofs with exact finite fixtures.  The
width identity and the freeze theorem are candidate proofs with exact
enumerated constants.  No guarded growth theorem is asserted.

## Setting

Use the positive shortcut map
\[
T(x)=
\begin{cases}
(3x+1)/2,&x\ \hbox{odd},\\
x/2,&x\ \hbox{even}.
\end{cases}
\]
Write
\[
d(x)=v_2(x+1),\qquad
D_3(x)=\max_{j\ge0}\{3d(T^j x)-2j\}.
\]
The maximum is attained.  A point is present-dominated (pd) when
\(D_3(x)=3d(x)\).  An anchor is the first odd point of a maximal odd run;
if its orbit clock is \(r\) and its depth is \(d\), its even exit is at
\(e=r+d\), and its clearance is
\[
Q_r=D_3(T^e n).
\]
These are the definitions and anchor forms of
[[g1_tower/L577_anchor_clearance_reduction/_index|L577]] (tier 1, read
live).

For an integer threshold \(V\ge1\), list the pd anchors in time order.  Its
**compliant prefix** is the longest initial segment on which every clearance
is strictly greater than \(V\).  An anchor is **post-tape** when its clock is
at least the seed's bitlength.  The weld demand asks for two post-tape
anchors in this prefix.

## The run-sequence calculus

List the orbit's maximal odd runs in clock order as \((\rho_i,\Delta_i)\):
run \(i\) begins at the anchor clock \(\rho_i\) with depth
\(\Delta_i=v_2(x_{\rho_i}+1)\), its even exit is at \(\rho_i+\Delta_i\), and
\[
g_i=\rho_{i+1}-\rho_i-\Delta_i\ge1
\]
is the gap of even letters before the next run.  Write
\(N_i=D_3(x_{\rho_i})\) and let \(Q_i\) be the anchor's clearance.

> **Run-sequence calculus (elementary).**
> \[
> Q_i=\max(0,\,N_{i+1}-2g_i),\qquad
> N_i=\max(3\Delta_i,\,Q_i-2\Delta_i),
> \]
> \[
> x_{\rho_i}\ \hbox{is pd}\iff Q_i\le5\Delta_i,
> \]
> and the anchor is harmless at threshold \(V\) iff
> \(Q_i>\min(5\Delta_i,V)\).

**Proof.** At an even clock \(x_j+1\) is odd, so \(d(x_j)=0\) and even
clocks contribute nothing to the suffix maximum defining \(D_3\).  Inside a
run the depth falls by one per clock while the discount grows by two, so
each run's contribution is maximal at its start.  Splitting the suffix
maximum at the run boundary gives the two displayed recursions.  The pd
criterion is the second one read backwards: \(D_3=3\Delta\) iff
\(Q-2\Delta\le3\Delta\).  Finally an anchor is harmless exactly when it is
not a pd anchor (\(Q>5\Delta\)) or is compliant (\(Q>V\)). \(\square\)

Three consequences worth stating.

- For the designed word \((1^D0)^m\) every run except the last has gap
  \(1\), so the calculus gives \(Q_i=\max(3D-2,\,Q_{i+1}-2D-2)\) at every
  designed anchor \(i\le m-2\) — a floor, not an equality.  A finite
  prefix fixes depths and gaps but not \(N_{i+1}\), hence not \(Q_i\):
  the equalities \(Q=3D-2\) and \(N=3D\) hold only under an explicit
  no-hijack/continuation hypothesis (THEOREM A's attenuated tail term
  staying under the floor), because the future can hijack the finite
  chain.  Seed \(737\) is the counterexample forcing the hypothesis: its
  first ten parities are \(10\,10\,11111\,0\), so its first two anchors
  form \((1^1 0)^2\), but the next anchor has depth \(5\); direct
  absolute suffix maxima give
  \((r,d,Q,\mathrm{pd})=(0,1,9,\mathrm{false}),\
  (2,1,13,\mathrm{false}),\ (4,5,4,\mathrm{true})\) and \(N_0=7\),
  \(N_1=11\) — not \(Q=1\), \(N=3\).  What is unconditional is the
  floor: \(Q_i\ge3D-2\), so **those anchors are compliant at every
  threshold \(V<3D-2\), for every \(m\), whatever the tail does**, while
  their exact clearances and pd flags are the tail's.  The last designed
  anchor's gap is the distance to the tail's next run, which the word
  does not fix; its exact clearance is the attenuated tail scalar of
  the attenuation law below (the \(V=27\) witness's third designed
  anchor \((116,10,4)\) shows the unpinned reading fails).  Compliance
  at the anchors \(i\le m-2\) is therefore not the difficulty in the
  weld demand.
- By the pd criterion, a designed anchor of depth \(D\) is pd **iff its
  true clearance is at most \(5D\)**.  This is the no-hijack event of
  [[spine_potential/L527_g1_tower_kill/leads/post_tape_entry_theorem/_index|post_tape_entry_theorem]]'s
  COROLLARY C written as one numerical inequality on one quantity.
- On the Mersenne carrier the calculus prices the seed anchor exactly: the
  seed run exits at clock \(2q\) and THEOREM W's (W2) puts the first
  designed anchor at \(2q+3\), so the gap is \(3\) and
  \(Q_0=\max(0,3D-6)=3D-6\).  Seed compliance \(Q_0>V\) is therefore
  \(3D-6>V\), i.e. \(D\ge\lceil(V+7)/3\rceil\) — the filed constant of
  COROLLARY C re-derived as exactly the seed anchor's compliance bar.
  Measured: \(Q_0=3,6,9\) at the verified \(V=1,5,7\) members.

The first recursion is the recursive form of the next-pd identity already
recorded on
[[spine_potential/L527_g1_tower_kill/leads/post_tape_entry_theorem/_index|post_tape_entry_theorem]]
(\(Q_r=3\delta'-2\tau\) at positive clearance), and the pd criterion is a
one-line consequence of
[[g1_tower/L577_anchor_clearance_reduction/_index|L577]]'s anchor form —
no novelty is claimed.  What the calculus adds is that the whole compliance
question becomes a one-dimensional backward recursion on the run-length
sequence, with no integer arithmetic — which is what makes the pd
inequality \(Q\le5D\) the visible residue of the pivot.  The calculus is
exact for the *realized* orbit; it says nothing about which words are
realized by a seed of a given bitlength — that is the tape inequality,
untouched here.

`evidence/util/run_calculus.py` recomputes every clearance, every \(D_3\)
at every anchor, and every pd flag from the run-length sequence alone and
compares against the exact \(D_3\) field: zero mismatches over ten integers
and \(668\) runs, the three rooted witnesses included, with the
calculus-derived compliant prefixes reproducing the exact ones.
`evidence/util/rs_verify.py` re-implements the same check inside an
independent streaming two-pass \(D_3\) verifier: exact on all \(763\,036\)
runs across six orbits — the three rooted witnesses (77, 128, 82 runs) and
the three verified Mersenne members (4\,773; 68\,743; 689\,233 runs) —
zero mismatches.

```sh
timeout 600 python3 evidence/util/run_calculus.py
timeout 600 python3 evidence/util/rs_verify.py --cases small \
  --output evidence/output/rs_verify_small.json
timeout 3600 python3 evidence/util/rs_verify.py --cases m7 \
  --output evidence/output/rs_verify_m7.json
```

## Designed-chain attenuation: the no-hijack event as one scalar

**Candidate proof awaiting adversarial audit; tier 0.**  The finite
verifications are exact computational evidence, tier 0.  Nothing here is a
divergence statement, a uniform witness theorem, or an H1 statement; the
TENDING horn binds every H1-adjacent reading.

Fix \(D\ge2\) and \(m\ge2\).  Say \(n\) **carries the designed chain
\((1^D0)^m\) at clock \(h\)** when \(x_h=T^hn\) is odd with
\(v_2(x_h+1)=D\) and the parity word of \(x_h,\ldots,x_{h+m(D+1)-1}\) is
\((1^D0)^m\).  Then the chain's anchors sit at clocks \(h+i(D+1)\),
\(i=0,\ldots,m-1\), each of depth exactly \(D\), the gaps between
consecutive designed anchors are \(1\), and the chain's **exit clock** is
\(e=h+m(D+1)\).  Write \(H=D_3(x_e)\).

> **THEOREM A (attenuation, candidate proof).** With the notation above,
> write \(\widetilde H=\max(0,H-2)\).  Then the designed clearances are
> exactly
> \[
> Q_{m-1}=\widetilde H,\qquad
> Q_i=\max\bigl(3D-2,\ \widetilde H-(m-1-i)(2D+2)\bigr)
> \quad(0\le i\le m-2).
> \]
> Consequently, for \(0\le i\le m-2\):
> 1. \(Q_i\ge3D-2\), so anchor \(i\) is **compliant at every threshold
>    \(V<3D-2\)**, whatever the tail does;
> 2. anchor \(i\) is **pd** \(\iff\widetilde H\le5D+(m-1-i)(2D+2)\).

**Proof.**  The \(m\)-th designed run exits at clock \(e-1\), which is
even, so \(d(x_{e-1})=0\) and
\(Q_{m-1}=D_3(x_{e-1})=\max(0,D_3(x_e)-2)=\widetilde H\).  For
\(i\le m-2\) the gap is \(g_i=1\) and the next run has depth \(D\), so the
calculus gives
\[
Q_i=\max(0,N_{i+1}-2),\qquad N_{i+1}=\max(3D,Q_{i+1}-2D),
\]
hence \(Q_i=\max\bigl(0,\max(3D,Q_{i+1}-2D)-2\bigr)
=\max(3D-2,\,Q_{i+1}-2D-2)\), the outer \(\max(0,\cdot)\) being inactive
because \(3D-2\ge4\).  Unrolling this from \(i=m-2\) down, with
\(Q_{m-1}=\widetilde H\), gives the displayed formula: the floor \(3D-2\)
absorbs the recursion whenever the attenuated tail term falls below it.
Item 1 is immediate.  Item 2 is the calculus's pd criterion
\(Q_i\le5D\) combined with \(3D-2\le5D\), so only the tail branch can
break pd. \(\square\)

**Reading.**  Each additional designed block attenuates the tail's
contribution by exactly \(2D+2\), and the designed floor \(3D-2\) is
untouched by the tail.  The no-hijack event at the weld's two anchors is
therefore **not** an unbounded-future condition: it is the single
inequality
\[
\widetilde H\le5D+(m-2)(2D+2)\qquad(\hbox{binding at }i=1,\ m\ge3),
\tag{NH}
\]
and \(\widetilde H\) is one number read at the chain's exit clock.  L600's
CLEARANCE FENCE (tier 0, load-bearing where cited) says a future-reading
flag is not determined by finite positional data in general; THEOREM A
says that on the designed chain the whole dependence collapses to
\(\widetilde H\).  The last designed anchor is the tail's: the \(V=27\)
witness (\(D=10\), \(m=3\), \(h=94\)) has designed rows
\((94,10,28),(105,10,28),(116,10,4)\) — the third has
\(Q=\widetilde H=4\) from \(H=D_3(x_{127})=6\), exactly the law.

### The tail bound, and exactly how far it falls short

> **LEMMA B (unconditional tail bound, candidate proof).**
> \(H\le3\log_2(x_e+1)\).

**Proof.**  \(x+1\) is multiplied by \(3/2\) at an odd step and does not
increase at an even step (\(x/2+1\le x+1\) for \(x\ge0\)), so
\(x_{e+j}+1\le(3/2)^j(x_e+1)\).  Since \(v_2(y+1)\le\log_2(y+1)\),
\[
3d(x_{e+j})-2j\le3\log_2(x_e+1)+3j\log_2\tfrac32-2j
=3\log_2(x_e+1)-(2-3\log_2\tfrac32)j,
\]
and \(3\log_2(3/2)=1.7548\ldots<2\), so the \(j\)-term is negative and the
maximum is attained at \(j=0\). \(\square\)

Along one designed block \(x+1\mapsto\) at most
\(\tfrac{3^D}{2^{D+1}}(x+1)+1\), so
\(\log_2(x_e+1)\le\log_2(x_h+1)+m(\gamma(D)+\tfrac13)\) with
\(\gamma(D)=D\log_23-D-1\).

**The exact shortfall.**  Per added block, (NH) gains \(2D+2\) of budget.
The cost side has two parts: the orbit grows, adding
\(3\gamma(D)=1.7549D-3\) to LEMMA B's bound, and — because a designed
chain of length \(m(D+1)\) pins \(x_h\) modulo \(2^{m(D+1)}\) — the root
itself needs about \(D+1\) more bits per block, adding a further
\(3(D+1)\).  Netting:
\[
\underbrace{2D+2}_{\hbox{gain}}\ \hbox{versus}\
\underbrace{3(D+1)+3\gamma(D)}_{\hbox{cost}}=3D\log_23=4.7549D .
\]
The cost exceeds the gain by a factor \(\to 4.7549/2=2.377\).  Hence:

> **PROPOSITION C (accounting; exact part + one heuristic input).**
> Lengthening the designed chain cannot make (NH) hold via LEMMA B alone.
> For a root of size \(\log_2x_h\approx m(D+1)\), LEMMA B gives
> \(H\lesssim3mD\log_23=4.755mD\) against a budget
> \(5D+(m-2)(2D+2)\approx2mD\), short by the factor above at every \(m\)
> and every \(D\ge2\).

The gain \(2D+2\), the orbit-growth cost \(3\gamma(D)\) and LEMMA B are
exact.  The **root-size input is heuristic**: a chain of length
\(m(D+1)\) pins \(x_h\) modulo \(2^{m(D+1)}\) (the parity word of the
first \(W\) shortcut steps pins \(x\) modulo \(2^W\) uniquely), and the
least element of that class is \(\approx2^W\) generically but need not
be.  Measured over \(D\in\{4,6,10\}\), \(m=2,\ldots,10\) — 27 words,
\(W\) from 10 to 110 — the least realizer's bitlength is \(W-\delta\)
with \(\delta\in[0,9]\) and no growth of \(\delta\) with \(W\) (ratio
\(\hbox{bits}/W\in[0.786,1.000]\), the small ratios occurring only at
small \(W\)).  So the heuristic input is \(\log_2x_h=m(D+1)-O(1)\), the
factor-\(2.377\) shortfall survives the correction, and the conclusion is
a well-supported heuristic obstruction rather than a theorem.  A root
family with \(\log_2x_h\ll m(D+1)\) would evade it; exhibiting one —
equivalently, a periodic-word class whose least element is a constant
*fraction* of its modulus — is a concrete open question this proposition
poses, and the measurement above is evidence against it.

So the obstruction is named exactly: **(NH) needs a bound on \(H\)
strictly better than "the tail's first run can be as deep as the value is
long".**  In practice the gap is enormous — the \(V=27\) witness has
\(H=6\) against LEMMA B's \(309\) — because a descending tail has shallow
early runs.  That is precisely the object the descent-tail potential
\(\Gamma=3\log_2(x+1)-2k\) of
[[spine_potential/L527_g1_tower_kill/routes/deficit_correlation_closure/_index|deficit_correlation_closure]]
is built to control, and it is where a proof of (NH) must come from; a
longer designed chain is not a substitute.

**Verification.**  `evidence/util/attenuation.py` (standard library,
exact integers) checks THEOREM A against the \(V=27\) witness (predicted
\((Q_0,Q_1,Q_2)=(28,28,4)\) and the pre-root anchor at clock 54 predicted
at \(N_1-2=28\), both matching the measured rows) and against 12 fresh
designed instances built by solving the parity word 2-adically for
\(D\in\{4,6,10\}\), \(m\in\{2,3,4,5\}\) — every designed anchor's depth,
exact clearance and pd flag matches the formula — plus LEMMA B on all
thirteen instances and the per-block margin tables behind PROPOSITION C.
Run `python3 evidence/util/attenuation.py`; every printed row must read
`OK` and the summary line `ALL (A)-(D) AGREE: True`.

**Fences.**  THEOREM A and LEMMA B are statements about the designed
chain and its tail.  They say nothing about which seeds realize the chain
at a clock past their own bitlength — the tape inequality is untouched,
and by PROPOSITION C the attenuation mechanism does not buy it.  No
uniform-in-\(V\) statement, no positive density, no divergence claim.

## The forced-tail certificate: the no-hijack event as one integer comparison

**Candidate proof awaiting adversarial audit; tier 0**, inheriting THEOREM
A's and the run calculus's own tier-0 standing (load-bearing, flagged per
rung).  The finite verifications are exact computational evidence, tier 0.
Nothing here is a divergence statement, a uniform witness theorem, or an H1
statement; the TENDING horn binds every H1-adjacent reading.

Write \(\Gamma_k=3\log_2(x_k+1)-2k\).

> **LEMMA Γ (descent potential, candidate proof).** \(\Gamma_{k+1}<\Gamma_k\)
> along every positive shortcut-\(T\) orbit.

**Proof.** At an odd step \(x_{k+1}+1=\tfrac32(x_k+1)\), so the increment is
\(3\log_2\tfrac32-2<0\), the strict sign being exactly \(3^3=27<32=2^5\). At an
even step \((x_{k+1}+1)/(x_k+1)=(x_k+2)/(2x_k+2)<1\) for \(x_k>0\), and the
clock contributes a further \(-2\). \(\square\)

LEMMA Γ re-proves LEMMA B in one line — \(d(y)\le\log_2(y+1)\) and every
discounted future logarithm is bounded by its clock-zero value — and it is the
tool the tail bound needs.

Let \(x_e\) be divisible by \(2^L\) (equivalently: the parity word at
\([e,e+L)\) is \(0^L\)), and put \(H=D_3(x_e)\).

> **LEMMA B-tail (exact forced-tail bound, candidate proof).**
> \[
> H\le\max\bigl(0,\ 3\log_2(x_e+2^L)-5L\bigr),
> \tag{BT}
> \]
> equivalently, for every integer \(K\ge0\), the exact integer certificate
> \((x_e+2^L)^3\le2^{K+5L}\) implies \(H\le K\).

**Proof.** The forced letters give \(x_{e+j}=x_e/2^{j}\) for \(j\le L\); for
\(j<L\) that value is even, so \(d(x_{e+j})=0\) and its score is \(-2j\le0\)
(the \(j=0\) score is exactly \(0\), which is the outer maximum). Past the tail,
with \(y=x_e/2^L\), every score is at most
\(D_3(y)-2L\le3\log_2(y+1)-2L=3\log_2(x_e+2^L)-5L\), by LEMMA B at \(y\) and
\(y+1=(x_e+2^L)/2^L\). \(\square\)

In fact the tail step is exact: for \(L\ge1\) with \(2^L\mid x_e\),
\(H=\max\bigl(0,\ D_3(x_e/2^L)-2L\bigr)\) — the \(j=0\) score is exactly
\(0\) and the post-tail scores' maximum is exactly \(D_3(y)-2L\) — and (BT)
is this identity followed by LEMMA B at \(y\).

The additive \(2^L\) is not cosmetic and cannot be replaced by \(1\): the naive
form \(H\le\max(0,3\log_2(x_e+1)-5L)\) — "the tail buys five per letter" — is
**false**, at \(x_e=2,L=1\), where \(D_3(2)=1\) while
\(3\log_2 3-5<0\) because \(27<32\). The even branch of the \(x+1\)
coordinate is \((x+2)/2\), not \((x+1)/2\); that is the whole correction, and
(BT) is tight at that instance.

An equivalent and more usable reading: with \(L=v_2(x_e)\) maximal and
\(y=x_e/2^L\) the odd part, \(x_e+2^L=2^L(y+1)\) exactly, so (BT)'s certificate
is **a ceiling on the odd part alone**,
\((y+1)^3\le2^{K+2L}\). In particular the maximal tail is always the best
choice, so no tail-length search is needed.

### THEOREM H (the certificate = LEMMA B-tail ∘ THEOREM A)

Fix \(D\ge2\), \(m\ge3\), \(L\ge0\). Suppose \(h\) is an anchor clock
(\(x_{h-1}\) even) and the parity word on \([h,h+m(D+1)+L)\) is
\((1^D0)^m0^L\); put \(e=h+m(D+1)\) and \(R_2=5D+(m-2)(2D+2)\). The word forces
\(d(x_h)=D\) exactly, so THEOREM A applies.

> **THEOREM H (two-anchor certificate, candidate proof).** If
> \[
> (x_e+2^L)^3\le2^{R_2+2+5L},
> \tag{HC2}
> \]
> then the designed anchors \(r_0=h\) and \(r_1=h+D+1\) are pd with
> \(Q_{r_0},Q_{r_1}\ge3D-2\); hence each is compliant at every threshold
> \(V\le3D-3\). If moreover \(h\ge\operatorname{bitlength}(n)\) they are
> post-tape, and if in addition every anchor before \(h\) is harmless at \(V\)
> (non-pd, or pd with clearance \(>V\)), then they lie in the leading compliant
> pd prefix and \(n\) is a weld witness at \(V\) with two post-tape compliant pd
> anchors.

**Proof.** (BT) with \(K=R_2+2\) gives \(H\le R_2+2\), so
\(\widetilde H=\max(0,H-2)\le R_2\). THEOREM A's pd criterion at index \(i\) is
\(\widetilde H\le5D+(m-1-i)(2D+2)\); at \(i=1\) the right side is exactly
\(R_2\) and at \(i=0\) it is larger. THEOREM A's clearance formula gives the
floor \(3D-2>V\). The last two hypotheses place the anchors past the seed
horizon and keep the compliant prefix open up to them. \(\square\)

If instead \((x_e+2^L)^3\le2^{7D+4+5L}\) then \(\widetilde H\le7D+2\), the
condition at the tight index \(i=m-2\), and all of \(r_0,\dots,r_{m-2}\) are pd
and compliant at every \(V\le3D-3\).

Two cautions, both exact. The threshold at \(i=1\) is **not** an all-anchor
threshold: for \(D=3,m=4,\widetilde H=29\), THEOREM A's thresholds are
\(39,31,23\), so anchors \(0,1\) are pd and anchor \(2\) is not. And individual
compliance is **not** membership in the compliant prefix: the earlier-history
hypothesis is required, not decorative.

### THEOREM H at the start clock

Since one designed block sends \(u=x+1=2^DM\) (\(M\) odd) to
\((3^DM+1)/2\le A_Du\) with \(A_D=(3^D+1)/2^{D+1}\), iterating gives
\(x_e+1\le A_D^m(x_h+1)\) exactly. Hence the integer condition
\[
\bigl((3^D+1)^m(x_h+1)+(2^L-1)2^{(D+1)m}\bigr)^3
\le2^{R_2+2+5L+3(D+1)m}
\tag{HC2-h}
\]
implies (HC2), and therefore implies THEOREM H's conclusion. Every hypothesis
of THEOREM H is then decided **at the chain's start clock \(h\)** — the same
clock as the anchor-boundary and post-tape hypotheses — which is the form a
supply argument can use, because a supply argument selects \(x_h\).

### PROPOSITION C-tail: the accounting, and exactly how far the certificate reaches

Per additional designed block, (HC2)'s budget gains \(2D+2\) while the value
cost is exactly \(3\log_2A_D=3(D\log_23-D-1)\), so the net gain per block is
\((2D+2)-3\log_2A_D\approx0.245D+5>0\): **(HC2) is monotone in \(m\)**. This is
the exact sign-flip of PROPOSITION C's dead chain-lengthening, whose \(2.377\)
shortfall was measured against LEMMA B rather than against (BT). At the
depth-forced minimum start value \(x_h=2^D-1\), (HC2) is therefore satisfiable
exactly when
\[
m\bigl((2D+2)-3\log_2A_D\bigr)+5L\ \ge\ 2D+2 .
\tag{FEAS}
\]

Minimising the pinned word length \(W=m(D+1)+L\) subject to (FEAS) gives the
word cost of a THEOREM-H witness at \(V=3D-3\). For every \(D\le10\) the
optimum is \(m=3,L=0\) and
\[
W=3(D+1)=V+6 .
\]
This meets THEOREM FC's placement law
\(\Delta(w)\ge3D(V)+3\ge V+6\) on
[[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/_index|weld_deficit_certificate]]
**exactly**, and the reason is an identity rather than a coincidence: FC's
\(D(V)=\min\{d:3d-2>V\}=\lfloor(V+5)/3\rfloor\) equals \(D\) at \(V=3D-3\), so
\(3D(V)+3\) is the same expression as \(m(D+1)\) at \(m=3\) — both count three
consecutive depth-\(D\) anchors with unit gaps. Since FC's figure is a
*necessary* placement floor and \(W\) is a *sufficient* word, the content is
that **THEOREM H's word cost is optimal against the known floor for every
\(V\le27\)**. Past \(D=10\) it exceeds the floor by the forced tail
\(\lceil(1.265D-13)/5\rceil\), and the slope rises from FC's \(1.0\) to a
measured \(1.076\) bits of pinned word per unit \(V\) — still below the
\(\approx1.5\) bits/\(V\) figure on
[[spine_potential/L527_g1_tower_kill/leads/whole_history_weld_escape/_index|whole_history_weld_escape]].

**What the certificate does not reach.** (HC2) forces the exit value's odd part
below \(2^{(R_2+2+2L)/3}\), whereas a witness whose chain sits at \(h\approx\beta\)
has an exit value larger than its own seed, because the chain's \(mD\) odd steps
each multiply \(x+1\) by \(3/2\). Measured on the filed frontier, (HC2) misses
by \(164,176,169\) and \(280\) bits at \(n_{24},n_{25},n_{26},n_{27}\)
respectively. Exhaustively over seeds \(1\le n\le4\times10^6\), **no** integer
satisfies all of THEOREM H's hypotheses with \(h\ge\beta\): among the \(9\,462\)
post-tape designed chains with \(m\ge3,L\ge1\) below \(1.2\times10^6\), (HC2)
fires on \(14\) and the earlier-history guard holds on \(20\), never both. So
THEOREM H's contribution is the reduction — the no-hijack half of the
pivot link becomes one integer comparison read at the chain's start clock — and
**not** a witness generator: its hypothesis set is inhabited (the exact firing
instance below, at \(V=1\), inside the settled range), but the instance was
found by search, not supplied by the certificate. In the generic cylinder model the residual
demand's raw expected count is \(2^{\beta-W}\) per pool of \(\beta\)-bit seeds
(the pinned word costs \(2^{-W}\)), multiplied by the unproved earlier-guard
survival fraction — a heuristic counting law only (L600 informs it, tier 0,
load-bearing where cited); any cover-and-exclude instrument aimed at this
non-emptiness is priced first by the cover-pricing kill test of the
approach-vetting page.

**Relation to THEOREM FC.** FC is a complete finite certificate language: it
displays every needed finite suffix record and clearance attainer and seals the
unseen suffix with a potential endpoint, and it is an iff. THEOREM H is neither
a replacement nor a second completeness theorem; it is a specialised analytic
compression on the designed-chain class that replaces FC's displayed seal with
one integer comparison on one value, and takes its clearances from THEOREM A's
exact recursion rather than from crossing bookkeeping. It remains only
sufficient, and it still requires an inhabited post-tape cylinder and the
earlier-history guard — which is where FC's \(V+6\) law and (FEAS) meet.

**Fences.** THEOREM H says nothing about which seeds realize the chain past
their own bitlength: the tape inequality is untouched, and the certificate
supplies no post-tape instance of its own — the one exhibited firing (below)
was found by search and sits at tape margin exactly zero, rigidly. No
uniform-in-\(V\) statement, no positive density, no divergence claim. C1-c on
[[spine_potential/L527_g1_tower_kill/leads/guarded_three_lift_system/_index|guarded_three_lift_system]]
remains open: (HC2) discharges only the future no-hijack test for the two
displayed anchors when it fires, and supplies neither a \(V\)-uniform source,
nor a representative satisfying (HC2), nor prior history.

**Verification.** `evidence/util/descent_tail.py` (standard library, exact
integers) checks LEMMA Γ on 60,000 consecutive orbit edges; LEMMA B in the
integer form \(2^{D_3(x)}\le(x+1)^3\) on \(1\le x\le20\,000\); (BT) and the
exact tail identity \(H=\max(0,D_3(x_e/2^L)-2L)\) on all
8,191 pairs \((x_e,L)\) with \(x_e\) even at most 8192 and \(1\le L\le v_2(x_e)\);
the \(x_e=2,L=1\) refutation of the naive five-per-letter form; the odd-part
rewrite on 12,285 cases; THEOREM A's depths, clearances and pd flags against 80
2-adically realized cylinders, with (HC2) and (HC2-h) fired and their
conclusions measured; (FEAS) against the certificate's actual firing table over
\(D\le40\), \(m\le9\), \(L\le24\); and the four filed witnesses' (HC2) misses.
Run `python3 evidence/util/descent_tail.py`; every printed row must read
`PASS` and the last line must read `OVERALL: PASS`.

### THEOREM H fires: the exact inhabitation witness

**Exact computational evidence, tier 0.** The instance survived a chain of
three independent verifications — exhibited and checked by exact integers,
independently reproduced in full (all twenty-six dossier checks, with every
dossier number matching), and re-verified at full depth by a third
independent implementation. Every number below is reconstructible from
\(n\) and the Setting's definitions alone by exact integer iteration; the
gating in-repo check is
[`evidence/witness_check.py`](evidence/witness_check.py) (exit 0; the
`--mutation word` and `--mutation guard` controls each exit 1), separate
from `evidence/main.py`'s certificate battery. The
surrounding statements — THEOREM A, LEMMA B-tail, THEOREM H, the accounting
— keep the standings declared in their own sections; nothing here restates
or upgrades them.

THEOREM H fires, with every hypothesis satisfied jointly, on
\[
n=1\,176\,298\,809=3\cdot392\,099\,603,\qquad
\operatorname{bitlength}(n)=31,
\]
at \(h=31\), \(D=2\), \(m=3\), \(L=14\), threshold \(V=1\). The boundary
predecessor \(x_{30}\) is even, the parity word on \([31,54)\) is exactly
\((1^20)^30^{14}\), and \(d(x_{31})=2\). The clock-\(31\) value is
\[
T^{31}(n)=212\,212\,219,
\]
the exit value is
\[
x_{40}=302\,153\,728=2^{15}\cdot9\,221,
\]
and (HC2) holds with three bits of exponent to spare: \(R_2=16\) and
\[
(x_{40}+2^{14})^3=27\,590\,178\,907\,378\,561\,662\,844\,928
<2^{85}\le2^{88}=2^{R_2+2+5L}.
\]
The seven pre-tape anchors are
\[
(r,d,Q)=(0,1,4),\ (2,2,6),\ (5,1,10),\ (7,4,2),\ (16,4,6),\
(23,4,4),\ (28,2,4),
\]
the third non-pd and the rest pd, every one harmless at \(V=1\). The
conclusion is observed exactly: the designed anchors
\[
(r,d,Q)=(31,2,4),\ (34,2,4)
\]
are pd with clearance exactly \(3D-2=4\), post-tape at
\(h=\operatorname{bitlength}(n)\), and both lie in the leading compliant pd
prefix
\[
(0,1,4),\ (2,2,6),\ (7,4,2),\ (16,4,6),\ (23,4,4),\ (28,2,4),\
(31,2,4),\ (34,2,4),
\]
terminated by the third designed anchor \((37,2,0)\), whose clearance is
THEOREM A's attenuated tail scalar. Exact replay gives convergence clock
\(127\). So \(n\) is a weld witness at \(V=1\) with two post-tape compliant
pd anchors, certified by THEOREM H rather than by direct frontier search:
the certificate's hypotheses are satisfiable by a real integer, and the
inhabitation question left open by the reduction is settled.

Three exact readings, none of them uniform.

- **The tape margin is \(0\), and rigidly so.** \(3\mid n\), so
  \(2^kn\equiv0\pmod3\) for every \(k\ge0\) and the odd inverse
  \((2x-1)/3\) exists nowhere above \(n\): the reverse tree over \(n\) is
  the bare doubling ray \(\{2^kn\}\), along which
  \(h-\operatorname{bitlength}\) is invariant — each doubling adds one
  clock and one bit. This instance cannot be deepened into positive
  margin; a positive-margin firing is a different integer.
- **The guard binds, not (HC2).** The certificate's ceiling here is
  \(V\le3D-3=3\), and the designed clearances \(Q=4\) would comply at
  \(V=3\); what stops the instance at \(V=1\) is the earlier-history
  guard's binding pre-tape row \((7,4,2)\), whose clearance fails
  \(Q>V\) at every \(V\ge2\).
- **\(V=1\) is inside the settled range \(V\le27\).** The witness settles
  this lead's inhabitation question — THEOREM H's hypothesis set is
  non-empty over the integers — and nothing else: no new threshold, no
  uniform statement, no supply statement.

The census facts above are unchanged by the witness and keep their scopes:
(HC2) misses the filed frontier witnesses \(n_{24},\ldots,n_{27}\) by
\(164\)–\(280\) bits, and no integer \(n\le4\times10^6\) satisfies all of
THEOREM H's hypotheses with \(h\ge\beta\) — the certificate remains a
reduction, not a witness generator. Likewise the \(W=V+6\) agreement
between the certificate's minimal firing word and THEOREM FC's placement
floor is an identity — FC's \(D(V)\) equals \(D\) exactly at \(V=3D-3\) —
not two instruments agreeing, and it carries no independent information;
what stands is that THEOREM H's word cost is optimal against FC's known
necessary floor for every \(V\le27\), exceeding it beyond only by the
forced tail \(\lceil(1.265D-13)/5\rceil\), at measured slope \(1.0762\)
out to \(V=117\).

## Exact finite frontier

Exact shortcut-\(T\) iteration gives
\[
n_{24}=30\,877\,535\,909\,344\,329,\qquad
\operatorname{bitlength}(n_{24})=55,
\]
with post-tape compliant pd anchors
\[
(r,d,Q)=(56,9,25),\ (66,9,25)
\]
at threshold \(V=24\).  At clock \(56\),
\[
T^{56}(n_{24})=15\,629\,112\,661\,806\,311\,935,
\]
and the next thirty parity letters are \((1^9 0)^3\).

A second exact rooted witness is
\[
n_{25}=1\,023\,186\,548\,584\,017\,913,\qquad
\operatorname{bitlength}(n_{25})=60,
\]
with post-tape compliant pd anchors
\[
(r,d,Q)=(60,10,28),\ (71,10,28)
\]
at threshold \(V=25\).  Its clock-\(60\) value is
\[
T^{60}(n_{25})=873\,957\,452\,025\,164\,307\,455,
\]
and the next thirty-three parity letters are \((1^{10}0)^3\).

The same \(n_{25}\) does **not** settle \(V=26\): the earlier pd anchor
\[
(r,d,Q)=(33,25,26)
\]
is not compliant because the inequality is strict, and it terminates the
compliant prefix before the two designed anchors.  This is a failure of this
seed only, not a nonexistence statement at \(V=26\).

A third exact rooted witness settles \(V=26\):
\[
n_{26}=116\,243\,230\,214\,582\,271,\qquad
\operatorname{bitlength}(n_{26})=57,
\]
with post-tape compliant pd anchors
\[
(r,d,Q)=(57,11,31),\ (69,11,31)
\]
at threshold \(V=26\).  Its full compliant prefix there is
\((0,12,27),(33,23,31),(57,11,31),(69,11,31)\), terminated by the next pd
anchor \((81,11,11)\).  Its clock-\(57\) value is
\[
T^{57}(n_{26})=264\,771\,886\,571\,034\,404\,863,
\]
and the next thirty-six parity letters are \((1^{11}0)^3\).

The witness \(n_{26}\) alone carries two post-tape compliant pd anchors
at every integer threshold \(1\le V\le26\); \(n_{25}\) is an independent
second instance for \(V\le25\), and \(n_{24}\) a third for \(V\le24\).
The same integer does **not** settle \(V=27\) or \(V=28\): its own seed
anchor \((0,12,27)\) has clearance exactly \(27\), so strictness
terminates the prefix at once.  Again a failure of one seed, not a
nonexistence statement.  A fourth exact rooted witness settles \(V=27\):
\[
n_{27}=14\,083\,839\,511\,624\,275\,732\,040\,723\,641,\qquad
\operatorname{bitlength}(n_{27})=94.
\]
Its complete leading compliant pd-anchor prefix at threshold \(27\) is
\[
(r,d,Q)=(54,39,28),\ (94,10,28),\ (105,10,28),
\]
so the latter two anchors are post-tape with strict clearance \(28>27\).
The next pd anchor \((116,10,4)\) terminates the compliant prefix.
These are actual pd anchors with checked strict clearances; no
pd-free/vacuous convention is used.  The rooted construction has reverse
depth \(94\) with \(65\) odd reverse edges, root
\[
T^{94}(n_{27})=7\,324\,585\,146\,089\,280\,581\,463\,179\,893\,759
=4\,788\,427\,775+2^{33}\cdot852\,693\,937\,030\,769\,952\,277,
\]
and the next thirty-three parity letters are \((1^{10}0)^3\).  Exact
replay gives convergence clock \(742\).

At threshold \(28\), this seed's first pd anchor \((54,39,28)\) fails
the strict condition \(Q>V\) by equality, so its compliant prefix at
\(V=28\) is empty — a blocker for this seed only, not a nonexistence
claim.  The witness \(n_{27}\) alone settles every threshold
\(1\le V\le27\): its exact sweep has \(k(V)\ge2\) for all
\(1\le V\le27\) (\(k=4\) for \(V\le3\), \(k=2\) for
\(4\le V\le27\)).  Thus the exact finite frontier recorded here is
settled through \(V\le27\), and the first unsettled threshold is
\(V=28\).

The evidence checker iterates every witness seed to \(1\), uses the exact terminal
value \(D_3(1)=3\), propagates
\[
D_3(x)=\max\{3v_2(x+1),D_3(Tx)-2\},                 \tag{1}
\]
and reconstructs every anchor, pd flag, clearance, and strict tape
inequality.  The discovery beams are not part of the warrant.

## K-path: the exact rooted-path implication

Fix \(V\ge1\), an exact positive root \(a\), and a forward path
\[
n=x_0,\ x_1,\ldots,x_h=a,\qquad x_{j+1}=T(x_j).
\]
Call it a **qualified rooted package** when all of the following hold.

1. In the full future of \(a\), two anchors at offsets \(u_1<u_2\) are pd
   and have clearance \(>V\); every earlier pd anchor in that future, up to
   \(u_2\), also has clearance \(>V\).
2. If \(u_1=0\), the boundary predecessor \(x_{h-1}\) is even, so the root
   remains an anchor after the path is prepended.
3. Every anchor whose clock is strictly below \(h\), including the seed
   when it is odd, is certified either non-pd or of clearance \(>V\).

> **THEOREM K-path (candidate proof).** If a qualified rooted package
> satisfies \(n<2^h\), then \(n\) has at least two post-tape compliant pd
> anchors at threshold \(V\).

**Proof.**  Equation (1) shows that \(D_3\) at a fixed point depends only on
its future.  Prepending a finite path therefore changes neither \(D_3\), pd
status, nor clearance at a fixed point of the root's future.  The only
possible change in anchor status is at offset \(0\), and condition 2 excludes
it.  Conditions 1 and 3 say that every pd anchor through the second target is
compliant, so both targets lie in the leading compliant prefix.  Their clocks
in the seed orbit are \(h+u_1\) and \(h+u_2\).  Since \(n<2^h\),
\(\operatorname{bitlength}(n)\le h\), and both clocks are post-tape.
\(\square\)

The two exact frontier witnesses are K-path instances with
\[
(h,u_1,u_2)=(56,0,10)\quad\hbox{and}\quad(60,0,11),
\]
respectively; their boundary predecessor is even in both cases.

## The two-register guarded undercount

The backward search needed by K-path can be pruned without ever accepting an
unsafe anchor.  Suppose a current point \(x\) carries a lower register
\(\lambda_x\le D_3(x)\).  For odd \(x\), with \(d=d(x)\), also carry an exit
register
\[
\epsilon_x\le D_3(T^d x).
\]
For a reverse edge \(T(p)=x\), equation (1) gives the sound lower updates
\[
\lambda_p=
\begin{cases}
\max(0,\lambda_x-2),&p=2x,\\
\max(3v_2(p+1),\lambda_x-2),&p=(2x-1)/3.
\end{cases}                                                   \tag{2}
\]
Clipping either right side at a finite cap preserves the lower-bound
inequality, but not equality.

For an odd inverse \(p=(2x-1)/3\), the exit register is inherited when
\(x\) is odd, because \(p\) extends the same odd run.  When \(x\) is even,
\(p\) begins a depth-one run with exit \(x\), so take
\(\epsilon_p=\lambda_x\).  When an even inverse \(p=2x\) is selected and
\(x\) is odd, \(x\) has just become an anchor.  Retain the edge only if
\[
\lambda_x>3d(x)\qquad\hbox{or}\qquad\epsilon_x>V.              \tag{3}
\]
The first alternative proves \(x\) non-pd; the second proves its clearance
strictly greater than \(V\).  Apply the same test at an odd terminal seed.

> **Two-register guard lemma (candidate proof).** If the root registers are
> genuine lower bounds, every path retained by (2)--(3) satisfies K-path
> condition 3.

**Proof.**  Induction on reverse depth proves both register inequalities from
(1).  An anchor is encountered exactly when an even inverse is prepended to
an odd current point, except for an odd terminal seed, which is checked
separately.  At every such event, one of the two alternatives in (3)
certifies precisely the disjunction in K-path condition 3.  Discarding an
ambiguous edge can lose valid paths but cannot create an invalid retained
path. \(\square\)

The exit register is necessary.  The terminating anchors \(29\) and \(61\)
both have
\[
d=1,\qquad D_3=3,
\]
but their exit clearances are \(2\) and \(5\), respectively.  At threshold
\(2\), the first fails and the second passes.  A state retaining only depth
and the lower \(D_3\) register cannot distinguish them.

This lemma governs the pruned beam instrument only.  The frontier
certificates and the exhaustive \(V=26\) probe both propagate the exact
\(D_3\) recursion, so nothing on this page rests on the undercount.

## K-count: the exact count-to-tape implication

Fix a root \(a\) and let \(\mathcal A_h\) be any collection of distinct
length-\(h\) reverse paths which satisfy the qualified-package conditions
apart from the tape inequality \(n<2^h\).  For a path word \(w\), let \(o(w)\)
be its number of odd forward edges and put
\[
L=\lfloor\log_3 a\rfloor,
\]
computed by the exact inequalities \(3^L\le a<3^{L+1}\).

Affine induction at the \(+1\) sign-site gives
\[
2^h a=3^{o(w)}n_w+C_w,\qquad C_w\ge0,                         \tag{4}
\]
where \(C_0=0\), an even step leaves the carry unchanged, and an odd step at
clock \(j\) sends \(C\) to \(3C+2^j\).  In particular \(C_w>0\) once an odd
edge occurs.

> **THEOREM K-count (candidate proof).** If
> \[
> |\mathcal A_h|>\sum_{j=0}^{L}\binom hj,                     \tag{5}
> \]
> then some leaf of \(\mathcal A_h\) is a K-path witness.

**Proof.**  A parity word determines at most one reverse leaf into the fixed
root: equation (4) determines \(n_w\) uniquely.  Hence at most
\(\sum_{j=0}^{L}\binom hj\) retained paths have \(o(w)\le L\).  Under (5)
some path has \(o(w)\ge L+1\), so \(3^{o(w)}>a\).  From (4),
\[
3^{o(w)}n_w=2^h a-C_w<2^h a,
\]
and therefore \(n_w<2^h\).  K-path applies. \(\square\)

For \(n_{24}\), \((h,o,L)=(56,41,40)\); for \(n_{25}\),
\((h,o,L)=(60,44,43)\).  Each concrete path sits exactly one odd edge past
the count-to-size boundary.

A lower bound \(c\rho^h\) with fixed \(c>0\), \(\rho>1\), and a stated
starting depth would eventually imply (5), because its right side is a
degree-\(L\) polynomial in \(h\).  The finite conclusion still requires an
explicit \(h\) at which the exact integer inequality is checked; the slogan
"\(\rho>1\)" alone is not a certificate.

## Shielded pre-history supply: the frontier is search-bound, not supply-bound

**Exact computational evidence, tier 0**, for the word counts and the
scaling table; **candidate proof awaiting adversarial audit, tier 0** for
the shielding lemma; **heuristic (supply/demand accounting), tier 0** for
the existence prediction.  No divergence statement, no uniform witness
theorem, no H1 statement; the TENDING horn binds every H1-adjacent
reading.

> **LEMMA S1 (shielding, candidate proof).**  Let a run of depth
> \(\Delta\) sit at clock \(s\) and be pd, so \(N=D_3(x_s)=3\Delta\).
> Then for every earlier clock \(s-t\), the inherited clearance satisfies
> \(D_3(x_{s-t})\ge3\Delta-2t\), and an anchor of depth \(\delta\) at
> clock \(s-t\) is **harmless at threshold \(V\)** (i.e.
> \(Q>\min(5\delta,V)\), the calculus's harmlessness criterion) as soon
> as \(3\Delta-2t>\min(5\delta,V)\).

**Proof.**  \(D_3(x_j)=\max(3d(x_j),D_3(x_{j+1})-2)\ge D_3(x_{j+1})-2\),
so induction backward from \(s\) gives \(D_3(x_{s-t})\ge3\Delta-2t\).  An
anchor's clearance is \(D_3\) at its own even exit, which lies at a clock
\(\le s\), so the same bound applies to it; the criterion is then the
calculus's. \(\square\)

So one deep run buys a **shielded window** of roughly
\(t<\tfrac32\Delta\) clocks in which anchors are harmless *without being
compliant* — they are non-pd, which the guard accepts on its first
alternative.  This is exactly the \(V=27\) witness's structure: a
depth-39 run at clock 54, gap 1 before the root at clock 94,
\(3\cdot39=117\) of clearance covering all 54 earlier clocks.

### The supply count

Define, for a shielding depth \(\Delta\), a window length \(r\) and a
threshold \(V\),
\[
\mathcal N(r,\Delta,V)=\#\{w\in\{0,1\}^r:\ w_{r-1}=0,\ \hbox{every anchor
of }w\hbox{ is harmless at }V,\ \hbox{given }D_3=3\Delta\hbox{ at clock }
r\}.
\]
`evidence/util/shield_entropy.py` computes \(\mathcal N\) exactly by a
backward dynamic program over the calculus (state: the inherited
\(D_3\), and while inside a run its exit clearance and depth so far),
keyed additionally by the number of odd letters.

Measured at \(V=27\) (exact integers, no sampling):

| \(\Delta\) | \(r=30\) | \(r=40\) | \(r=54\) | \(r=80\) |
|---:|---:|---:|---:|---:|
| 10 | \(2^{16.1}\) | \(2^{19.2}\) | \(2^{24.3}\) | \(2^{33.8}\) |
| 20 | \(2^{26.2}\) | \(2^{29.5}\) | \(2^{37.9}\) | \(2^{51.6}\) |
| 30 | \(2^{29.0}\) | \(2^{38.8}\) | \(2^{44.0}\) | \(2^{59.6}\) |
| 39 | \(2^{29.0}\) | \(2^{39.0}\) | \(2^{52.7}\) | \(2^{64.7}\) |
| 50 | \(2^{29.0}\) | \(2^{39.0}\) | \(2^{53.0}\) | \(2^{72.2}\) |

The saturated entries are the point: with \(r\le\tfrac32\Delta\) the
count is \(2^{r-1}\) exactly — **every** word is legal
(\(\Delta=50,r=54\): \(9007199254740992=2^{53}\)).  At the witness's own
parameters (\(\Delta=39,r=54\)) the count is \(2^{52.7}\), i.e. \(93\%\)
of all \(2^{53}\) words.  Supply per clock is \(0.90\)–\(0.98\) in the
useful regime, not a small entropy.

### Supply against demand

The construction has one 2-adic demand: \(x_h\) must realize the designed
chain \((1^D0)^m\), which pins \(W=m(D+1)\) bits, plus \(L\) more if a
descent tail is used to control \(H\) (the attenuation section above).
Each legal pre-history word instead pins \(x_h\) *3-adically*, modulo
\(3^a\) with \(a=\Delta+o\), and K-count's criterion \(x_h\le3^a\) leaves
about one candidate per word.  So the expected number of witnesses at
parameters \((r,\Delta,D,m)\) is
\(\mathcal N(r,\Delta,V)\cdot2^{-(W+L)}\).

At the \(V=27\) parameters: \(2^{52.7}\cdot2^{-33}=2^{19.7}\approx
8\times10^5\) expected witnesses at \(h=94\) — and one exists.  At
\(D=11\) (which by the calculus settles **every** \(V\le30\), since
\(Q=3D-2=31\)) with \(W=36\): the accounting is marginal at \(r=38\) and
comfortable at \(r=60,\Delta=40,h\approx101\), where it predicts
\(2^{0.95\cdot60-36}=2^{21}\) witnesses.

**Scaling.**  \(W\approx V+6\), so demand is linear in \(V\); the
shielded window needs \(r\gtrsim1.05(V+6)\) and
\(\Delta\gtrsim0.7(V+6)\), giving \(h\approx1.75(V+6)\).  Against the
witness seeds of `evidence/certificates.json`:

| \(V\) | 1 | 13 | 19 | 22 | 24 | 25 | 26 | 27 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| seed bitlength | 23 | 28 | 36 | 55 | 55 | 60 | 57 | 94 |
| bitlength\(/(V+6)\) | 3.29 | 1.47 | 1.44 | 1.96 | 1.83 | 1.94 | 1.78 | 2.85 |

The ratio is bounded in \([1.4,3.3]\) across the whole settled range:
**witness size is linear in \(V\)**, at roughly \(2V\) bits, exactly as
the accounting predicts.

### What this says about the frontier

The recorded supply picture for *random* seeds is
\(P(Q>V)\approx2^{-0.68V}\) with a soft critical
\(V^\ast\approx13\!-\!14\).  That is a statement about sampling, and the
rooted construction is not sampling: its cost is linear in \(V\), and the
shielded window's word supply exceeds the 2-adic demand by tens of bits.
So the frontier's crawl past \(V=27\) is **not** a supply barrier.  The
beam evidence agrees: at \(D=11\) and \(D=12\) every envelope has
compliant designed rows, and the only failing quantity is the guard-legal
tape gap, whose best recorded value is a \(+2\)-bit deficit at \(D=12\) —
a near miss, not a wall.

The obstruction is the *search*, priced exactly as follows.  The parity
word of the first \(k\) shortcut steps determines \(n\) modulo \(2^k\),
one bit per letter.  So the tape condition \(n<2^h\) says: **\(n\) is
determined by the first \(h\) letters alone**, i.e. by the pre-history
and the shielding run.  Once those are chosen, \(n\) is the unique
residue below \(2^h\), and the word at clocks \(h,\ldots,h+W-1\) is
*forced* — there is no freedom left to make it the designed chain.
Matching it is a \(2^{-W}\) coincidence per candidate, so a construction
that enumerates shielded \((\hbox{pre-history},\hbox{shield})\) prefixes
and tests the forced continuation needs about
\(2^{W}=2^{3(D+1)}\approx2^{V+6}\) candidates — \(2^{33}\) at \(V=27\),
\(2^{36}\) at \(D=11\).  Exponential in \(V\), and the same count arrives
from the supply side: expected yield \(\mathcal N\cdot2^{-W}\ge1\) is
exactly the statement that \(\mathcal N\) has to reach \(2^W\).

**What this does and does not say about the beam.**  The \(V=27\) witness
was found by a beam of width \(4\times10^4\) — nine orders of magnitude
below \(2^{33}\).  So the beam's size-guided pruning is *enormously*
better than blind enumeration, and nothing here says it is the wrong
instrument.  \(D=11\) raises the demand by a factor \(8\) only, which
makes the observed \(+5\)-bit floor the interesting datum: it is repeated
across all nine seeds at that width and depth, and the \(+2\) at
\(D=12\) shows the deficit is not monotone in \(D\).  A beam that grows
reverse paths and prunes by size must *discover* the shielding run — a
stretch of \(\Delta\approx40\) consecutive odd inverses, a class of
3-adic density \(3^{-40}\) — before that run's clearance can pay for
anything, so a beam not seeded with the shield spends its width on states
that cannot pay; a beam that starts from it does not.

**Verification.**  `evidence/util/shield_entropy.py` — standard library,
exact integer counts, no sampling — prints the supply table, the demand
column, and the witness calibration row (\(\Delta=39,r=54,V=27\):
\(7407597695649225\) words \(=2^{52.7}\), supply/clock 0.976, and
\(817794281061328\) words at the witness's own odd-count \(o=26\)).
`evidence/util/validate_shield_dp.py` validates the dynamic program two
independent ways: against brute-force evaluation of every word
(\(\Delta\in\{6,10,15,20\}\), \(r=2..14\)) and against 128 exact integer
orbits built by 2-adic word-solving, whose pd/compliance is read off the
\(D_3\) field from the definitions — it must print `OVERALL: PASS`.

**Fences.**  LEMMA S1 is a one-line consequence of the calculus and is a
candidate proof.  The counts are exact.  The **existence prediction is a
heuristic accounting**: it assumes the 3-adic class of a pre-history word
and the 2-adic class of the designed chain are equidistributed against
each other, which is standard practice for such counting but is not
proved here, and it is exactly the assumption K-count's "the growth is
not free" caution warns about.  Nothing here proves a witness exists at
any \(V\ge28\); it predicts one and gives the construction to test the
prediction.

## Two exact closure obstructions

### One ternary digit is lost

A residue class modulo \(2^R3^k\) does not determine the class modulo
\(3^k\) of its odd inverse.  Let
\[
x_0=2,\qquad x_1=x_0+2^R3^k.
\]
The successors have the same class modulo \(2^R3^k\), while both odd
predecessors exist and differ by
\[
\frac{2x_1-1}{3}-\frac{2x_0-1}{3}
=2^{R+1}3^{k-1},
\]
which is nonzero modulo \(3^k\).  Thus a deterministic adjacency matrix on
classes modulo \(3^k\) counts branches whose next ternary digits may be
incompatible.

The classical Krasikov--Lagarias difference system handles this digit loss
by retaining a minimum over the three lifts modulo \(3^{k+1}\): Proposition
2.1, equations (2.3)--(2.6), in
`math/library/collatz/analytic/krasikov_lagarias_2003_bounds_difference_inequalities.pdf`.
Their Theorem 2.2 turns a feasible linear-program solution into an
exponential lower bound only after the advanced terms are eliminated.  A
guarded adaptation must re-derive difference inequalities carrying both
registers (2)--(3), retain the three-lift minima, and justify the analogous
elimination before any Perron or linear-program datum counts admissible
paths.

### Saturation is one-sided

At cap \(3\), the terminating points \(x=1\) and \(x=9\) have exact
\(D_3\)-values \(3\) and \(5\), so both clip to \(3\).  Their even
predecessors \(2\) and \(18\) have \(D_3\)-values \(1\) and \(3\).
Consequently a clipped \(D_3\) value has no exact predecessor transition.
Formula (2) remains valid only as a lower-bound update.  Any growth
certificate must count the deliberately pruned lower-bound tree, not a
falsely exact finite quotient.

These obstructions do not show that a guarded Krasikov--Lagarias construction
is impossible.  They identify the obligations omitted by a simple finite
Perron matrix.

## Bounded \(V=26\) probe

The exact root used by \(n_{25}\),
\[
a=873\,957\,452\,025\,164\,307\,455,
\]
still has the two root-future compliant pd anchors
\((0,10,28)\) and \((11,10,28)\) at threshold \(26\).  An exact reverse
enumeration retained every predecessor path into this fixed root for which all
newly created anchors were either non-pd or had clearance \(>26\).  It found no
size-qualified terminal seed through reverse depth \(1900\); the layer at
depth \(1900\) contained \(33\,148\) retained values.  This is exhaustive only
for this one root and these depths.  It is not a census over other lifts of
the designed cylinder.  By the freeze theorem below, this dryness is not a
limit of the depth reached: the retained tree at this root enters the
absorbing regime at depth \(68\), so no greater depth can produce a
qualified terminal here.

Two equal-depth \((1^{10}0)^3\) beams, each capped at \(40\,000\) retained
states per layer, were also dry:

- the \(30\%\) smallest / \(30\%\) hash-diverse exact-good selection completed
  116 layers;
- the \(50\%\) smallest / \(10\%\) hash-diverse exact-good selection completed
  110 layers.

Both beam statements are non-exhaustive computational evidence: their pruning
can discard a cylinder whose least representative is bad but a higher
representative is good.  A non-null witness would have been replayed exactly,
but a dry beam proves no nonexistence.  The dry beams and the frozen exact
probe are statements about this one root and these pruning rules; the exact
witnesses \(n_{26}\) and \(n_{27}\) above settle \(V=26\) and \(V=27\) by
construction, so the finite frontier is \(V\le27\), with \(V=28\)
unresolved.

The long probes are reproducible from this lead's `evidence/util/`:

```sh
timeout 600 python3 evidence/util/reverse_root_probe.py \
  --root 873957452025164307455 --V 26 --max-depth 1900 \
  --print-every 100 --output evidence/output/reverse_v26_h1900.json

timeout 600 python3 evidence/util/exact_good_beam.py \
  --V 26 --design equal --max-depth 116 --beam 40000 \
  --good-small-pct 30 --good-hash-pct 30 --hash-seed 0 \
  --output evidence/output/beam_v26_default.json

timeout 600 python3 evidence/util/exact_good_beam.py \
  --V 26 --design equal --max-depth 110 --beam 40000 \
  --good-small-pct 50 --good-hash-pct 10 --hash-seed 0 \
  --output evidence/output/beam_v26_small.json
```

## Repaired beam floor and the exact V=28 boundary

**Computational evidence; tier 0.**

For a reverse depth \(h\), the beam's tape-crossing decision uses the
lawful floor
\[
F_h=\min\{\operatorname{bitlength}(x_0)-h:
          \texttt{cp\_count\_after\_root}\geq2\}.
\tag{D4}
\]
The minimum over *all* retained states is only a search diagnostic: it
mixes states that do not carry the required compliant prefix and
therefore cannot support a width-versus-floor decision.  A mutation
fixture makes the distinction exact at \(h=10\): the mixed minimum is
\(-2\), created solely by a guard-illegal state, while (D4) is \(+2\).
The evidence driver also recomputes (D4) on all 28 pinned beam records.

The exact V=27 certificate leaves \(V=28\) as the first unsettled
threshold.  At \(V=28\), fifteen heuristic beams completed their
requested envelopes without finding a witness:

- nine depth-140, width-40000, equal-\(D=11\) runs, each with final and
  minimum lawful floor \(5\);
- four depth-120, width-40000, equal-\(D=12\) runs, with lawful floors
  \(7,10,2,10\);
- two depth-140, width-40000, minimal-design runs, each with lawful floor
  \(23\).

Two wider runs are fixed checkpoints only: equal-\(D=11\), width 240000,
through depth \(47\) with lawful floor \(11\); and equal-\(D=12\), width
160000, through depth \(42\) with lawful floor \(16\).  They are not
completed envelopes.  Beam pruning is heuristic.  Therefore these dry
records prove neither nonexistence at \(V=28\) nor any structural
width-versus-floor bound.

The exact fixed-orbit calibration on \(n_{24},n_{25},n_{26},n_{27}\)
checks the integer clearance and depth ceilings independently of the beam
search.  It does not turn those ceilings into a word-side exclusion and
performs no search beyond the settled frontier.

The evidence driver invokes `evidence/util/test_repaired_floor.py` on the
mutation fixture and all 28 pinned beam records
(`evidence/assets/beam_records/`, bytes checked against the manifest),
`evidence/util/compile_v28_boundary.py` for the fifteen completed
envelopes, the two checkpoints, the strict V=28 blocker and the
no-nonexistence scope, and `evidence/util/free_zone_calibration.py` for
the four exact fixed-orbit cases.  The beam JSON files are immutable
search inputs, not evidence by their presence: the driver revalidates
their row indices, parameters, lawful floor statistic, completion status,
and witness field on every invocation.

## Uniformity pin

Let \(\mathcal A_{V,h}\) be the set of reverse paths retained by a sound guard at
threshold \(V\). Threshold monotonicity runs only as
\[
\mathcal A_{V+1,h}\subseteq\mathcal A_{V,h},
\]
so a lower bound at one threshold gives no lower bound at the next.

The K-count inequality (5) needs \(|\mathcal A_{V,h}|\) to grow. The growth is not
free, and it is not merely unproved: for the exact guarded reverse tree it is
governed by a single quantity, and that quantity can vanish irrecoverably.

Write \(E_h\) and \(O_h\) for the numbers of even and odd retained values at reverse
depth \(h\), and \(A_h\) for the number of retained odd values at depth \(h\) whose
anchor guard passes.

> **Width identity (candidate proof).**
> \[
> E_{h+1}=E_h+A_h,\qquad
> O_{h+1}=\#\{x\in\text{layer}_h:\ x\equiv2\ (\mathrm{mod}\ 3)\}.
> \]

**Proof.** The only reverse edges are \(p=2x\), always available and always even, and
\(p=(2x-1)/3\), available exactly when \(x\equiv2\pmod 3\) and always odd. The edge
\(p=2x\) is guard-tested exactly when \(x\) is odd, because that is exactly when
prepending it makes \(x\) an anchor, and it is retained iff the test passes. Hence the
retained even values at depth \(h+1\) are \(\{2x:x\ \text{even}\}\) together with
\(\{2x:x\ \text{odd and passing}\}\), of sizes \(E_h\) and \(A_h\); the map
\(x\mapsto2x\) is injective, so the families are disjoint and counted exactly. The
retained odd values are the odd inverses, one per \(x\equiv2\pmod3\), and
\(x\mapsto(2x-1)/3\) is injective. \(\square\)

So exponential growth of the retained tree is equivalent to a sustained positive pass
density \(A_h/O_h\) at anchor-creating edges. This is where the difficulty of the weld
demand concentrates, and it is the statement a uniform theorem must supply.

The density can collapse, and the collapse cannot be undone.

> **Freeze theorem (candidate proof).** Suppose at depth \(m_0\) every retained even
> value has \(D_3=0\) and every retained odd value is pd with clearance \(0\). Then for
> every \(h\ge m_0\):
> 1. every retained odd value at depth \(h\) is pd with clearance \(0\), so \(A_h=0\);
> 2. \(E_{h+1}=E_h\);
> 3. \(W_h\le W_{m_0}+(h-m_0)E_{m_0}\) — at most linear growth;
> 4. consequently no bound \(W_h\ge c\rho^h\) with \(\rho>1\) holds beyond \(m_0\).

**Proof.** Induction on \(h\). *Even values.* For even \(x\) with \(D_3(x)=0\),
\(2x+1\) is odd, so
\(D_3(2x)=\max(3v_2(2x+1),D_3(x)-2)=\max(0,-2)=0\): doubling preserves the hypothesis,
and by item 1 no other even value is created, which is item 2. *Odd values.* Let
\(q=(2x-1)/3\) be a retained odd inverse. If \(x\) is even then \(v_2(q+1)=1\) and
\(D_3(q)=\max(3,D_3(x)-2)=3=3d(q)\). If \(x\) is odd then \(T(q)=x\) forces
\(v_2(x+1)=v_2(q+1)-1\), so \(d(q)=d(x)+1\) and
\(D_3(q)=\max(3d(x)+3,D_3(x)-2)=3d(q)\). Either way \(q\) is pd, so the non-pd
alternative of the guard is unavailable. The clearance of \(q\) is \(D_3\) at the first
even value of its run, which lies at depth \(<h\) and carries \(D_3=0\) by hypothesis,
so the clearance is \(0\le V\) and the compliance alternative is unavailable too.
Hence every anchor-creating edge is rejected, which is item 1; item 3 follows from item
2 with \(O_{h+1}\le W_h\), and item 4 from item 3. \(\square\)

The mechanism is dissipation. The \(D_3\) field on the retained tree decays by \(2\)
per doubling and is floored at \(0\); the only channel that can inject fresh \(D_3\)
mass into the even class is an anchor-creating edge, and the guard blocks that edge
unless mass is already present. Once the mass is spent the tree cannot buy more, so
the frozen regime is absorbing.

The absorbing regime is reached in practice, at the exact root the designed
\((1^{10}0)^3\) package supplies at threshold \(26\),
\[
a=873\,957\,452\,025\,164\,307\,455,\qquad V=26 .
\]
Exact enumeration finds the three hypotheses first holding at depth \(68\); they never
break through the checked range; the retained even count is frozen at \(22\,079\); the
pass count \(A_h\) is \(0\) at every layer from depth \(58\) on; every retained odd
value is pd with clearance exactly \(0\), against the \(>26\) compliance needs. The
width stays in \([33\,079,\,33\,220]\) through the checked depth \(120\).

Consequently, with \(L=\lfloor\log_3a\rfloor=43\), the K-count threshold
\(\sum_{j\le L}\binom hj\) has \(21\), \(30\), \(53\) and \(89\) decimal digits at
depths \(68\), \(100\), \(300\) and \(1900\), against a retained width of order
\(3\times10^4\) at every one of them.  The threshold is out of reach at
every depth outright: through depth \(L=43\) it equals \(2^h\), which no
collection of distinct length-\(h\) words strictly exceeds, and from depth
\(44\) it is increasing in \(h\), hence at least
\(2^{44}-1\approx1.8\times10^{13}\) — more than \(10^{8}\) times the
measured width cap.

> **Corollary (candidate proof).** At this root and threshold, inequality (5) holds at
> no depth, so K-count cannot produce a witness there. Since the enumerated tree is a
> superset of the qualified tree, the same bound applies to
> \(|\mathcal A_{26,h}|\).

This closes the guarded-growth route at this root rather than deferring it: depth
cannot help. It leaves the demand itself open. A uniform theorem must either exhibit
roots with a sustained positive pass density — the density statement above, which the
three-lift difference-inequality machinery would have to deliver, not merely a growth
rate — or count an object other than the guarded rooted reverse tree.

## Sign-site

The \(+1\) enters at both halves of the pinch.  Forward, an odd step gives
\[
T(x)+1=\frac32(x+1),
\]
which generates the positive affine carry in (4).  Backward, the odd inverse
\((2x-1)/3\) both consumes a ternary digit and creates the depth
\(v_2(p+1)\) read by the guard.  An argument which omits this site misses both
the count-to-tape inequality and the closure obstruction.

## Evidence

[`evidence/main.py`](evidence/main.py) is a deterministic, standard-library
checker with no required arguments.  It:

- checks eight exact finite certificates and the four rooted paths;
- recomputes every anchor, pd flag, clearance, tape inequality, designed word,
  affine identity, carry, odd-edge count, and root split;
- checks the \(V=25\) witness's exact \(V=26\) blocker, the \(V=26\)
  witness's exact \(V=27\)/\(V=28\) blocker, and the all-thresholds sweep
  (\(n_{26}\) carries every \(1\le V\le26\));
- checks the \(29/61\) exit-register fixture;
- checks seventy-two ternary-digit-loss instances; and
- checks the four-value saturation fixture.

Its default full run takes well under one second.  Output bytes carry no
warrant; the script's exit status does.  The bounded \(V=26\) instruments live
under `evidence/util/`; they are not part of the sub-second default check, and
their dry outputs have only the scopes stated above.

[`evidence/freeze.py`](evidence/freeze.py) checks the width identity at
every layer of its checked range, the freeze theorem's hypotheses and their
absorbing persistence from the stated depth, the frozen even count and
width range, and the exact pigeonhole comparison, with four controls that
must each fail.

## Fences

1. Every statement is finite and positional.  No divergence statement, H1
   progress, or all-orbits conclusion is made.  The TENDING horn is neither
   used nor weakened, and L527 remains open.
2. The frontier through \(25\) is existence only.  The named \(V=26\) blocker
   is a failure of one seed, not a refutation at \(V=26\).
3. K-path and K-count are implications.  No lower bound for
   \(|\mathcal A_{V,h}|\) is supplied.
4. The guarded three-lift system is a proof obligation, not a result.  No
   novelty is claimed for the classical difference-inequality machinery.
5. L577 is consumed at tier 1.  The affine cylinder identity also appears on
   L600 at tier 0, but equation (4) is re-derived here by its one-line
   induction rather than imported as a load-bearing premise.
6. The freeze theorem and width identity are statements about the guarded
   *reverse* tree at a fixed root.  They bound one search object; they are
   not a nonexistence statement at any threshold, and they do not touch
   the TENDING horn or L527.

## Relation

- Extends the exact finite frontier on
  [[spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/_index|weld_deficit_certificate]]
  through threshold \(25\).
- Supplies a rooted soundness wrapper for the conditional-deficit program on
  [[spine_potential/L527_g1_tower_kill/routes/deficit_correlation_closure/_index|deficit_correlation_closure]].
- Sharpens the one-link localization on
  [[spine_potential/L527_g1_tower_kill/leads/post_tape_entry_theorem/_index|post_tape_entry_theorem]]
  by naming the exact count needed to cross the tape horizon.
- Serves the terminal pivot on
  [[spine_potential/L527_g1_tower_kill/routes/tape_path_map/_index|tape_path_map]];
  it does not close that pivot for arbitrary \(V\).
