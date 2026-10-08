---
name: research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/full_modulus_exponential_congruence
desc: |
  Open lead: the corner closure demand restated as an m-term
  two-parameter exponential congruence in (Z/Delta)^*, with the cell
  relation u^K 2^(A-K) = 1. Lies outside both the fixed-conductor
  wall and the interval-cover certificate floor; m = 1 dies by the size
  relation, m = 2 at candidate rung by the two-block complement
  identity. Working form: the exact m-term integer lift on the (x+1)
  side (92 terms at the corner). The successor object for map gap g1's
  mod-Delta residue half. Tier 0.
tags: []
sources: []
research_state: candidate
review_status: needs_update
created: 2026-07-31T00:38:52Z
updated: 2026-10-07T20:32:54Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/full_modulus_exponential_congruence

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/full_modulus_exponential_congruence/evidence/_index|evidence/]]: Evidence attached to the full-modulus exponential-congruence lead.
The lead's author engines live at the corner_window door's
evidence/full_modulus_m2/; this tree holds the lead's verification
legs under verify/.

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/full_modulus_exponential_congruence/verification_record|verification_record]]: Non-author adversarial disposition for this lead's m = 2 kill
(harness preserved at evidence/verify/m2_kill_adjacent_rescope/, frozen on
2026-07-31) — refuted-as-stated on one prose surface (largest start vs
largest valuation), with the exact m = 2 complement identity, oddpart
reading, valuation cap, exponent envelope, small-cell census, and twin
fence all surviving independent reconstruction; repair shape recorded, NOT
executed here. No tier is asserted.

***

**Status: open.** A **lead**, not a claim: the identity is proved
(candidate rung), the kill is untouched. **Tier: 0.**

## The identity — rung: candidate proof

Let \(u\equiv2\cdot3^{-1}\pmod\Delta\) (3 is invertible since
\(\Delta\equiv(-1)^A\pmod3\)). For an m-block cycle word with odd runs \(k_j\),
even runs \(e_j\), and partial sums \(F_j=\sum_{l<j}e_l\),
\(I_j=1+\sum_{l<j}k_l\), the closure demand \(\Delta\mid S(w)\) is equivalent to

\[
\sum_{j=1}^{m}2^{F_j}\,u^{\,I_j-1}\bigl(u^{k_j}-1\bigr)\equiv0\pmod{\Delta},
\]

and the cell satisfies \(u^{K}2^{A-K}\equiv1\pmod\Delta\).

*Proof.* \(S=\sum_{i=1}^{K}3^{K-i}2^{s_{i-1}}=3^{K-1}\sum_iu^{i-1}2^{E_{i-1}}\)
with \(E_{i-1}\) the even-step count before the \(i\)-th odd letter, constant
\(=F_j\) across block \(j\)'s odd run. Summing each run geometrically in \(u\)
and clearing \(u-1\equiv-3^{-1}\) gives the form. The relation is
\(u^K2^{A-K}\equiv2^A3^{-K}\equiv1\) from \(2^A\equiv3^K\). \(\square\)

## The m = 1 instance is already killed — rung: candidate proof

At \(m=1\) (a single block: \(K\) odd steps then \(A-K\) even steps) the
congruence reads \(u^{K}\equiv1\pmod\Delta\), which by the cell relation is
equivalent to \(2^{A-K}\equiv1\pmod\Delta\). But \(1<2^{A-K}<\Delta\) at the
corner cell — \(A-K=120287136981023372109\) against
\(\log_2\Delta=325919355854421968291.7495\ldots\) — so the congruence fails
outright and **no \(m=1\) corner word closes.** It is the size relation doing
the work at the full modulus, not at a conductor: exactly the consumption mode
this lead exists for. It does not extend to \(m\ge2\) as written (the
two-term sum can cancel); extending it is the pose, not a corollary.

## The m = 2 instance is killed — rung: candidate proof, conditional on the window

For \(w=1^a0^e1^b0^f\) (\(a,b,e,f\ge1\), \(a+b=K\), \(e+f=L\)) whose fixed
point \(x=S(w)/\Delta\) is a positive integer in \((t_0,X^*]\) and is the
least element of its cycle: no such \(w\) exists. With
\(S=3^K+2^a3^b(2^e-1)-2^{K+e}\) and \(R=2^{a+f}(2^e-1)+3^a(2^f-1)\), the
exact complement identity \(3^bR-2^fS=\Delta\) holds, closure forces
\(\Delta\mid R\), the run law gives \(a=v_2(x+1)\le72\) (the largest
admissible first-block valuation is 72, attained only at odd cofactor 3,
\(x+1=3\cdot2^{72}\); \(a=73\) admits no odd cofactor in the window) and
the least-start lemma gives \(e\le a\),
so \(0<R<2^{L+147}\), while
\(\Delta=3^K/\Theta>3^K/2^{74}>2^{K-74}\ge2^{L+147}\)
(\(\Theta<2^{74}\); \(K-L=85345081892375224147\ge221\)). Contradiction.

