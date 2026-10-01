---
name: research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/bridge_obligations
title: Priced bridge obligations for the live market rows
desc: |
  Tier-0 bridge obligations for the market's live rows (ABC-RAD,
  PADIC-PREFIX, GRH-ARTIN, ESS-EFFECTIVE): each names its target ladder,
  the input the hypothesis actually supplies, the open bridges with their
  sign-sites, a first increment, and the kill condition. Future
  obligations only; they inform and support no current claim.
tags: []
sources: []
created: 2026-07-30T05:25:41Z
updated: 2026-07-30T05:25:41Z
---

# Priced bridge obligations for the live market rows

***

These are Tier-0 future obligations.  They inform; they support no current
claim.  Each names a target ladder, exact quantifiers, first increment, and
kill condition.

**Target-ladder note (ABC-RAD, GRH-ARTIN).**  The named L568
`dlog_avoidance_count` lead is, by its own face, a pre-probe copy that
points to the probed copy on L419's ladder — and L419 reads
refuted in the live ledger.  These obligations are stated against the L568
copy's statement (the reformulation itself, which is conductor-side and
does not consume L419's reduction); wherever that stale pointer is
repaired to, the obligations follow the live probed copy.

## ABC-RAD — target: L568 `dlog_avoidance_count`

**Input actually supplied.**  Under abc, every positive conductor
\(D=2^E-3^k\) satisfies

\[
\operatorname{rad}D\ge
{1\over6}(2^E/K_\epsilon)^{1/(1+\epsilon)}.
\]

Equivalently, since \(D<2^E\), its squarefull excess obeys
\[
D/\operatorname{rad}D
<6K_\epsilon^{1/(1+\epsilon)}2^{E\epsilon/(1+\epsilon)}.
\]

**Bridge 1: RAD-DIVISOR/ORDER.**  From that lower bound alone, prove a
uniform statement on the *actual* prime divisors of every wall-relevant
conductor: either

1. a divisor \(p\mid D\) in a stated size range with
   \(\operatorname{ord}_p(2)\ge p^\theta\) and bounded index; or
2. enough explicitly controlled coprime divisors that the intersection of
   the PRUNE quotient conditions has growing modulus or empties a lane.

A lower bound on \(\operatorname{rad}D\) is not this theorem: the radical may
be carried by primes with useless orders, and it gives no factorization.

**Bridge 2: RAD-POSITION.**  Retaining the divisors from Bridge 1, prove
that the exceptional small-element discrete logs avoid every
wall-relevant *anchored* window, per rung and sign.  Cardinality or order
alone permits all exceptions to occupy the target window.

**Sign-site.**  Bridge 2 must identify the section recurrence's odd-state
carry and hence the \(+1\); the abc input and Bridge 1 are twin-blind.

**First increment.**  Prove RAD-DIVISOR/ORDER on one certified infinite
subfamily of convergent conductors, not on a density-one set of unrelated
integers.

**Kill.**  A construction of infinitely many admissible conductors meeting
the abc radical bound while all prime factors have uncontrolled/small
base-2 order kills the radical-to-order inference.  Failure to anchor the
dlogs kills the full route even if Bridge 1 survives.

**Direction.**  Two open problems after abc; weaker-but-informative, not a
Collatz reduction.

## PADIC-PREFIX — target: L568 `gap_cost_dlog_law`

**Input actually supplied.**  For every internal zero run and its exact moving
prefix \(m\), Bugeaud--Laurent Theorem 3 (or LTE in the dependent case)
gives the explicit cap (4) in `market_proofs.md` on
\(j+r=v_2(3^dm-1)\).

**Bridge: PREFIX-HEIGHT/OFFSET-ELIMINATION.**  Prove, for prefixes selected
by the Collatz anchor schedule rather than arbitrary \(2\)-adic prefixes,
one of:

1. an independent relation bounding the offset \(j\) by a displayed
   polylogarithmic (or otherwise front-sufficient) function of \(d\) and
   the contemporaneous clearance; or
2. a sharper \(2\)-adic theorem whose RHS does not carry the moving
   coefficient height with coefficient exceeding the left-side \(j\).

For a general internal run the bracketing bit gives the opposite ground
truth, \(2^{j-1}\le m<2^j\); therefore the bridge must use the
Collatz-conditioned schedule and cannot be a formal manipulation of the
published inequality.

**Sign-site.**  Already engaged: \(-1\) in \(3^dm-1\), identified with the
\(-1\) in the positive carry \(2^g-1\).

