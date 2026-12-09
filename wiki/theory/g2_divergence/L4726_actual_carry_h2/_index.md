---
name: theory/g2_divergence/L4726_actual_carry_h2
title: Actual carry absorption and bounded-excess H2 transfer
desc: A persistent subunit integer carry forces merging; bounded excess transfers general H2, and a nonmerging bounded normalized carry bounds the original halving exponents.
tags: []
sources: []
id: L4726
statement: >-
  Let x_j,y_j be the actual accelerated odd-state histories of two fixed
  positive odd integers for 3x+1. Put a_j=v2(3x_j+1), e_j=v2(3y_j+1).
  Suppose for all j there are integers s_j,K_j>=0 with
  y_j=2^s_j*x_j+K_j and s_(j+1)=s_j+a_j-e_j, and put q_j=K_j/2^s_j.
  If q_j<1 at any j, the matched histories eventually merge.
  If in addition q_j<C for a fixed integer C>=2 and s_j<=S for a fixed
  integer S>=0, then either the histories merge or all original shortcut
  odd-run depths are at most H and all companion depths at most (S+1)H,
  where H is the least integer with 3^H>=2^H*(1+2^S*(C-1)).
  Consequently bounded-excess coupling transfers cofinal bounded-depth
  present-dominated times from the original to the companion.
  Without any bound on s_j, a nonmerging persistent coupling with q_j<C
  satisfies 2^a_j<3C for every j. Thus unbounded original a_j force a merge.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:29:00Z
updated: 2026-12-09T08:08:24Z
---

# Actual carry absorption and bounded-excess H2 transfer

[[theory/g2_divergence/_index|..]]

***

**Standing.** Complete author-recorded proof, tier 0, with exact finite
checks. No independent verification or proof of L528 is asserted.

The shortcut map is T(x)=(3x+1)/2 at odd x and x/2 at even x.
Its depth d_t is the number of consecutive odd states beginning at t,
zero at an even state. A time t is present-dominated (pd) if
3d_(t+h)-2h<=3d_t for every h>=0. H2 means a cofinal set of pd times
with a common finite depth bound. The accelerated histories omit even
states; a depth-d odd run contains d-1 consecutive a_j=1 transitions
and ends with a_j>=2. A finite initial prefix does not affect H2.

## Exact recurrence

Substituting y=2^s x+K into the two accelerated steps gives

$$2^{e_j}K_{j+1}=3K_j-2^{s_j}+1,\qquad
q_{j+1}=\frac{3q_j-1+2^{-s_j}}{2^{a_j}}. \tag{1}$$

The proof retains the same two ordinary positive integer sources at
every index. It does not infer these hypotheses from a path in a formal
carry graph or from a sequence of finite lifts.

## Subunit absorption

Suppose q_j<1. If s_j=0, integer K_j<1 is zero, so the states merge.
Otherwise integrality gives K_j<=2^{s_j}-1 and q_j<=1-2^{-s_j}.
Equation (1) and persistent nonnegativity imply

$$0\le q_{j+1}\le \frac{2q_j}{2^{a_j}}\le q_j;
\qquad a_j\ge2\ \Longrightarrow\ q_{j+1}\le q_j/2. \tag{2}$$

If the pair never merges, every subsequent s is at least one: a
subunit carry at s=0 already forces equality. Nonnegativity of the
next carry requires

$$q_j\ge \frac{1-2^{-s_j}}3\ge\frac16. \tag{3}$$

The original accelerated history has infinitely many a_j>=2. Otherwise
some fixed ordinary positive state X starts an infinite all-a=1 tail,
and after h odd transitions

$$x_h+1=(3/2)^h(X+1).$$

Integrality would force 2^h to divide the same positive integer X+1
for every h, which is impossible. Infinitely many halvings in (2)
contradict (3). Therefore s=K=0 is reached and actual determinism keeps
the matched states equal thereafter.

This is conditional on persistence. A finite pair can instead leave
s>=0 or K>=0. In particular, the theorem does not claim that every
initial subunit carry merges. Its contrapositive gives q_j>=1 at
every index of a nonmerging persistent pair.