**What the mechanism actually is.** On closure
\(R=\Delta\cdot\mathrm{oddpart}(y+1)\) identically (\(y\) the other block
start), so \(\Delta\mid R\) is trivially true and \(R<\Delta\) is
literally \(y+1<2^{v_2(y+1)}\) — impossible by definition. Stripped of the
complement machinery the argument is
\(K=v_2(x+1)+v_2(y+1)\le\log_2(x+1)+\log_2(y+1)\), both terms far too
small: the \(+1\) run law re-encoded, not a second full-modulus lift. Any
quote of the cofactor-quotient identity must carry its coverage: exactly
one positive integral two-block closure exists across all cells
\(K,L\in[2,14]\) (the \(\{1,2\}\) double at \((K,A)=(2,4)\); 7,014-word
sweep), so the identity's machine evidence rests on one instance plus the
algebraic derivation.

**Standing.** The conclusion is implied by the stronger in-tree
[[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119]] (\(m\le91\), tier 0)
and by the run-length count of
[[research/g0_cycles/hercher_ladder_stall_l119/leads/unconditional_corner_m_floor/_index|the
unconditional_corner_m_floor lead]], which kills every \(m\le91\) at the
cell with no complement machinery and stops at exactly \(m=92\) for the
measured reason recorded on the door's fourth amendment. It excludes no live
window minimum and lowers no finishing cost: a lead-level conditional
theorem, not a reduction of the door's demand. Since the verification pass,
the valuation-cap parenthetical above has been restated from largest start
to largest valuation, the repair shape the
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/full_modulus_exponential_congruence/verification_record|verification
record]] names (\(X^*+1>3\cdot2^{72}\) is an even start of valuation one).

**Residual identities worth keeping** (bespoke to this decomposition;
machine-checked): the tail-defect family — \(D(Q)=S(Q)-(3^b-2^b)\ge0\)
with equality iff the tail is a single block, the concatenation identity
\(S(w)=3^b(3^a-2^a)+2^{a+e}S(Q)\), the defect identity
\(3^bR_0+2^{a+L}D(Q)-2^fS(w)=\Delta\), and the two-block-tail closed form
\(D(Q)=2^c(3^d-2^d)(2^g-1)\). A successor pose on this lead should NOT
route through a \(D(Q)\) omission theorem: the counting instrument
dominates that route below \(m=92\) and saturates there.

**Twin spend.** The kill consumes \(\Delta>0\) twice (\(a=v_2(x+1)\);
\(\Theta<x<2^{74}\Rightarrow\Delta>2^{K-74}\)). On the \((11,7)\)
\(\Delta=-139\) twin cell the run law is \(v_2(x-1)\), and at the
17-cycle's minimum split \((a,e,b,f)=(4,1,3,3)\) the plus-form values are
\(S=2363=17\cdot139\), \(R=695=5\cdot139\) — so \(139\mid R\) and the
sign-blind divisibility kill is false there; the twin instead satisfies
the mirrored product \(\Pi_j(1-\varepsilon_j)=2^A/3^K\) (exactly
\(2048/2187\)). Verbatim transport is pre-killed, as the door's twin-spend
obligation demands.

## The exact integer lift on the (x+1) side — a working form, not a result

With block data \((k_1,e_1,\dots,k_m,e_m)\) read from the minimum,
\(\kappa_j=k_1+\dots+k_j\), \(P_j=\kappa_j+(e_1+\dots+e_j)\), \(P_0=0\):

\[
\Delta\,(x+1)\;=\;\sum_{j=1}^{m}3^{K-\kappa_j}\,\bigl(2^{P_j}-2^{P_{j-1}+k_j}\bigr),
\]

an exact identity in pure word data, every term positive — \(L2\)'s carry
regrouped from one term per odd element (\(2.06\times10^{20}\) at the
corner) to one term per block (92 at the corner), sitting on \(x+1\), the
quantity the run law controls. Normalized by \(2^A\) it reads
\(\sum_j(1-2^{-e_j})2^{D_j}=(x+1)/(\Theta+1)\in(1,1.5340]\) at the corner
(\(D_j\) the drift remaining after position \(P_j\)) — the window's one
bit written as a sum of \(m\) word-determined terms. It proves nothing
\(L2\) does not; it is filed as the ergonomic form any sieve or
integrality test on this lead should be written against. The \(m=2\)
instance renders the two-block kill a two-line size comparison.

## Why it is the successor object

The corner kill becomes: *no admissible 92-term two-parameter exponential sum
vanishes mod \(\Delta\)*. The word's \(3.26\times10^{20}\) letters are replaced
by **184 exponents in one multiplicative group** \((\mathbb Z/\Delta)^\times\),
coupled only through \(u^{K}2^{A-K}\equiv1\).

- It is **not** a fixed-conductor statement — no proper divisor of \(\Delta\)
  appears — so the door's fixed-conductor wall (second amendment, part 3)
  does not reach it.
