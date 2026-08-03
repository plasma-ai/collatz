---
name: spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/carry_collapse
title: Carry collapse and the linear-instrument wall
desc: |
  One identity and the route wall it gives on the corner_window door's
  boundary/determinant mechanism: the carry of every contiguous cyclic
  factor of a closed word is its endpoint form S(V) = 2^A(V) z - 3^K(V) y,
  so every Z-linear functional of factor carries reduces to a Z-linear
  combination of {2^A z, 3^K y}. Subsumes the 2.13 boundary-determinant
  localization theorem (all factors, not only boundary; all bilinear
  pairings, not only complementary), and prices the terminal-cylinder
  mechanism as a per-word decision procedure in the fixed-conductor
  enumeration class. Carries a one-sided kill test for the door; the
  coupling-faithfulness lemma (the congruence residue is
  -3^{-K} S mod Delta and S is injective on the cell, so
  inseparability witnesses do not exist and the walling form is
  proof-route-shaped); and the size wall Delta > (X*)^{c*},
  c* = 4404315619654350922, closing every small-expression route,
  with the no-pigeonhole count margin. Tier 0, rungs per result.
tags: []
sources: []
created: 2026-07-31T06:40:00Z
updated: 2026-07-31T06:40:00Z
---

# Carry collapse and the linear-instrument wall

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/_index|..]]

***

**Tier: 0 (author-recorded).** Rungs are stated per result below; no
verification tier is asserted anywhere on this page.

## Setting

Fix the shortcut map \(T(z)=(3z+1)/2\) for odd \(z\), \(z/2\) for even \(z\).
A binary word \(W\) (letter \(1\) = odd step, \(0\) = even step) has odd
count \(K(W)\), length \(A(W)\), carry \(S(W)\) and defect
\(D(W)=2^{A(W)}-3^{K(W)}\), with
\(T_W(z)=(3^{K(W)}z+S(W))/2^{A(W)}\). A word \(W\) is **realized** at \(y\)
when the parity word of the orbit of \(y\) for \(A(W)\) steps is exactly
\(W\); its **endpoints** are then \(y\) and \(z=T_W(y)\).

Let \(w\) be a closed word of the cell \((K,A)\) based at the integer \(x\)
(so \(S(w)=\Delta x\), \(\Delta=2^A-3^K\)), with cyclic orbit
\(y_1=x,\dots,y_A\).

## Lemma (carry collapse) — rung: candidate proof

For every contiguous cyclic factor \(V\) of \(w\), realized from orbit point
\(y\) to orbit point \(z\),

\[
  S(V)=2^{A(V)}z-3^{K(V)}y .
\]

*Proof.* The affine equation of a realized word is
\(2^{A(V)}z=3^{K(V)}y+S(V)\). \(\square\)

## Proposition (bilinear collapse) — rung: candidate proof

For any two contiguous cyclic factors \(U,V\) with endpoints
\((y_U,z_U)\), \((y_V,z_V)\),

\[
\begin{aligned}
 D(U)S(V)-S(U)D(V)
 =\;&2^{A_U+A_V}(z_V-z_U)+3^{K_U+K_V}(y_V-y_U)\\
   &-2^{A_U}3^{K_V}(y_V-z_U)-3^{K_U}2^{A_V}(z_V-y_U).
\end{aligned}
\]

*Proof.* Substitute the Lemma into both carries and expand. \(\square\)

**Corollary (the 2.13 boundary theorem).** If \(U,V\) are complementary
(\(w=UV\), so \(y_U=z_V=x\) and \(z_U=y_V=y\)), the two mixed terms vanish
identically and

\[
  D(U)S(V)-S(U)D(V)=\Delta\,(x-y),
  \qquad
  \frac{D(V)S(U)-S(V)D(U)}{\Delta}=\frac{D(V)x-S(V)}{3^{K(V)}}=y-x .
\]

The prefix reading is \(\bigl(D(U)x-S(U)\bigr)/2^{A(U)}=x-z_U\). This is the
2.13 localization theorem, obtained here for **every ordered pair of
contiguous factors, interior included**, not only for a boundary word
against its own complement.

