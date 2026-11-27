---
name: research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/bridge_obligations
title: Priced bridge obligations for the live market rows
desc: |
  Tier-0 bridge obligations for the market's live rows (ABC-RAD,
  PADIC-PREFIX, ESS-EFFECTIVE) and for the GRH-ARTIN row, killed for
  L568's every-rung target: each names its target ladder,
  the input the hypothesis actually supplies, the open bridges with their
  sign-sites, a first increment, and the kill condition. Future
  obligations only; they inform and support no current claim.
tags: []
sources: []
created: 2026-07-30T05:25:41Z
updated: 2026-11-25T15:17:23Z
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
prefix \(m\), Bugeaud--Laurent Theorem 3 gives the explicit cap (4) in
`market_proofs.md` on \(j+r=v_2(3^dm-1)\), and LTE gives its exact value
(5) in the dependent case \(m=3^t\).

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

**Label.**  The row keeps its original name for continuity with
`market_table.md` and the lead page.  The hypothesis the name recalls is
the generalized Riemann hypothesis that Hooley's theorem assumes: the Riemann hypothesis for the Dedekind
zeta functions of the Kummer fields \(\mathbb Q(\zeta_n,2^{1/n})\), \(n\)
squarefree, not the Riemann hypothesis for Dirichlet \(L\)-functions.  It
is confined to the density clause below.  A reference Lean form of it is
[[../library/mccorvie_2026_lean_formalization_masullo_music_primes/dedekind_zeta_zeros_on_line|the definition DedekindZetaZerosOnLine of a community Lean formalization of Masullo's manuscript]],
a statement and not a proved result: Hooley's hypothesis is its restriction
to the fields \(\mathbb Q(\zeta_n,2^{1/n})\), \(n\) squarefree, and the
index-two variant below its restriction to
\(\mathbb Q(\zeta_{2n},2^{1/(2n)})\), \(n\) squarefree (the corpus's
reading, not independently reviewed).

**Input actually supplied.**  Let \(\mathcal A_2\) be the set of primes
\(p\) with \(\operatorname{ord}_p(2)=p-1\).  Unconditionally, by
[[../library/openai_2026_primitive_roots_every_admissible_integer_base/theorem_1_1|Theorem 1.1 of the release preprint on primitive roots for every admissible base]]
(an unrefereed manuscript: claims checked, proof not verified, and its
prime construction takes a marked Type II estimate from a companion
release preprint), there are constants \(c>0\) and \(x_0\) such that every
open dyadic interval \((x,2x)\) with \(x\ge x_0\) contains at least
\(c\,x/(\log x)^2\) primes of \(\mathcal A_2\); the paper states that the
constants for base 2 are absolute but displays no value.  Hooley's
hypothesis, the Riemann hypothesis for the Dedekind zeta functions of the
Kummer fields \(\mathbb Q(\zeta_n,2^{1/n})\) with \(n\) squarefree, is
needed only for the stronger statement that \(\mathcal A_2\) has positive
relative density among the primes (Artin's asymptotic).  None of the three
bridges consumes density, so the row's premise is the thin supply the
preprint claims unconditionally (claims checked, proof not verified).
Neither the Riemann Hypothesis nor the Riemann hypothesis for Dirichlet
\(L\)-functions supplies Hooley's hypothesis, although both are theorems
([[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the Lean development whose theorems the corpus takes on the public verification record]]):
they give it only for \(n=1,2\), since
\(\zeta_{\mathbb Q(\sqrt2)}(s)=\zeta(s)L(s,\chi_8)\).  For \(n\) with an
odd prime factor \(l\) the field contains
\(K_l=\mathbb Q(\zeta_l,2^{1/l})\), and
\(\zeta_{K_l}(s)=\zeta_{\mathbb Q(\zeta_l)}(s)L(s,\rho_l)^{l-1}\) with
\(\rho_l\) irreducible of degree \(l-1\), a factor that is not a product
of Dirichlet \(L\)-functions.  No residue-class count can stand in for
it: the largest subfield of \(K_l\) abelian over \(\mathbb Q\) is
\(\mathbb Q(\zeta_l)\), so within the classes \(p\equiv1\pmod l\) no
congruence on \(p\) decides whether 2 is an \(l\)-th power residue
(`source_notes.md`, Hooley, which also records what
the theorems do reach on orders of 2 and 3).  They contribute nothing on
this row.

**Bridge 1: THIN-ARTIN.**  Prove that every sufficiently advanced
wall-relevant conductor, or at least a specified infinite subsequence
sufficient for the front's transfer, has a prime divisor in
\(\mathcal A_2\).  A count of primes in dyadic intervals, like a positive
density among all primes, gives no such result for a prescribed thin
sequence.  *Parity narrowing, from the corpus's own
[[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73 (vi)]]
(tier 0):* for every prime \(p\mid 2^E-3^k\), \((2|p)^E=(3|p)^k\); on a
rung with \(E\) odd and \(k\) even this forces \((2|p)=1\), so
\(\operatorname{ord}_p(2)\) divides \((p-1)/2\) and no prime divisor of
the rung lies in \(\mathcal A_2\).  The pinned \((19,12)\) rung is such a
rung: \(|2^{19}-3^{12}|=7153=23\cdot311\), both primes
\(\equiv7\pmod 8\), with \(\operatorname{ord}_{23}(2)=11\) and
\(\operatorname{ord}_{311}(2)=155\), index 2 at each; so is the corner
cell of the conductor barrenness lead (\(K\) even, \(A\) odd).  When
\(\gcd(E,k)=1\), as at every convergent rung, \(k\) even forces \(E\) odd,
so the subsequence THIN-ARTIN names must consist of odd-\(k\) rungs; rungs
with \(E\) and \(k\) both even are not excluded by (vi), but they are not
coprime, so they are not ladder rungs and the front excludes them.

**Bridge 2: CRT-ORDER.**  For the actual composite conductor \(D\), transfer
the good prime-factor order into a lower bound on
\(\operatorname{ord}_D(2)\) and an upper bound on
\([(\mathbb Z/D\mathbb Z)^\times:\langle2\rangle]\), with every CRT and
prime-power loss explicit.  One good factor alone need not control the
global index.

**Bridge 3: DL-POSITION.**  Place the small-element dlogs outside the
wall-relevant anchored windows.  Neither the reservoir nor Artin density
gives this position statement.

**Sign-site.**  Only Bridge 3 can consume \(+1\), through the carry-selected
window.  The reservoir and CRT statements are twin-blind.

**First increment.**  THIN-ARTIN for one infinite certified subsequence of
odd-\(k\) rungs, with the factor \(p\mid D\) part of the theorem rather
than an empirical factorization list; an increment only toward a target
that needs no \(E\)-odd, \(k\)-even rung, which the Kill below shows
L568's every-rung target is not.

**Kill (met for the every-rung target).**  The parity narrowing is a
narrowing, not a kill, only for a target that needs no \(E\)-odd,
\(k\)-even rung.  This row's target needs them: L568's conditional
reduction carries its inventory (lift, anchor and the 2/3-prime
identification) across every rung, the `dlog_avoidance_count` lead's
worked case is the pinned \((19,12)\) rung, and the nine certified rungs
of the ladder (the `rho_coset_identification` evidence) include
\((19,12)\) and \((149,94)\), both with \(E\) odd and \(k\) even.  Those
certified rungs are finite data, and THIN-ARTIN is asymptotic, so the
kill also needs such rungs to recur along the whole ladder.  They do on
the ladder of all convergents of \(\log_2 3\) together with its upper
intermediate fractions, the ladder that reproduces the nine certified
rungs: after each upper convergent \(p_n/q_n\) the ladder holds the next
convergent \(p_{n+1}/q_{n+1}\) and the mediant
\((p_n+p_{n+1})/(q_n+q_{n+1})\), an upper intermediate or the convergent
\(p_{n+2}/q_{n+2}\); consecutive convergents are unimodular, so modulo 2
these three rungs are the three nonzero classes of coprime pairs, one of
them \(E\) odd, \(k\) even; and upper convergents recur without end.
Convergents alone would not show this.  The verdict is conditional on
that recurrence: a ladder pinned to another form would need its own.
By (vi) no prime divisor of those rungs lies in \(\mathcal A_2\), so
THIN-ARTIN cannot be met there, and the three bridges cannot discharge
the target even if all were proved.  The \(\mathcal A_2\) route is
therefore WORTHLESS-WITH-PROOF for L568's every-rung target; the proof is
(vi) on those rungs, and it kills the route whatever the preprint's
standing.  The preprint's base-2 supply cannot serve those rungs: every
prime with primitive root 2 has \((2|p)=-1\), and its base-2
construction takes Lemma 2.4's class \(p\equiv3\pmod 8\) (the table on
page 7) or the class \(p\equiv5\pmod 8\) that the remark on page 8
allows.  Rungs with \(E\) and \(k\) both even are not coprime, so they
are not ladder rungs and the front excludes them.  The remaining open
route is a different hypothesis and not a row of this market: a
bounded-index reservoir serving the
\(E\)-odd, \(k\)-even rungs (index-2 primes,
\(\operatorname{ord}_p(2)=(p-1)/2\), as at 23 and 311).  The same
preprint's construction supplies one thin class of them: Theorem 1.1
covers every admissible base, so it covers \(a=-2\), and its proof
(page 7; read, not verified) draws the primes from Lemma 2.4's class
\(u\equiv7\pmod 8\) with \(p-1=2rQ\) (the table on page 7), so it gives
at least \(c\,x/(\log x)^2\) primes \(p\equiv7\pmod 8\) with primitive
root \(-2\) in every large dyadic interval; for \(p\equiv7\pmod 8\),
\((p-1)/2\) is odd and 2 is a quadratic residue, so
\(\operatorname{ord}_p(2)\) is odd while \(-1\) has order 2, hence
\(\operatorname{ord}_p(-2)=2\operatorname{ord}_p(2)\) and \(-2\) is a
primitive root exactly when \(\operatorname{ord}_p(2)=(p-1)/2\) (the
corpus's own step; the paper states nothing about index-2 primes).  The
supply covers the class \(7\pmod 8\) only, not index-2 primes
\(\equiv1\pmod 8\) such as 17.  A positive density of index-2 primes
would need, by Hooley's method, a Riemann hypothesis for Kummer fields of
the same kind, which no bridge uses (the index-2 case has no held source;
on the corpus's own reading the fields are
\(\mathbb Q(\zeta_{2n},2^{1/(2n)})\), \(n\) squarefree, which are not
abelian once \(n>1\), already \(\mathbb Q(i,2^{1/4})\) at \(n=2\)).  The
route owes three bridges: an index-2 THIN bridge on
the \(E\)-odd, \(k\)-even rungs the target needs (Bridge 1's sentence
holds here too: neither a dyadic count nor a density makes a rung's
divisor a reservoir prime), CRT-ORDER and DL-POSITION.  It is not a row
because the market consumes its sources at statement level
(`source_notes.md`), and this supply rests on the proof's class, not on
a statement of the paper.

**Direction.**  Killed for L568's every-rung target: the three bridges
cannot discharge it even if proved, since (vi) bars \(\mathcal A_2\) from
the ladder's \(E\)-odd, \(k\)-even rungs.  The \(\mathcal A_2\) route
would serve only a target that needs no such rung, and no page names one;
the bounded-index variant above has a thin supply in the same preprint's
\(a=-2\) construction (the theorem's claims checked, the class read in a
proof not verified, the last step the corpus's own), needs a Kummer-field
Riemann hypothesis only for density, and owes three bridges.  Neither is
a Collatz reduction.  The reservoir's source is unrefereed, and a consumer
of it discloses that standing.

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
`two_completion_bank_pinch` lead, at that lead's standing (a tier-0
candidate proof awaiting adversarial audit); the general \((m,m')\) cell needs
explicit three-log constants and remains open there.

**Kill.**  If the best explicit height estimate grows faster than the
front's clearance for every admissible moving \(M(Q),K(Q)\), the effective
route is quantitatively inert even though the count theorem remains true.

**Direction.**  The count is a strict quantitative strengthening of L580's
fixed-bank finiteness; the three bridges remain weaker-than-needed for
L315.