**First increment.**  Establish an offset bound on one
divergence-conditioned anchor family and insert it into (4) with constants;
a further unconstrained inverse-residue census is not an increment.

**Kill.**  If the selected anchor family realizes offsets \(j\) unbounded
relative to every usable function of \(d\) while its prefixes have
\(\log m\asymp j\), the published two-log carrier remains quantitatively
inert on that family.

**Direction.**  The imported theorem is a live per-prefix fragment; one
open bridge remains before an offset-uniform zero-run law, and further
front transfer remains before L315.

## GRH-ARTIN — target: L568 `dlog_avoidance_count`

**Input actually supplied.**  Dedekind-zeta GRH in Hooley's family gives a
positive-density set \(\mathcal A_2\) of primes with
\(\operatorname{ord}_p(2)=p-1\).  Ordinary RH alone supplies no such
statement and contributes nothing on this row.

**Bridge 1: THIN-ARTIN.**  Prove that every sufficiently advanced
wall-relevant conductor, or at least a specified infinite subsequence
sufficient for the front's transfer, has a prime divisor in
\(\mathcal A_2\).  Positive density among all primes gives no such result
for a prescribed thin sequence.

**Bridge 2: CRT-ORDER.**  For the actual composite conductor \(D\), transfer
the good prime-factor order into a lower bound on
\(\operatorname{ord}_D(2)\) and an upper bound on
\([(\mathbb Z/D\mathbb Z)^\times:\langle2\rangle]\), with every CRT and
prime-power loss explicit.  One good factor alone need not control the
global index.

**Bridge 3: DL-POSITION.**  Place the small-element dlogs outside the
wall-relevant anchored windows.  Neither GRH nor Artin density gives this
position statement.

**Sign-site.**  Only Bridge 3 can consume \(+1\), through the carry-selected
window.  The reservoir and CRT statements are twin-blind.

**First increment.**  THIN-ARTIN for one infinite certified rung
subsequence, with the factor \(p\mid D\) part of the theorem rather than an
empirical factorization list.

**Kill.**  An infinite admissible rung subfamily whose prime divisors avoid
\(\mathcal A_2\), or a proof that the front requires all rungs while the
bridge supplies only an unusable subsequence, kills the route.

**Direction.**  GRH plus three additional open bridges; weaker-than-needed
until all are proved.

## ESS-EFFECTIVE — target: L580's bounded-bank ladder

**Input already obtained (candidate proof).**  For fixed \(M,K\), the
number of low-bank endpoint pairs on a divergent positive orbit has the
explicit global bound (7) in `market_proofs.md`.

**Bridge 1: HEIGHT-CUTOFF.**  Bound the heights/exponents of every
nondegenerate solution of the normalized \(2W+1\)-variable equations,
uniformly in endpoint coefficients \(m_0,m_W\le M\).  ESS bounds the number
of solutions, not where they occur.  A two-variable Győry--Yu citation does
not discharge this multi-term obligation.

**Bridge 2: MOVING-BANK.**  Make the resulting cutoff usable when \(M\) and
the hop budget \(K\) move with the contemporaneous clearance \(Q\).  A
fixed-\((M,K)\) explicit integer is not uniform merely because it is
written down.

**Bridge 3: PD-TRANSFER.**  Transfer the all-anchor count/cutoff into the
front's pd substream or its exact tower event without assuming density or
bounded return gaps.

**Sign-site.**  The candidate count already consumes the positive
Mersenne carry \(2^g-1\) through L580's nondegeneracy.  Each subsequent
bridge must retain those signed terms; a coefficient-free count is
pre-killed.

**First increment.**  HEIGHT-CUTOFF for \(W=1\), fixed odd
\((m,m')\), with a displayed bound in \(m,m'\).  This is a genuine
three-variable unit equation; solving only \(x+y=1\) is not enough.  On the
slice where \(m'/m\) is a power of \(3\) this increment is discharged —
more strongly than asked (complete solution sets, and emptiness on a
divergent orbit for both banks \(\le15\)) — by L580's
`two_completion_bank_pinch` lead; the general \((m,m')\) cell needs
explicit three-log constants and remains open there.

**Kill.**  If the best explicit height estimate grows faster than the
front's clearance for every admissible moving \(M(Q),K(Q)\), the effective
route is quantitatively inert even though the count theorem remains true.

**Direction.**  The count is a strict quantitative strengthening of L580's
fixed-bank finiteness; the three bridges remain weaker-than-needed for
L315.
