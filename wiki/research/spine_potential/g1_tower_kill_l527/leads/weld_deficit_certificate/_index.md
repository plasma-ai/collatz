---
name: research/spine_potential/g1_tower_kill_l527/leads/weld_deficit_certificate
desc: |
  The complete finite suffix-record certificate for the two-post-tape
  weld demand (candidate proof), correcting the non-complete
  all-anchors-pd block grammar; the exact linear deficit demand on that
  special subgrammar; the Mersenne-tail cost obstruction; and exact
  integer witnesses through threshold 21. Tier 0 throughout.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T07:10:39Z
updated: 2026-12-05T03:44:34Z
---

# research/spine_potential/g1_tower_kill_l527/leads/weld_deficit_certificate

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/weld_deficit_certificate/evidence/_index|evidence/]]: The sub-minute exact checker, the record-post-tape/cost-law leg, and
the exhaustive C sweep drivers behind the executed frontier.

***

**Status: open. Tier 0 throughout.** Rungs: candidate proof for the finite
certificate theorem and special-subgrammar demand law; computational evidence
for the finite witness frontier. This is a finite construction instrument, not
a divergence theorem: it proves nothing about H1, kills nothing, and leaves
L527 open.

## Setting and sign-site

Use L577's positive shortcut-\(T\) anchor vocabulary. At clock \(k\), put
\[
a_k=v_2(x_k+1),\qquad B_k=3a_k-2k,\qquad
\Phi_k=\frac{(x_k+1)^3}{4^k}.
\]
An anchor \(r\) has depth \(d_r=a_r\), even exit \(e_r=r+d_r\), and
absolute score \(S_r=3d_r-2r\). L577(A) says it is pd exactly when its
score is at least every later anchor score; L577(B) gives
\[
Q_r=\max\left(0,\max_{\rho>e_r}
       \{3d_\rho-2(\rho-e_r)\}\right).
\]

The \(+1\) enters the real/2-adic pinch in two explicit places. On the real
side,
\[
T(x)+1=\frac32(x+1)
\]
at an odd step, giving the strict certificate \(27<32\). On the 2-adic
side it is the accumulated carry in the cylinder identity
\[
2^Nx_N=3^{O_N}n+C_N,\qquad
R_N\equiv-C_N3^{-O_N}\pmod {2^N}.
\]
The cylinder identity is re-derived by its one-line affine induction; the
repaired L600 dictionary carries the same formula at tier 0.

## The potential seal

Along every positive orbit,
\[
\Phi_{k+1}\le
\begin{cases}
(27/32)\Phi_k,&x_k\text{ odd},\\
(2/27)\Phi_k,&x_k\text{ even},
\end{cases}
\qquad
2^{B_k}\le\Phi_k.
\]
The even estimate uses \(x_k\ge2\):
\[
\Phi_{k+1}/\Phi_k=(x_k+2)^3/(32(x_k+1)^3)\le2/27.
\]
Thus \(\Phi_k\to0\). For a length-\(N\) parity word and
\(\beta\le N\), define the affine upper endpoint
\[
X_N^+(\beta)=
\frac{3^{O_N}(2^\beta-1)+C_N}{2^N}.
\]
If
\[
\Phi_N^+(\beta):=(X_N^+(\beta)+1)^3/4^N<2^M,
\tag{1}
\]
then every later score is \(<M\). The exact integer form of (1) is
\[
\left(3^{O_N}(2^\beta-1)+C_N+2^N\right)^3
<2^{5N+M}. \tag{2}
\]

## The complete finite certificate theorem

Let a word of length \(N\) end in an even letter, so every anchor starting
before \(N\) has its full odd run visible. For each such anchor \(r\), define
the finite suffix-record flag
\[
\operatorname{fpd}_N(r)\iff
S_r\ge\max_{\rho<N,\ \rho>r}S_\rho
\]
and the finite clearance lower bound
\[
q_N(r)=\max\left(0,\max_{\rho<N,\ \rho>e_r}
\{3d_\rho-2(\rho-e_r)\}\right).
\]