## Theorem (linear-instrument wall) — rung: candidate proof

Every \(\mathbb Z\)-linear functional of the carries
\(\{S(V):V\text{ a contiguous cyclic factor of }w\}\) evaluates, on a
realized cycle, to a \(\mathbb Z\)-linear combination of the quantities
\(\{2^{A(V)}z(V),\;3^{K(V)}y(V)\}\).

Consequently no such instrument carries arithmetic information about the
cycle beyond (a) the realized exponent pairs \((K(V),A(V))\) and (b) the
orbit points themselves. Any \(\Delta\)-divisibility it exhibits has
quotient in the \(\mathbb Z\)-span of the orbit points; any small residue it
exhibits is a bound on an integer combination of orbit points — never a
constraint on \(\Delta\)'s arithmetic.

*Proof.* Immediate from the Lemma. \(\square\)

**Corollary (rotation elimination).** Taking the \(V\) to be the \(A\)
rotations of \(w\) gives \(S_j=\Delta y_j\), hence
\(\sum_j c_jS_j=\Delta\sum_j c_jy_j\) for every integer vector \(c\): no
linear elimination among rotations escapes the wall.

## The kill test — rung: candidate proof, one-sided

An instrument for this door is a \(\mathbb Z\)-linear combination of terms,
each a coefficient times a product of \(S(\cdot)\) and \(D(\cdot)\) over
contiguous factors.

> **Test.** If every term has degree \(\le1\) in the carries \(S(\cdot)\),
> the instrument is **pre-killed** by the Theorem. Otherwise it
> **survives the test** — which asserts only that the collapse does not
> reduce it, and is *not* a claim of novelty.

The test is sound in the PRE-KILLED direction only. Inputs it does not
pre-kill: products or powers of carries; valuations \(v_p(S(V))\);
conditions on the exponents \(K(V),A(V)\) themselves (the counting
instrument); multiplicities of realized exponent pairs; genuinely nonlocal
functionals of the full residue.

## Pricing verdict: the terminal-cylinder mechanism is an enumeration

Let \(n_0=\min\{n:3^{\,n}>X^*-t_0\}\). At the corner cell the window width
is \(X^*-t_0=5998557454460927500060\;(\sim2^{72})\), so \(n_0=46\); the dual
initial-2-adic threshold is \(a_0=73\).

**Verdict — rung: candidate proof.** At depth \(K(V)\ge n_0\) the terminal
3-adic cylinder test on a suffix \(V\) reduces to exactly two steps: form
the single residue \(x_V\equiv S(V)D(V)^{-1}\pmod{3^{K(V)}}\), and test
\(x_V\in(t_0,X^*]\). \(\Delta\) never enters — it cancels identically — the
test has no aggregate form (it decides one suffix at a time), and its cost
is \(O(K(V))\) operations against a suffix family exponential in \(K\).
The mechanism therefore sits in the **fixed-conductor enumeration class**
with conductor \(3^{K(V)}\), and the door's second-amendment enumeration
pricing closes it.

**Exhibit — rung: computational evidence.** For \(P=1^{48}0^{30}\)
(\(K(P)=48\), \(A(P)=78\)):

| \(r\) | modulus | in the window \((t_0,X^*]\) |
|---|---|---|
| 1 | \(3^{48}\) | **1** — \(x_1=15505637205963202947134\) |
| 2 | \(3^{96}\) | 0 |
| 3 | \(3^{144}\) | 0 |

One period is a hit; the candidate \(x_1\) is legal at that depth
(\(3^{48}\mid2^{30}x_1+1\), with odd \(z_1=208722497\) and preimage
\(y_1=58750159982064966828031>x_1\)); only the second period decides it.
That is trial division, one word at a time — the mechanism's exact
character.

## The interior is not a cheaper door — rung: candidate proof + computational evidence

A cylinder of modulus \(M\) pins a quantity known a priori to lie in an
interval of length \(R\) whenever \(M>R\) — a sufficient condition (any
half-open interval of length \(\le M\) holds at most one representative
of a residue class; as an iff the statement fails at endpoint
conventions, e.g. \(M=R=2\) on \((0,2]\) pins both residues). \(M>R\)
holds with astronomical room at every threshold used below. Between the
boundary and the interior only \(R\) changes; the arithmetic does not.

