---
name: research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/theta_phase_certificate
desc: |
  Closed (refuted): the discrete-Gaussian theta phase
  certificate at the (7,5) exemplar — the genre has no reductive
  power. The exemplar is real (a census-free empty-window proof), but
  the aggregate satisfies Q(t) >= N(t) (F_s(0) = 1), so proving
  Q < 1 is never easier than proving the cell empty; at s <= 0.4588
  the trivial support bound closes Q < 1 unaided. The dual expansion,
  wherever valid, is exact Fourier inversion of N(t). Walling brick
  for the normalized-kernel amendment. Tier 0.
tags: []
sources: []
research_state: closed
review_status: needs_update
created: 2026-07-31T16:02:27Z
updated: 2026-10-08T01:51:47Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/theta_phase_certificate

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/theta_phase_certificate/evidence/_index|evidence/]]: Self-contained stdlib evidence for the theta_phase_certificate lead:
main.py recomputes the certificate numbers — the 57-state alphabet
from both presentations, the certified least cyclic gap, the 1,653
pair-prefix queries with zero candidates, the exact rational
aggregate closed at s = 1/2 and s = 9/20 by the trivial support
bound alone, and the normal-form inclusion — with planted-hit and
inhabited-twin controls. It does not test the dual phase sign or
recompute the tight bound, the thresholds, the overlap maxima, the
6.44 mean or the 4,000-frequency table. Exits 0 only if all six
parts pass.

***

**Status: dead** (the genre is closed; the exemplar instrument is proved at the rungs
below, and the genre it belongs to is closed by the identity `Q(t) >= N(t)` —
the reopen condition is the amendment's: a kernel whose dual weight decays in
`k` while its aggregate stays below 1). A **lead**, not a claim. **Tier: 0.**