> **THEOREM FC (candidate proof).** Fix an anchor cutoff \(t<N\), and let
> \(\mathcal P_t\) be the finite suffix records through \(t\). If
>
> 1. \(M=\min_{r\in\mathcal P_t}S_r\) satisfies (1);
> 2. \(q_N(r)>V\) for every \(r\in\mathcal P_t\);
> 3. at least two \(r\in\mathcal P_t\) have \(r\ge\beta\);
>
> then every positive cylinder seed of bitlength at most \(\beta\) has at
> least two post-tape compliant pd anchors at threshold \(V\).

**Proof.** A finite non-record is already defeated by a visible later
anchor. A finite record has score at least \(M\), while (1) puts every
post-word score strictly below \(M\); it is therefore globally pd. Thus
\(\mathcal P_t\) is exactly the global pd-anchor list through \(t\).
The global clearance contains the finite maximum defining \(q_N\), so every
one of these pd anchors is compliant. The two clocks at least \(\beta\) are
post-tape. \(\square\)

The language is complete. Given a true witness, take \(t\) to be its second
post-tape compliant pd anchor. Include a later defeating anchor for every
non-pd anchor through \(t\), and a later clearance attainer for every pd
anchor through \(t\). There are finitely many. Then extend to a word ending
at a late even point where the uniform affine upper potential is below the
least of their scores; the same branch contractions show this is possible.
With \(\beta=\operatorname{bitlength}(n)\), the cylinder residue is exactly
\(n\). Hence a positive integer is a weld witness iff it inhabits a finite
THEOREM-FC certificate. This is an equivalent finite formulation, not a
reduction.

Since \(\beta\le N\), a certificate is inhabited exactly when
\[
0<R_N<2^\beta,\qquad
\Delta(w):=N-\operatorname{bitlength}(R_N)\ge N-\beta.
\tag{3}
\]

## The original block grammar: sufficient, not complete

For
\[
w=0^z\prod_{i=1}^{m-1}(1^{d_i}0^{g_i})\,1^{d_m}0^h,\qquad h\ge1,
\]
with \(r_{i+1}=r_i+d_i+g_i\), the adjacent score ordering is exactly
\[
5d_i+2g_i\ge3d_{i+1}.
\]
The next anchor contributes \(3d_{i+1}-2g_i\) to \(q_N(r_i)\).
Together with (1) at score \(S_{r_{m-1}}\) and
\(r_{m-2}\ge\beta\), these are a valid sufficient corollary of THEOREM FC.

They are not complete. Exact orbit computation gives true witnesses with
non-pd anchors before the second post-tape compliant pd anchor:

- \(655961\) at \(V=10\): non-pd anchors at clocks \(0,2,15,17\);
- \(7429887\) at \(V=12\): a non-pd anchor at clock \(24\).

The block grammar enumerates every anchor after its initial even segment,
while its ordering hypothesis forces all of them to be pd. Therefore its
claimed completeness, and any universal demand law restricted to it, are
false. The terminal-zero hypothesis \(h\ge1\) is also necessary; without it
the final run and the seal boundary are not visible.

## Exact special-subgrammar demand

Put
\[
D(V)=\min\{d\ge1:3d-2>V\}
=\left\lfloor\frac{V+5}{3}\right\rfloor.
\]
The first anchor is never post-tape: an initial \(0^z1\) segment means
\(v_2(n)=z\), hence \(\operatorname{bitlength}(n)\ge z+1\). An inhabited
block certificate therefore has at least four anchors. Compliance of the
preceding links forces each of its last three depths to be at least \(D(V)\).
Thus
\[
\Delta(w)\ge N-r_{m-2}\ge3D(V)+3\ge V+6. \tag{4}
\]
This re-derives the needed \(Q\le5d\) consequence from the displayed
ordering and compliance inequalities, without standing on L578.

The ordering/compliance/placement constant \(3D+3\) is exact: take four
depths
\[
\left(\left\lceil\frac{3D-2}{5}\right\rceil,D,D,D\right)
\]
and all three gaps equal to one. A linear zero tail makes (1) true with
total placement demand at most \(4D+4\). This is a syntactic crossing
shape, not an inhabited certificate: (3) remains open. On the optimized
shapes for every \(1\le V\le200\), actual deficits are \(0\) to \(6\) and
none is inhabited (computational evidence).