- Cycle minimum \(x\): \(R\) is the **window**,
  \(X^*-t_0=5998557454460927500060\;(\sim2^{72})\) — thresholds
  \(n_0=46\), \(a_0=73\).
- Interior block start \(y_j\): \(R\) is the **orbit spread**. Both 2.13
  witness profiles reach a maximum prefix drift of
  \(7.850503\times10^{19}\) bits, so the top block start is
  \(\sim2^{7.85\times10^{19}+73}\) — thresholds \(\sim7.85\times10^{19}\)
  letters (2-adic), \(\sim4.95\times10^{19}\) odd letters (3-adic).

**Ratio \(\sim1.075\times10^{18}\).** So the boundary's cheapness is an
artifact of the window's smallness and of nothing arithmetic, and the
obvious escape from the wall above — move the instrument inward, where the
endpoints are unknown orbit points — is not an escape but a \(10^{18}\)-fold
price increase on the same mechanism.

*Scope limit:* the corner numbers characterise the two 2.13 witness
profiles' drift walk, not every admissible corner word.

## Sign site and twin

The \(+1\) enters as the carry itself: on the homogeneous map every
\(S(V)\) vanishes and the collapse reads \(0=2^{A}z-3^{K}y\), which is the
statement that the homogeneous orbit is a pure geometric ratio — no window,
no wall content. On the \(3n-1\) twin the collapse holds verbatim with
\(S_-=-S_+\), so the wall transports to the twin and cannot be a
sign-consuming statement; correspondingly it makes no exclusion claim.

## The coupling has full resolution — rung: candidate proof

At a fixed cell \((K,A)\) the carry determines the word:

> **Lemma (carry injectivity).** On formal words with \(K\) ones and length
> \(A\), the map \(w\mapsto S(w)\) is injective. Constructively: with ones
> at positions \(p_1<\dots<p_K\),
> \(S(w)=\sum_{j=1}^{K}3^{K-j}2^{p_j-1}\); the term 2-valuations
> \(p_j-1\) are strictly increasing, so \(v_2\) of the remainder after
> stripping the first \(j-1\) terms is exactly \(p_j-1\), and the
> one-positions unfold from \((K,S)\) one at a time.

*Proof.* The displayed position sum is the affine carry (check by
composing one letter at a time). Each stripped remainder
\(\sum_{i\ge j}3^{K-i}2^{p_i-1}\) has a unique minimal 2-valuation term
because the \(p_i-1\) strictly increase; induction recovers
\(p_1,\dots,p_K\). Appending trailing zeros changes \(A\) but not \(S\),
so the fixed cell (fixed \(A\)) is required and sufficient. \(\square\)

The unfolding is the initial-2-adic-cylinder mechanism (Terras-style,
classical) applied to the carry's own expansion; the lemma is elementary.
Its consequence is not:

> **Proposition (coupling faithfulness).** The
> [[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/full_modulus_exponential_congruence/_index|full_modulus lead]]'s
> congruence residue is the fixed cell unit times the carry:
> \(\sum_j 2^{F_j}u^{I_j-1}(u^{k_j}-1)\equiv-3^{-K}\,S(w)\pmod\Delta\).
> Hence the instrument class "functions of the block data through the
> congruence residue and the window position" — the class the door's g1
> coupling defines — determines, at exact window resolution, the integer
> \(S(w)=\Delta\cdot(S(w)/\Delta)\) and therefore, by the Lemma, **the
> entire word**. Pairs of corner words this class cannot separate do not
> exist.

*Proof of the unit.* From the lead page's own proof line
\(S=3^{K-1}\sum_iu^{i-1}2^{E_{i-1}}\): summing each odd run geometrically
and clearing \(u-1\equiv-3^{-1}\pmod\Delta\) gives the block form times
\(-3^{-K}\). Machine leg: the exact unit verified word-by-word at cells
(5,8) (all 56 words), (41,65), (306,485), with the cell relation
\(u^K2^{A-K}\equiv1\) at each. \(\square\)