## Bounded excess forces bounded depths unless the pair merges

Assume the pair never merges, s_j<=S and q_j<C. Put r_j=q_j-1>=0.
On an original exponent-one step, equation (1) gives

$$r_{j+1}=\frac32r_j+2^{-s_j-1}
          \ge\frac32r_j+2^{-S-1}.$$

After h consecutive such steps,

$$r_{j+h}\ge 2^{-S}((3/2)^h-1).$$

Since r<C-1, necessarily

$$ (3/2)^h<1+2^S(C-1). \tag{4}$$

Thus h<H and every original odd-run depth is at most H.

During a companion exponent-one run, s increases by a-1. Because
0<=s<=S, at most S original exponents a>=2 occur in that run. They
separate at most S+1 strings of a=1, each of length at most H-1.
The companion exponent-one run has length at most
(S+1)(H-1)+S=(S+1)H-1, so its odd-run depth is at most (S+1)H.

Any globally bounded depth sequence has H2. Beyond any t, the integer
score 3d_u-2u tends to minus infinity and hence attains a maximum.
A maximizing u is pd, with the same depth bound; choosing t arbitrarily
large gives cofinality. Thus a nonmerging bounded-excess pair has H2
on both sides. If the pair merges, the companion inherits the original's
H2 through the common tail. This proves the asserted transfer.

In particular, a source with unbounded shortcut depths cannot have a
nonmerging persistent coupling with both bounded excess and bounded
normalized carry. This alternative does not supply such a coupling.

## Unbounded original halving exponents force a merge

Now drop the bound on s, retain q<C, and assume the pair never merges.
Subunit absorption gives q_j,q_(j+1)>=1, so (1) yields

$$2^{a_j}\le 2^{a_j}q_{j+1}
 =3q_j-1+2^{-s_j}\le3q_j<3C. \tag{5}$$

For C=5 this says a_j<=3. Its contrapositive proves the merge claim
when the a_j are unbounded. The a_j measure halving runs; shortcut
depths instead measure consecutive exponent-one transitions. These
are different boundedness conditions.

## Controls, integrality and use

For odd multiplier A and offset b, the recurrence is

$$2^eK'=AK-b(2^s-1),\qquad
q'=\frac{Aq-b+b2^{-s}}{2^a}.$$

Both controls invalidate the subunit invariant on actual states.
Start at x=1,y=7,s=2,K=3, hence q=3/4. For both 3x-1 and 5x+1,
a=1,e=2 and s'=1,K'=3, hence q'=3/2. Their next pairs are (1,5)
and (3,9), respectively. The signed 5,7 cycle survives; no quinary
divergence exclusion follows. The ternary proof uses both integer
K<2^s and the impossibility of an all-one tail for one fixed ordinary
positive X, not merely positivity in the real or 2-adic setting.

Combined with
[[theory/g2_divergence/L4725_persistent_carry_potential/_index|L4725's divergence and potential transport]],
this theorem removes the separate H2 hypothesis for a supplied
bounded-excess companion. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/carry_transfer/_index|fully priced supplier construction]]
retains the missing occurrence statement and exact finite failures.
General H2 transfer with unbounded excess and bounded original a_j
remains open, as does the useful-companion supplier in every case.

[[theory/g2_divergence/L4727_signed_carry_transport/_index|Signed bounded-scale transport]]
extends the H2 conclusion to bounded signed normalized carries with
arbitrary orientation changes. It uses a centered-carry lattice and
future-envelope comparison rather than this nonnegative absorption
argument; it does not supply the missing ordinary companion.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/carry_transfer/evidence/_index|finite evidence]]
checks (1)--(5) on declared graphs and actual sources, together with
controls. The infinite conclusions rest on the proof above, not the census.

## Roadmap

The stated subunit carry merging, bounded-excess H2 transfer, and halving-exponent bound are closed at author standing (tier 0; no independent review or Lean formalization). Extending H2 transfer to unbounded excess and constructing a useful ordinary companion in [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/carry_transfer/_index|the carry-transfer sketch]] remain open.