## The head of the pd list, and the post-tape record dichotomy

The first element of the pd-anchor list is canonical.

> **FACT A (the first pd anchor is the earliest global score record; candidate
> proof).** For an odd seed, the first pd anchor is exactly the earliest clock
> attaining \(\max_k B_k\).

*Proof.* Every non-anchor clock is strictly dominated by the nearest preceding
anchor: inside an odd run \(B_{r+i} = B_r - 5i\), and at an even clock \(j\) the
depth vanishes, so \(B_j = -2j < -2r < B_r\) for the preceding anchor \(r\)
(clock 0 is an anchor because the seed is odd). Hence \(\max_k B_k\) is attained
at an anchor. Let \(r^\*\) be the earliest anchor attaining it. Then
\(B_{r^\*} = \max_{j \ge r^\*} B_j\), so \(r^\*\) is pd; and every earlier anchor
has score strictly below \(B_{r^\*}\), so none of them is pd. ∎

Call a seed **record-post-tape** when \(r^\* \ge \beta = \operatorname{bitlength}(n)\).
By FACT A the compliant prefix then *begins* post-tape, which collapses the
demand:

> **The record-post-tape form of the weld demand.** For a record-post-tape seed,
> "at least two post-tape compliant pd anchors at threshold \(V\)" is exactly
> "the first two pd anchors both have \(Q > V\)" — two links, no pre-tape
> compliance burden, and the first link's pd-ness automatic.

Every witness is of exactly one kind: record-post-tape, whose compliant prefix
*begins* with the two post-tape links — the second post-tape pd anchor has
placement index exactly two; or record-pre-tape, whose pre-tape pd anchors must
clear \(V\) as well, so its second post-tape anchor sits deeper. The dichotomy
is one of placement, not of length: returning when the second post-tape anchor
is first seen proves its placement index is two; it says nothing about later
compliant pd anchors, and a record-post-tape witness can carry more than two.
Three do, below \(3 \cdot 10^6\): 775835, 1551659, and 2068893 are
record-post-tape with a compliant pd prefix of three anchors at each of
\(V = 1, 2, 3\) — 775835 (bitlength 20, first pd anchor at clock 20) has prefix
\((r, d, Q) = (20, 17, 5),\ (42, 5, 4),\ (48, 2, 10)\), all post-tape. Both
branches are inhabited: 655961 is record-pre-tape, 1915 is record-post-tape and
is the least witness at \(V = 4, 5, 6\).

The branch is not free, and its price is exact.

> **FACT B (the record-post-tape price; candidate proof).** A record-post-tape
> seed satisfies
> \[
> d^\* \ge \left\lceil \frac{2\beta + 4}{3} \right\rceil,
> \qquad
> \Delta \ge (r^\* + d^\*) - \beta > \frac{2\beta + 3}{3}.
> \]

*Proof.* Comparing the record with clock 0 (an anchor, of depth \(v_2(n+1)\))
gives \(3d^\* - 2r^\* > 3v_2(n+1)\), and \(r^\* \ge \beta\), \(v_2(n+1) \ge 1\)
give \(3d^\* > 2\beta + 3\); integrality yields the first bound. The pair
\((r^\*, d^\*)\) pins \(n\) modulo \(2^{r^\* + d^\*}\) — the length-\(r^\*\) word
fixes the cylinder and \(v_2(x_{r^\*}+1) \ge d^\*\) adds \(d^\*\) further bits —
while \(n < 2^\beta\), so the leading-zero deficit is at least
\((r^\* + d^\*) - \beta\). ∎

So a record-post-tape seed must carry a leading-zero deficit exceeding two thirds
of its own bitlength. Against PROPOSITION Δ's marginal
\(\Pr(\Delta \ge K) = 2^{-K}\) [[research/spine_potential/g1_tower_kill_l527/leads/whole_history_weld_escape/_index|whole_history_weld_escape]] (tier 0) this prices the
family at \(\approx 2^{-2\beta/3}\): about \(2^{\beta/3}\) members per bitlength.