- It is **not** a covering statement, so the interval-closure certificate floor (Lemma
  C+D of
  [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/block_compression|block_compression]],
  itself conditional on a finite-net transfer by the door's third amendment)
  does not reach it either.
- It is where the chart's rank-2 door ("genuinely new arithmetic consuming
  \(\Delta=2^A-3^K>0\)") would have to live, and where the classical machinery
  on vanishing exponential sums applies.

The heuristic that says it should be provable: the admissible class has
\(\approx2^{11279}\) members against a modulus of \(\log_2\Delta\approx
A-73.25\), so the expected number of vanishing sums is
\(2^{11279-3.26\times10^{20}}\).

**Twin-spend obligation, inherited from the author-side audit:** any kill
content posed on this lead must fail on the \((11,7)\) \(\Delta=-139\) cell
and the 17-cycle's rotations for a stated sign-consuming reason. The m=1 kill
already spends the sign correctly (it consumes \(1<2^{A-K}<\Delta\), which is
\(\Delta>0\) material); the \(m\ge2\) pose must keep that discipline.

## Runnable check

```sh
python3 ../../evidence/block_compression/full_modulus_congruence.py
```

Prints `RESULT PASS` with `congruence form matches the direct integer S on
252568 words, mismatches=0` — the identity verified against the direct integer
\(S\) as both an iff and an exact value match, over the cells (5,8), (41,65),
(306,485) and (15601,24727), the last with a 24,712-bit \(\Delta\), plus
\(u^K2^{A-K}\equiv1\) at each.

For the m = 2 kill (output directory = your own scratch):

```sh
python3 ../../evidence/full_modulus_m2/run_all.py /tmp/full_modulus_m2_check
```

Expected terminal line: `AGGREGATE RESULT PASS` (3,025 identity rows, 8,281
independent rows, 2,701 corner pairs, 46,539 schema words, 7 twin rotations,
4 planted controls rejected).

## The third dead end, and the corrected walling form

**The boundary/determinant route is DEAD, by theorem.** The periodic-suffix
concatenation identity \(dS(w)-s\Delta=3^{rK(P)}(dS(Q)-sD(Q))\) (for
\(w=QP^r\)) appears to force \(\Delta\) to divide a window-bounded positive
bracket; it does not consume \(\Delta\): the \(\Delta\)-canceled quotient
is exactly a local endpoint gap, and the surviving divisibility
\(3^{rK(P)}\mid dx-s\) is the terminal 3-adic parity cylinder — a
fixed-conductor enumeration (conductor \(3^{rK(P)}\)), the class the door's
second amendment already walls. Proof, generalization to every
\(\mathbb Z\)-linear carry functional, the \(n_0=46\) cost bound, and the
\(r=1\) HIT exhibit: the
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/carry_collapse|carry_collapse]]
wall page (the terminal 3-adic collapse, the \(m=2\) complement, and this
route are one object there — three re-encodings of the same collapse).

**The exclusion clause was nonetheless met (witness note).** The route does
exclude a named nonempty sub-family the counting instrument does not reach:
corner words with terminal factor \(P^r\), \(D(P)>0\),
\(D(P)X^*<3^{rK(P)}\) — nonempty at the counting/window level by two exact
184-block, counting-admissible, least-rotation, window-live profiles ending
in \((1^{48}0^{30})^2\) (witness data
`../../evidence/carry_collapse/profile.json`, `profile_B.json`; minimum R1
margin numerator 3444377820496411293106, minimum proper-prefix drift
numerator 245875282659861121781 over \(q_{42}\), normalized sums in
\((1,25322779/18743296]\subset(1,3/2)\); rung: candidate proof for the
rational inequalities, computational evidence for the profiles). The
exclusion is measure-zero (it fixes the last \(rK(P)\) odd letters exactly)
and its mechanism is the enumeration above — a shape lesson, not a
cost reduction. A standalone in-corpus checker for the profile invariants is an
open evidence debt of this lead.

**The walling bar for this lead is corrected.** A wall of the form
"witness pairs the congruence-plus-window coupling cannot separate" is
unprovable because false: the coupling residue is the fixed unit
\(-3^{-K}S(w)\bmod\Delta\) and \(S\) is injective on the cell, so the
coupling separates every pair (carry_collapse, coupling faithfulness).
Walls on this lead take the proof-route form — name an argument class,
prove it reduces. Closed so far: every \(\mathbb Z\)-linear carry
functional (collapse wall); every small-expression route — any instrument
whose mod-\(\Delta\) content routes through magnitudes \(<\Delta\), in
particular any polynomial of degree \(<c^*=4404315619654350922\) in
window-bounded quantities (size wall); per-word cylinder enumerations
(\(n_0=46\) cost bound). **Pre-filter for every future pose here: the
carry_collapse kill test** (\(S\)-degree \(\le1\) ⟹ pre-killed; one-sided).
The surviving demand is arithmetic on unreduced exponential magnitudes
\(\ge\Delta\); smallest named open object: carry forms of \(S\)-degree
\(\ge2\).