**What this settles for the walling program.** A wall of the form "the
coupling cannot discriminate within the counting-admissible family, with
witness pairs it provably cannot separate" is **unprovable because false**:
the coupling separates every pair. At the residue-only coarsening (drop
the window position), witness pairs are still out of reach, now for the
opposite reason — see the count margin below. The correct walling form for
the door is therefore the **proof-route form** — name an argument class
and prove it reduces — which is exactly the shape of the collapse wall
above and the size wall below. This corrects the walling bar itself; it is
a re-price of the map's g1, not a miss against it.

## The size wall (smallness dichotomy) — rung: candidate proof

> **Dichotomy.** For any integer-valued expression \(E\) on corner words
> with \(|E|<\Delta\) on its domain, the coupled constraint
> \(\Delta\mid E\) is equivalent to the \(\Delta\)-free constraint
> \(E=0\).

*Proof.* A multiple of \(\Delta\) in \((-\Delta,\Delta)\) is \(0\).
\(\square\)

Trivial as stated; the content is the certified size of "small" at the
corner:

- \(\Delta>2^{A-74}\) (certified rational brackets on
  \(\varepsilon=\Delta/3^K\in(8.900\ldots,8.901\ldots)\times10^{-23}\)),
  and \(X^*<2^{74}\), so
  \[
  \Delta\;>\;(X^*)^{c^*},\qquad c^*=\Big\lfloor\frac{A-74}{74}\Big\rfloor
  =4\,404\,315\,619\,654\,350\,922\;\approx\;4.4\times10^{18},
  \]
  and \(c^*+1\) fails the coarse template comparison \(74c\le A-74\)
  (control-verified). \(c^*\) is the exponent this 74-bit template
  delivers, not a certified maximum: the finer bracket
  \(X^*<15\cdot2^{70}\) already gives \((X^*)^{c^*+1}<\Delta\), so the
  true maximal exponent exceeds \(c^*\) — every use below needs only
  "astronomically large", which \(c^*\) certifies.
- Consequently every instrument whose mod-\(\Delta\) content routes
  through expressions of magnitude \(<\Delta\) — in particular **any
  polynomial in window-bounded quantities** (orbit points, endpoint
  gaps, drifts, block counts) **satisfying the magnitude premise**: with
  \(N\) monomials, coefficients of absolute value \(\le B\), and degree
  \(d\), the instrument must certify \(N\,B\,(X^*)^{d}<\Delta\)
  (guaranteed for \(d<c^*\) whenever \(N B\le(X^*)^{c^*-d}\); degree
  alone does not bound magnitude — the constant polynomial \(E=\Delta\)
  has degree \(0\)) — is equivalent to a \(\Delta\)-free statement. Its entire strength lives in the
  polynomial/combinatorial system over the block data and a window
  integer: the counting instrument's native class. **Genuine
  \(\Delta\)-consumption must manipulate unreduced magnitudes
  \(\ge\Delta\)** (the exponential terms \(3^{K-\kappa_j}2^{P_j}\)
  themselves), where divisibility is no longer size-forced.

This is the second theorem-grade brick beside the collapse wall: the
collapse wall closes \(\mathbb Z\)-linear routes in the carries; the size
wall closes every small-expression route regardless of algebraic form. The
three recorded dead ends (2.11 terminal 3-adic, 2.12 m=2 complement, 2.13
branch (a)) sit in the intersection.