**The branch does not beat the ordinary one.** The two-thirds deficit tax cancels
the saving. A record-pre-tape witness pays for a compliant prefix of five to
eight links but keeps all \(\beta\) bits of seed freedom; a record-post-tape
witness pays for two links but keeps only \(\beta/3\). At a cost of \(c\) bits per
link per unit \(V\) the two ceilings are \(\beta/(5.5c)\) and \(\beta/(6c)\).
Measured (`Computational evidence`, all odd seeds below \(3 \cdot 10^6\)): 16
record-post-tape seeds, of which 7 are witnesses — four with compliant prefix
length two, and the three length-three seeds recorded above; best threshold 6
among them against 10 overall. The placement-index census of the second
post-tape pd anchor at threshold zero is
\(2{:}7,\;3{:}2452,\;4{:}11662,\;5{:}25016,\;6{:}30899,\;7{:}25602,\;8{:}14726,\;9{:}5995,\;10{:}1657,\;11{:}249,\;12{:}25\)
— its \(2{:}7\) bin is the record-post-tape branch. The prefix-length census —
the actual compliant-prefix length at each seed's maximum positive threshold —
is
\(2{:}4,\;3{:}1042,\;4{:}2979,\;5{:}4659,\;6{:}5251,\;7{:}3305,\;8{:}1648,\;9{:}722,\;10{:}319,\;11{:}145,\;12{:}70,\;13{:}40,\;14{:}28,\;15{:}15,\;16{:}1\).

**Consequence for the route.** Redistributing which links sit before and after
the seed horizon gains nothing: the deficit price of moving the record past the
tape equals the compliance price of the pre-tape links it removes. The demand is
therefore not an artifact of where the horizon falls, and closing it requires the
deficit/compliance correlation itself — the open core stated below. This walls
"move the global record past the tape" as a shortcut, with FACT B as the
walling brick.

## The universal placement demand

The demand law (4) of the special-subgrammar section is confined to the
all-anchors-pd block grammar, which does not characterize the pivot. The
following replacement carries no grammar hypothesis at all.