**Independent verification, provisional verdict of record:
REFUTED-AS-STATED at the dual-expansion identity.** Under
this page's own conventions the exact expansion forces `e(+kt/P)`; the filed
RHS with `e(−kt/P)` is `Q(−t)`, witnessed at `t = 2147977` (one triple in
`t+{1..W}`, none in `−t+{1..W}`, so `Q(t) ≥ 1` while the filed RHS is
`≤ 0.9558… < 1` by the page's own majorant). Also: `h_3` counts the
unrestricted relaxation's triples with multiplicity (32,509) vs its 31,998
distinct residues — the set-vs-multiset convention must be stated. (The
admissible support is a smaller set: 32,444 configurations with 31,939
distinct residues, the count used below.) The independent verification report
is retained at
[[theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/report|the verification report of record]],
and the witness is re-derivable there from that pass's preserved leg
[[theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/verify/theta_phase_certificate/verify_theta_phase_certificate.py|verify_theta_phase_certificate.py]]
— the only executable check of the sign refutation, since this page's own
evidence never tests the dual sign. **Surviving under the stipulated attacks:** the
57-state spacing certificate, the uniform `N(t) ≤ 1,653` bound, census-free
`N(0) = 0`, every filed threshold endpoint, the safe upper decimals, and the
zero-mode wall `Q(t) ≥ N(t)` — the genre-closing wall (the door's eighth
amendment) STANDS; the page's dead status is unaffected. The verdict's repair
shape is applied below: the dual display carries the derived phase
`e(+kt/P)` and states the multiset convention. That repaired display is the
derivation recorded in the report's Subject 3 (c), not itself an independently
verified statement, and no phase-sensitive consequence is drawn from it.

## The exemplar instrument

Fix the convergent indices \((j,r)=(7,5)\) of \(\log_2 3\), so
\((p_7,q_7)=(485,306)\), \((p_5,q_5)=(65,41)\), and put

\[
 P=44{,}835{,}377{,}399 \mid 2^{65}-3^{41},\qquad W=q_8q_7=665\cdot306=203{,}490 .
\]

Let \(w=w_7\in\{1,2\}^{306}\) be the standard word, \(h_s=\sum_{i<s}w_i\),
\(d=2^{485}-3^{306}\), and

\[
 b_0=d^{-1}\sum_{s=0}^{305}3^{305-s}2^{h_s},\qquad
 b_{(z,+)}=d^{-1}3^{305-s}2^{h_s},\quad
 b_{(z,-)}=-\tfrac12 d^{-1}3^{305-s}2^{h_s}
\]

for a site \(1\le s<306\) with \(w_s\ge2\) resp. \(w_{s-1}\ge2\), where
\(z=41h_s-65s\). Repeated sites collapse: \(3^{305-s}2^{h_s}\equiv3^{305}G^{z}\)
with \(G=2^u3^{-v}\), \(41u-65v=1\), because \(z\) is the invariant of the relation
\(2^{65}\equiv3^{41}\). Equivalently \(b_{(z,+)}=\beta G^z\) and
\(b_{(z,-)}=-\tfrac12\beta G^z\) with \(\beta=3^{-1}(G^{\delta}-1)^{-1}\),
\(\delta=41\cdot485-65\cdot306=-5\), since \(d\cdot3^{-306}=G^{\delta}-1\).

The resulting local alphabet is exactly

\[
 \Sigma=\{(z,+):-22\le z\le6\}\cup\{(z,-):-4\le z\le23\},\qquad|\Sigma|=57 .
\]

### The spacing certificate — rung: proved statement

Sorted cyclically mod \(P\), the 57 residues have least cyclic gap

\[
 20{,}073{,}029>W ,
\]

and the 57 gaps sum to \(P\). Hence **every cyclic interval of \(W\) consecutive
residues contains at most one alphabet residue** (two would differ by at most
\(W-1=203{,}489\)). This is a finite exact certificate, not an estimate; it is
obtained by computing the separation, not by bounding it, so no subgroup-spacing
theorem is imported.

### The uniform overlap bound — rung: proved statement

Every source pin has the form \(b_0+b_{\sigma_1}+b_{\sigma_2}+b_{\sigma_3}\) with
the three signed states realized at pairwise-nonadjacent sites. Present the
multiset sorted and fix \((\sigma_1,\sigma_2)\); membership of the pin in
\(t+\{1,\dots,W\}\) confines \(b_{\sigma_3}\) to one cyclic \(W\)-interval, which
by the spacing certificate admits at most one state. There are
\(\binom{58}{2}=1653\) first-two multisets, site admissibility only deletes
multisets, and distinct multisets colliding to one residue only shrinks the
residue count. Therefore

\[
 N(t)=\#\bigl(S\cap(t+\{1,\dots,W\})\bigr)\le1653\qquad\text{for every }t .
\]

The counting step is elementary pigeonhole of the Sidon/\(B_h[g]\) family; the
bespoke input is the numerical separation above. The bound is loose: brute force
gives \(\max_t N(t)=4\) on the unrestricted \(\binom{59}{3}=32{,}509\)-multiset
relaxation and \(\max N=1\) over the 92 signed coordinate shifts of the actual
support.

### The census-free emptiness proof — rung: proved statement

\(b_0=33{,}002{,}611{,}711\). For each of the 1,653 first-two multisets, translate
the literal window by \(-b_0-b_{\sigma_1}-b_{\sigma_2}\) and query the sorted
alphabet: every query is empty. Hence \(N(0)=0\) already in the unrestricted
three-state relaxation, and therefore for the admissible support, **without
constructing the 31,939-residue support**. The least positive relaxed pin is
\(2{,}147{,}978>W\), realized by states \((-7,+),(-4,-),(-2,+)\) at the
pairwise-nonadjacent sites \((2,24,253)\) — so it is an actual source pin, and
translating the target by \(2{,}147{,}977\) flips the cell to a hit. This is the
lead's one durable gain: it reproves an already-recorded census fact by an
\(O(|\Sigma|^2\log|\Sigma|)\) local certificate instead of an enumeration.

### The rational aggregate — rung: proved statement, and inert

With \(\Lambda=\ker\varphi\), \(\varphi(v)=\sum_z v_z\beta G^z\) over
\(z\in[-22,23]\) (46 coordinates), \(F_s(r)=\rho_s(\varphi^{-1}(r))/\rho_s(\Lambda)\),
\(C=[1,W]\) and \(Q(t)=\sum_{x\in S,c\in C}F_s(x-c-t)\), swapping the sums gives
\(Q(t)\rho_s(\Lambda)=\sum_{v}N(\varphi(v)+t)e^{-\pi\|v\|^2/s^2}\). At \(s=1/2\),
using \(\rho_s(\Lambda)\ge1\), \(e^{-4\pi}<1/160000\) (from \(\pi>3\) and a
21-term positive Taylor lower bound \(e^{12}>160{,}867\)), the elementary support
bound \(|S|\le\binom{59}{3}=32{,}509\), the unit mass \(92\cdot1653=152{,}076\),
and coefficientwise tail majorants, exact rational summation gives

\[
 Q<0.955733278814339005<1 ,
\]

and a coarser product majorant gives \(Q<0.955850174498398739<1\). Both are exact
`Fraction` computations. See the section 'Why the genre is closed' below for
why this adds nothing.

## Why the genre is closed

### The aggregate is a strengthening, never a relaxation — rung: proved statement

\(F_s(0)=\rho_s(\Lambda)/\rho_s(\Lambda)=1\) **exactly**, and \(F_s\ge0\), so each
zero-difference pair contributes exactly 1 and

\[
 Q(t)\ \ge\ N(t)\qquad\text{identically.}
\]

Hence \(Q(t)<1\Rightarrow N(t)=0\) unconditionally: **any proof of \(Q<1\) is a
proof of avoidance**, so the aggregate can only make emptiness harder to prove,
never easier. And the swapped sum's \(v=0\) term is \(N(t)\) with weight
\(x^0=1\), so with the non-diagonal mass below 1 the certificate is *equivalent*
to the emptiness it certifies: at the exemplar \(Q<1\iff N(0)=0\). The overlap
bound and the rational closure therefore contribute no logical content beyond the
census-free emptiness proof above.

### The smoothing parameter is free, so the overlap bound is unnecessary — rung: proved statement

\(s\) was fixed at \(1/2\) by a *separation* probe, not by the certificate. Since
\(F_s(0)=1\) at every \(s\), lowering \(s\) shrinks every mode the overlap program
addresses and leaves the deciding mode untouched. At \(s=9/20\), with
\(\pi>157/50\) giving \(\pi/s^2>1256/81\) and a Taylor lower bound
\(e^{1256/81}>5.42\cdot10^6>92\cdot32509\), the **trivial** support bound alone
gives

\[
 Q\le 92\cdot32509\,x+|S|\bigl(\vartheta(x)^{46}-1-92x\bigr)<0.5516<1 ,
\]

with no overlap bound of any kind; the threshold is every \(s\le0.4588\).
Independently, at \(s=1/2\) itself, replacing \(\pi>3\) by \(\pi>3.14\) raises the
sufficient per-shift bound from 1,729 to 3,091. Note also that under the
census-free \(|S|\le32{,}509\) the sufficient per-shift threshold is **1,729**, not
1,730: \(92\cdot1730\) exceeds the budget and fails to close.

### The dual expansion, and the parameter squeeze that kills it — rung: proved statement (identities, with the phase as repaired below); computational evidence (the measurement)

Finite Fourier inversion of the congruence indicator gives, with
\(T(k)=\prod_{j}\vartheta(ka_j/P)\), \(\vartheta(\alpha)=\sum_m x^{m^2}e(m\alpha)\)
and the transforms \(\widehat S(k)=\sum_{x\in S}e(-kx/P)\),
\(\widehat C(k)=\sum_{c\in C}e(-kc/P)\),

\[
 \rho_s(\Lambda_r)=\frac1P\sum_{k}e(-kr/P)T(k),\qquad
 Q(t)=\frac{\sum_k T(k)e(+kt/P)\widehat S(k)\overline{\widehat C(k)}}{\sum_k T(k)} .
\]

The phase is forced by the three minus signs in \(-k(x-c-t)\); the verified
text displayed \(e(-kt/P)\), which is the formula for \(Q(-t)\), and the
verdict above records the witness at \(t=2{,}147{,}977\) separating the two.
In this subsection \(S\) is the **multiset** source measure of the unrestricted
three-state relaxation: each of the \(\binom{59}{3}=32{,}509\) unordered state
triples carries weight 1, so a residue realized by several triples is counted
with that multiplicity (31,998 distinct residues). The closed form below is the
transform of that measure, not of the 31,939-residue admissible support set,
whose transform is a sub-sum; the aggregate it expresses dominates the
set-weighted one termwise, since the kernel is nonnegative.
Here the \(k=0\) mode is the **density** \(\mu=|S||C|/P=0.1476\) (computed with
the 32,509-triple multiset count, not the 31,939-residue support), not \(N(t)\);
the expansion carries a translate phase, so it is phase-sensitive by construction
and passes the relative-phase wall's filter; and the source factor has the closed
form

\[
 \widehat S(k)=e(-kb_0/P)\cdot\tfrac16\bigl(A_1^3+3A_1A_2+2A_3\bigr),\qquad
 A_m(k)=\sum_{\sigma\in\Sigma}e(-mkb_\sigma/P),
\]

the complete homogeneous symmetric polynomial \(h_3\) in exponential sums over the
geometric progression \(\{\beta G^z\}\) — the Heath-Brown–Konyagin /
Bourgain–Konyagin surface, with genuine cancellation present
(\(\operatorname{mean}|A_1(k)|=6.44\) over \(k\le399\) against the trivial 57 and
\(\sqrt{57}=7.55\)).

**The squeeze.** Truncating the \(P\)-term \(k\)-sum needs \(T(k)\) small for most
\(k\); the certificate is valid only where the non-diagonal mass is below 1. Those
regimes are disjoint. Over 4,000 sampled \(k\): at \(s\le0.7\) the mass is
\(\le0.024\) (valid) while \(T(k)=1\) to within \(5\cdot10^{-2}\) or better and the
median is \(0.9997\); at \(s=0.9\) the mass is 0.79 (valid) with median \(T=0.978\);
at \(s=1.0\) the mass is already 6.42 (**invalid**) and at \(s=1.2\) it is 1707 with
median \(T=0.543\). Wherever the aggregate can be below 1, the dual sum is exact
Fourier inversion of \(N(t)\) to parts in \(10^3\), so there is nothing to truncate.

## Exact limitation and what is left

The lead is closed. It proves an exemplar-scale spacing certificate and a
census-free emptiness proof at the \((7,5)\) cell, and it closes the genre:
no normalized-kernel aggregate makes emptiness easier to prove at any parameter.
It says nothing about the corner's 91-block oriented push-forward, imports no
corner-scale statement, and does not advance L526. The one forward object is the
\(h_3\) closed form: reviving the analytic route requires first exhibiting a
kernel whose dual weight decays in \(k\) while its aggregate stays below 1 — a
question about kernels, not about Collatz.

## Evidence

`evidence/main.py` must (i) rebuild \(\Sigma\) from both presentations and check
all 356 site occurrences agree, (ii) certify the least cyclic gap and that the
gaps sum to \(P\), (iii) run the 1,653 pair-prefix queries and report zero
candidates plus the least positive pin with nonadjacent realizing sites,
(iv) close the exact rational aggregate at \(s=1/2\) **and** at \(s=9/20\) with the
trivial support bound, (v) carry a **discriminating** planted-hit control — the
same query path must return zero at the literal phase and nonzero at the planted
phase \(t=2{,}147{,}977\) — and the inhabited twin control at \((K,A)=(7,11)\),
modulus 139, coefficient 80, exhaustively over all \(\binom53\binom64=150\) pairs
(exactly 3 hits), and (vi) verify the normal-form inclusion against the tracked
\((7,5)\) census with a mutation control. Exit 0 only if all six pass.
It does not test the dual phase sign, and it does not recompute the tight
bound \(0.955733\ldots\) or the 1,729/1,730, 3,091/3,092 and 0.4588 thresholds
(all re-derived in the verification report's preserved leg), the maximum-overlap
counts, the mean 6.44 or the 4,000-frequency table. The evidence folder's
description and `main.py`'s docstring list the same exclusions; the verified
text of both claimed whole-page coverage, an overstatement the verification
report records under Subject 3; both were corrected on 2026-10-07.