> **Count margin (no pigeonhole at any coarsening) — rung: candidate
> proof.** \(\#\{\text{corner words}\}=\binom{A}{K}\le2^{A\,H(K/A)}\) with
> \(H(1261/2000)<0.950288\) certified and \(K/A>1261/2000\) exact, so
> \[
> \#\{\text{corner words}\}\;\le\;\Delta\cdot2^{-1.6166\times10^{19}} .
> \]
> Pigeonhole cannot force two corner words into one residue class mod
> \(\Delta\) — over the full cell, let alone the admissible family. On
> the lead's admissible count (\(\approx2^{11279}\)) the birthday
> expectation of a residue collision is \(2^{22558-(A-74)}\approx0\)
> (heuristic, labeled as such): **the same margin that makes the door's
> equidistribution heuristic predict the kill makes residue-collision
> witnesses non-exhibitable.** The door's strength and the witness
> demand's unprovability are one number.

**Sign site and twin.** The dichotomy itself is sign-blind (a triviality
about divisibility and size). Its TEETH at the corner are \(\Delta>0\)
material: \(\Theta=3^K/\Delta\) sits under \(2^{74}\) because
\(\Delta>0\) at a convergent cell, which is what makes \(c^*\)
astronomical while the window stays tiny. On the \((11,7)\) twin,
\(|\Delta|=139\) is *smaller* than the window integers and the dichotomy
is toothless there — the wall's strength is corner-specific for a stated
sign-consuming reason. (R1/R2 are walls: they exclude no words, so the
exclusion-shaped anchor test and the twin-spend obligation do not fire.)

## The surviving class, exactly — rung: statement of scope

Unwalled after the above: instruments manipulating **unreduced exponential
magnitudes \(\ge\Delta\)** — equivalently, whose mod-\(\Delta\) statements
are not size-forced. Within it, the smallest named object is unchanged
from CONVERGE 2.13 open item 1: carry forms of \(S\)-degree \(\ge2\).
Bounded probe (rung: computational evidence + conjecture): on a
10-map \(q\)-shortcut test bed, 3,641 scale-matched degree-2 differences
show no super-cancellation (min relative gap \(5.4\times10^{-3}\)); the
probe also counts 2,309 exact equalities, whose classification is not
claimed — no committed engine compares orbit products, and factor pairs
with equal carry products but distinct start and end products exist
already at \(q=5\). Conjecture
(stated as such): window-forced smallness of a scale-matched quadratic
carry form demands orbit-point product coincidences — orbit data, not
\(\Delta\) arithmetic. On the congruence side that conjecture is now
superseded by theorem: the \(S\)-degree-\(\le2\) class is **DECIDED** —
see
[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/degree_two_carry_forms|the
degree-two decision page]] — no conditioning granularity yields a
mechanism, and the class's entire surviving \(\Delta\)-consumption is
pivot realizability of the LINEAR closure form (a small-residue
containment, the linear_form_kernel object). Closure is consumable
exactly once, and linearly, at every \(S\)-degree.

## Evidence

`evidence/carry_collapse/main.py` — 40 genuine closed words of the
\(q\)-shortcut family, all contiguous cyclic factors, all ordered factor
pairs (5,980,768 within-cycle ordered pairs, uncapped), the two
parity-cylinder decoders, rotation linearity, the terminal run law and
the block-regrouped product identity; four controls
(`shift-endpoint`, `swap-endpoints`, `twin-sign`, `alter-period`), the
last of which re-runs the whole collapse leg on a planted orbit and
flips the verdict; plus the kill-test regression over the door's four
recorded dead ends. Expected terminal line: `status=pass`.

`evidence/carry_collapse/resolution_addendum.py` — the addendum's engine:
injectivity exhaustive to length 18 with the decoder round-trip, the exact
coupling unit at cells (5,8)/(41,65)/(306,485) with the cell relation, the
certified corner brackets (\(\Theta\), \(\Delta>2^{A-74}\), the \(c^*\)
template comparison, the count margin), and the bounded degree-2 probe;
five verdict-flipping controls. Expected terminal line: `status=pass`.

Witness data: `evidence/carry_collapse/profile.json` and `profile_B.json`
— the two 184-block counting-admissible window-live corner profiles of the
2.13 attack record (exact block data; totals hit the corner cell, terminal
suffix \((1^{48}0^{30})^2\), minimum R1 margin numerator
3444377820496411293106, minimum proper-prefix drift numerator
245875282659861121781 over \(q_{42}\), normalized sums in
\((1, 25322779/18743296]\)). Verified this iteration by two independent
engines (chain record); a standalone in-corpus checker for the profile
invariants is a named evidence debt on the
[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/full_modulus_exponential_congruence/_index|full_modulus lead]].