> **THEOREM DL-U (the universal placement demand; candidate proof).** Let \(n\)
> be a witness at threshold \(V\), \(\beta = \operatorname{bitlength}(n)\), and
> let \(p < p'\) be the first two post-tape pd anchors of its compliant prefix.
> Then \(p'\) is the pd anchor immediately after \(p\),
> \[
> a_p \ge \left\lceil \frac{V+1}{5} \right\rceil,
> \qquad
> a_{p'} \ge D(V),
> \]
> and, with \(N = p' + a_{p'}\) closing \(p'\)'s odd run,
> \[
> \Delta(w_N) = N - \beta
> \;\ge\;
> \left\lceil \frac{V+1}{5} \right\rceil + 1 + D(V)
> \;\sim\; \tfrac{8}{15}V .
> \]

*Proof.* Any pd anchor strictly between \(p\) and \(p'\) would have clock
\(> p \ge \beta\), hence be post-tape, hence be the second post-tape one; so the
two are consecutive in the pd list. The anchor \(p\) is pd, so \(Q_p \le 5a_p\)
— inside an odd run the score falls by 5 per clock and every even clock
contributes at most 0, so the only competition for an anchor is its own post-exit
suffix maximum — and compliance gives \(Q_p > V\), whence \(5a_p > V\). Since
\(Q_p > V \ge 1 > 0\) the next-pd identity applies at \(p\):
\(Q_p = 3a_{p'} - 2\tau\) with \(\tau = p' - p - a_p \ge 1\), so
\(3a_{p'} = Q_p + 2\tau > V + 2\) and \(a_{p'} \ge D(V)\). Finally \(N > \beta\)
forces \(R_N(w) = n\), so the word's leading-zero deficit is exactly
\(N - \beta\); and \(p \ge \beta\) with \(p' \ge p + a_p + 1\) give
\(N = p' + a_{p'} \ge \beta + a_p + 1 + a_{p'}\). ∎

The bound is weaker than the block grammar's \(3D+3 \sim V+6\), as it must be —
that family carries extra constraints — but it applies to every witness, and it
is the form in which "the demand grows linearly in \(V\)" is actually true of the
pivot. Executed check: every step, and the conclusion, hold on all 5837
(witness, threshold) pairs among the exhaustively scanned seeds and the least
witnesses below. The bound \(a_{p'} \ge D(V)\) is attained, so that step cannot
be improved; the conclusion is not sharp (least observed slack 1).

## The measured seed cost of the demand

Least witnesses, each verified by direct exact orbit computation:

| \(V\) | least witness | bits |
| ---: | ---: | ---: |
| 1 | 795 | 10 |
| 2–3 | 889 | 10 |
| 4–6 | 1915 | 11 |
| 7–8 | 33019 | 16 |
| 9 | 213103 | 18 |
| 10 | 655961 | 20 |
| 11–12 | 7429887 | 23 |
| 13–14 | 173715739 | 28 |
| 15 | 504856617 | 29 |
| 16–18 | 11333377767 | 34 |
| 19–21 | 41308974939 | 36 |

Each range is exact at the top: every listed seed fails at one threshold above
its range. The seeds are least over the exhaustive envelope
\([1, 6 \cdot 10^{10})\), which — because the maximum threshold is computed for
every seed in one pass — is exhaustive for *all* thresholds simultaneously, not
one threshold at a time. The dry envelope for \(V = 22\) covers
\([1, 6 \cdot 10^{10})\) by this route, and
\([6 \cdot 10^{10}, 2 \cdot 10^{11})\) by the native sweep recorded under
the executed frontier below.

Least squares over the twenty-one thresholds gives

\[
\operatorname{bitlength} \approx 1.5935\,V + 5.0429 ,
\]

confirming the \(\approx 1.4\text{–}1.6\) bits of seed per unit \(V\) recorded on
[[research/spine_potential/g1_tower_kill_l527/leads/whole_history_weld_escape/_index|whole_history_weld_escape]] from data reaching only \(V = 12\), and extending it
to \(V = 21\). (The naive endpoint slope, 1.30, understates it: a single witness
serves a run of thresholds, so the staircase must be fitted, not differenced.)

The law prices what exhaustive search can and cannot reach. It puts the least
\(V = 22\) witness near \(40\) bits, about \(1.2 \cdot 10^{12}\) — well beyond the
exhaustive dry boundary recorded above. **The dry boundary at \(V = 22\) is
therefore exactly what the cost law predicts, and is not evidence against the
demand at any strength.** The same law puts \(V = 25\) near \(3 \cdot 10^{13}\)
and \(V = 30\) near \(8 \cdot 10^{15}\): the search route exhausts within a few
thresholds of the current boundary, and past that only construction can supply
witnesses.

## The witness density heuristic

A second reading, over the same vocabulary, prices the demand per seed rather
than per threshold: an exponential density in the bitlength,

\[
\operatorname{density}(\beta, V) \approx 2^{-c(V)\beta - e(V)},
\qquad
\#\{\text{witnesses at }\beta\} \approx 2^{(1 - c(V))\beta - e(V) - 2}.
\]

The decay is expected to be exponential in \(\beta\) for a structural reason: the
compliant prefix must begin at the *first* pd anchor, so every pd anchor before
tape exhaustion must clear \(V\) as well; pd anchors occur at positive density
per clock, so the pre-tape burden grows linearly in \(\beta\) and each link costs
a constant factor. Hence \(c(V) \approx \rho\,h(V)\) with \(\rho\) the pd-anchor
density per clock and \(h(V) = -\log_2 \Pr(Q > V \mid \text{pd})\).

The exponent decides the demand on this model: witnesses exist at every
sufficiently large bitlength precisely when \(c(V) < 1\), and were \(c(V) > 1\)
the count would shrink with \(\beta\) and the total over all bitlengths would
converge. Whether \(c(V) < 1\) for all \(V\) is unproved; it is the analytic form
the open core takes when asked of the density rather than of a single word. The
whole discussion is heuristic: no committed computation produces density
surfaces or fitted exponents, so no measured \(c(V)\), fit quality, or crossing
prediction is displayed here, and the criterion supports no exclusion.

## Mersenne-tail obstruction

For the L600 Mersenne realization
\[
n=2^{2q}-1,\qquad t_0=2q+3,\qquad y=(9^q-1)/8,
\]
let a length-\(H\) designed word end before an appended \(L\)-zero tail,
and let its target anchor have relative clock \(s\) and depth \(d\). If
the appended tail crosses below that anchor's score, then
\[
L>
\frac{6\log_2 3}{5}q-H-\frac35d-\frac95,
\qquad
\frac{6\log_2 3}{5}=1.901955\ldots . \tag{5}
\]
Indeed the designed word leaves
\(\Gamma-S>6q\log_2 3-9-5H-3d\), while one zero step decreases
\(\Gamma=3\log_2(x+1)-2k\) by strictly less than \(5\).

Thus the controlled tail is linear in \(q\) when \(H+d=o(q)\). More
invariantly, since \(d\le H\), (5) and \(H+L\ge H\) force the total
prescribed length to be at least
\((3\log_2 3/4)q-O(1)\). THEOREM 1 supplies only \(q<2^H\), and
re-realizing the appended word changes \(q\)'s residue class. Corollary C
plus a tail therefore does not by itself yield a log-cost construction.
This is a method obstruction, not a proof that no exceptionally small
correlated representative exists.

## Executed frontier

Exact native sweeps, independently replayed one shortcut step at a time,
give:

| thresholds | least seed in the exhaustive envelope | post-tape rows `(clock,depth,Q)` | FC seal `(N, Delta)` |
| --- | ---: | --- | --- |
| 13--14 | 173715739 | `(28,8,25)`, `(37,9,17)` | `(73,45)` |
| 15 | 504856617 | `(29,6,29)`, `(37,11,30)` | `(81,52)` |
| 16--18 | 11333377767 | `(36,7,22)`, `(44,8,25)` | `(109,75)` |
| 19--21 | 41308974939 | `(36,10,26)`, `(48,10,22)` | `(112,76)` |

The contiguous odd-seed envelopes, completed with zero skips and extended
to all positive seeds by the even reduction below, are respectively, for
thresholds 13--15, 16--18 and 19--21,
\([1,5\cdot10^9)\), \([1,2\cdot10^{10})\), and
\([1,6\cdot10^{10})\). Monotonicity in the threshold and replay of every
hit at the lower entry threshold make the displayed seed least throughout
each listed threshold interval. The FC column gives the independently
checked potential-seal clock and its inhabited deficit \(N-\beta\).

Odd-only sweeps are complete for positive seeds. If \(n=2^zm\) with \(m\)
odd, opening halvings shift every anchor clock and the seed bitlength by
the same \(z\), shift every absolute anchor score by the same \(-2z\), and
leave all clearances unchanged. Thus \(n\) and \(m\) have the same weld
count.

The exhaustive dry boundary for threshold \(22\) reaches
\(2\cdot10^{11}\), the committed driver's endpoint.  The native sweep checks
all odd seeds in \([6\cdot10^{10},2\cdot10^{11})\) with zero skips; the
nested lower threshold sweeps and replayed maxima exclude every smaller
seed.  The least \(V=22\) witness, if any, therefore exceeds
\(2\cdot10^{11}\).  This is not a refutation.

Constructed rooted witnesses extend the settled range through threshold
\(27\) on
[[research/spine_potential/g1_tower_kill_l527/leads/rooted_growth_certificate/_index|rooted_growth_certificate]];
the table above remains the least-witness frontier over the exhaustive
envelope.

## Correct correlation question

Proposition \(\Delta\) on `whole_history_weld_escape` (tier 0) gives the
exact marginal law \(\Pr(\Delta\ge K)=2^{-K}\) over odd-start words for
\(0\le K\le N-1\).
Let \(\mathcal E(V,N,\beta,t)\) be the complete THEOREM-FC grammar:
finite suffix records through \(t\), their \(q_N>V\) inequalities, two
clocks at least \(\beta\), and the crossing (1). The pivot is equivalent to
\[
\forall V\ge1\ \exists N,\beta,t,\ w\in\mathcal E(V,N,\beta,t):
\quad\Delta(w)\ge N-\beta.
\]
The remaining issue is conditional non-vanishing on this complete grammar,
not on the non-complete all-anchors-pd subgrammar.

## Dependencies

- [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] (tier 0, read
  live) supplies the anchor vocabulary and the (A)/(B) anchor-record and
  clearance forms consumed throughout — the ledger-carded premise of the
  certificate, demand and frontier sections.
- [[theory/g1_tower/L600_post_tape_universality/_index|L600]] (tier 0) is
  load-bearing in the Mersenne-tail obstruction above, which imports its
  realization and THEOREM 1 bound (Corollary C, consumed there too, is
  post_tape_entry_theorem's, below); the cylinder identity is
  re-derived here by its one-line affine induction and does not stand on
  L600.
- [[research/spine_potential/g1_tower_kill_l527/leads/whole_history_weld_escape/_index|whole_history_weld_escape]]
  (tier 0, an author-recorded lead with no ledger claim row): its
  PROPOSITION Δ marginal law is load-bearing for the record-post-tape
  pricing above and for the correlation question below.
- [[research/spine_potential/g1_tower_kill_l527/leads/post_tape_entry_theorem/_index|post_tape_entry_theorem]]
  (tier 0, an author-recorded lead with no ledger claim row): THEOREM W's
  placement at \(2q+3\) is imported by the companion
  [[research/spine_potential/g1_tower_kill_l527/leads/rooted_growth_certificate/_index|rooted_growth_certificate]]'s
  Mersenne-carrier computation, and its COROLLARY C (the m-block
  conditional chain) is the construction the Mersenne-tail obstruction
  above prices; the next-pd identity used by THEOREM DL-U is read off
  L577(B) (the suffix maximum past \(p\)'s exit is first attained at the
  next pd anchor), not imported.

## Evidence and fences

`evidence/main.py` independently checks the named witnesses, six complete
finite certificates, the special demand shapes through \(V=200\), and three
firing controls: a depth decrement breaks compliance, removing the least
crossing zero breaks the crossing, and corrupting a cylinder/witness digit
breaks replay. It is the sub-minute default check.  `evidence/fpt/main.py`
checks FACT A on every odd seed below \(60001\), the corrected
placement-index and prefix-length censuses on every odd seed below
\(3 \cdot 10^6\) with the three length-three record-post-tape witnesses
pinned exactly, FACT B on every record-post-tape seed found, the twenty-one
pinned least witnesses at their thresholds and one above, the seed-cost
slope window decided in exact rationals, and five firing controls; it is
self-contained and runs in about a minute. The exhaustive finite
boundary has a separate exact driver:

```sh
bash evidence/full_frontier.sh
```

`full_frontier.sh` compiles `search_witness.c` with strict warnings, runs
the six contiguous odd-seed segments, and then makes
`frontier_audit.py` check source hashes, shard coverage, exact odd counts,
zero skips, absence of hit-cap saturation, and an independent stepwise
Python replay of every hit. The C sweep's first-\(1\) truncation uses
terminal sentinel \(Q=0\) where the omitted \(1,2\) tail gives \(Q=1\);
all sweep thresholds are at least \(13\), so both stop the compliant prefix,
the omitted tail cannot alter an earlier suffix maximum, and classification
is exact. The Python replay normalizes \(Q=1\). The full driver's expected
wall time is about 45 minutes.

Every statement here is finite/positional. No divergence statement, no H1
progress, no use of the weak unbounded horn, and no novelty claim against the
classical parity-vector literature.

## Assessment

**A finite-construction instrument record.** The page
self-fences correctly — it proves nothing about H1, kills nothing, and
leaves L527 open — and its retained content is THEOREM FC's complete
finite certificate language, the exact special-subgrammar demand, and
the replayed witness frontier. It serves the pivot lane: the correct
correlation question it isolates is the finite grammar behind
[[research/spine_potential/g1_tower_kill_l527/routes/tape_path_map/_index|tape_path_map]]'s
localized pivot (the second consecutive-pd link past the seed
horizon).
