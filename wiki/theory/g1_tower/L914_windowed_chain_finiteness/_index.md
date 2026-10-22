---
name: theory/g1_tower/L914_windowed_chain_finiteness
desc: |
  L914: the identity between two anchors, with the window carry expanded
  into its even-step unit terms, is a primitive nondegenerate unit
  equation whose only non-unit content is the two endpoint banks.
  Conditional on Evertse, canonical passages with relative margin across
  a bounded number of even steps are finite, globally; canonical gap-one
  landings with pd-type sources are finite on every divergent orbit.
  A pd source also supplies a uniform margin across two arbitrary
  windows when their total number of even steps is bounded.
tags: []
sources: []
id: L914
statement: |
  WINDOWED CHAIN FINITENESS. Use the positive shortcut map T, canonical
  odd-run anchors (maximal odd-run starts) r, depths d=v2(T^r(n)+1) and
  odd banks m=(T^r(n)+1)/2^d. Let r<r' be canonical anchors of one
  positive orbit, not necessarily consecutive, with depths d,d', banks
  m,m', exit e=r+d, and window word w, the parities of times e,...,r'-1.
  Let w have length tau, O odd steps and E even steps; put P=tau+d' and
  R=d+O, and for each even position u of w (0<=u<tau, counted from e)
  let o(u) be the number of odd steps of w after u. (a)
  2^P m'=3^R m+sum_u 2^u 3^o(u). The E+2 integers
  (2^P m', -3^R m, -2^u 3^o(u) for the even u) have sum zero, gcd 1 and
  no nonempty proper vanishing subsum; their maximum absolute value is
  2^P m', the product of their prime-to-6 parts is q_6(m)q_6(m')<=m m',
  where q_6(z)=|z|/(2^v2(z)3^v3(z)), and the unit terms determine w.
  (b) Conditional on Evertse (1984), Corollary 1, for each fixed integer
  E>=1 and fixed 0<eta<1 only finitely many tuples (w,d,m,d',m'),
  consisting of a word w with E even steps that begins and ends with an
  even step, positive integers d,d' and odd positive integers m,m',
  satisfy the identity of (a) and m m'^eta<=2^((1-eta)P). The source
  parameters are n=E+1, S_0={2,3}, c=1 and d=1-eta; the conclusion is
  ineffective. (c) Hence, on a positive orbit with pairwise distinct
  values, for fixed E and eta only finitely many anchor pairs r<r' with
  E even steps in their window satisfy m m'^eta<=2^((1-eta)P).
  (d) On a positive orbit with pairwise distinct values, only finitely
  many triples of consecutive canonical anchors r_(k-2)<r_(k-1)<r_k
  have both hops of gap one (r_(k-1)=r_(k-2)+d_(k-2)+1 and
  r_k=r_(k-1)+d_(k-1)+1), 3d_(k-1)<=5d_(k-2)+2, 3d_k<=5d_(k-1)+2 and
  m_k<=3^d_(k-1). Such a triple satisfies (c) with E=2 and eta=1/9, by
  the certificate 2^4<3^3. The two depth inequalities hold when
  r_(k-2) and r_(k-1) are whole-future pd anchors, by L577. No gap-one
  tail, depth floor, fixed initial bank or H1 hypothesis is used.
  (e) Fix E_0>=2 and eta_E=1/(5(E_0+1)2^E_0). On a positive orbit with
  pairwise distinct values, only finitely many canonical-anchor triples
  r_0<r_1<r_2 have r_0 whole-future pd, at most E_0 even steps from the
  exit of r_0 to r_2, and m_2<=3^R_12, where R_12 is d_1 plus the
  odd-step count from the exit of r_1 to r_2. Every such triple satisfies
  (c) for the merged pair (r_0,r_2) at eta_E. The intermediate anchors,
  gaps, and odd-step counts are otherwise unrestricted. Consequently,
  along any infinite sequence of consecutive pd triples with canonical
  final passages, the two windows' total even count tends to infinity.
  Clauses (c)-(e) inherit (b)'s external premise. These results bound canonical
  passages across a fixed number of even steps only; they supply no
  whole-H1 demand law and no effective height-arrival bound. [map: T]
status: proved
tier: 0
depends_on: [L577]
created: 2026-10-21T01:26:05Z
updated: 2026-10-21T02:28:49Z
---

# theory/g1_tower/L914_windowed_chain_finiteness

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L914_windowed_chain_finiteness/_proof|_proof]]: The window identity with its carry expanded into even-step unit terms;
primitivity, nondegeneracy and endpoint-only content; fixed-length
Evertse finiteness; the distinct-values corollary; and the two-hop
margin calculation with the certificate 2^4<3^3, extended to arbitrary
windows of bounded even count by the first source's full pd inequality.

[[theory/g1_tower/L914_windowed_chain_finiteness/evidence/_index|evidence/]]: Exact finite checks of the windowed chain equation on anchor pairs with
up to four even steps, complete boxes of the margin condition with
pinned solution lists replayed on actual orbits, and the two-hop margin
algebra of clause (d) and the general-window margin of clause (e),
with mutations. Evertse's theorem is not tested.

***

Between two anchors of a positive orbit, the composed window map is an exact
integer identity. Once the window carry is written as its sum over even steps,
every coordinate except the two endpoint banks is a pure 2-3 unit. The banks
are therefore the whole non-unit content of the equation. When the source bank
lies below the passage's 2-adic demand `2^P` by a relative margin, Evertse's
corollary applies at a dimension fixed by the number of even steps. The finite
set of exceptional tuples is global: it does not depend on the orbit, its
initial bank or its earlier history.

This is a sharper form of the fixed-dimensional compression of
[[theory/g1_tower/L913_fixed_dimension_carry_compression/_index|L913, whose
canonical-landing clause (d) it recovers on every divergent orbit without a
gap-one tail]]. L913 keeps the initial bank as a fixed coefficient and pays
for the grouped early carries; here the early history is merged into the
source bank, which costs only that bank's own size. Clause (d) then needs only
the local two-hop chain, distinct values, and the pd depth inequalities at the
two sources. Clause (e) covers arbitrary intervening runs with a fixed even
count bound: the first source's full pd record inequality supplies the
explicit margin `1/(5(E_0+1)2^E_0)`. It needs no pd hypothesis on the
intermediate anchors.

**Standing.** Author-recorded, tier 0. Clause (a) is elementary. Clauses
(b)-(e) use
[[../library/evertse_1984_sums_of_s_units/corollary_1|Evertse's Corollary 1,
which gives finiteness for primitive nondegenerate integer equations of fixed
length with small prime-to-S content]]; its statement and norm convention were
checked on the printed page, its proof is an external premise, and no bound on
the exceptional tuples follows. No independent examination is asserted. The
argument is due to Plasma AI.

**Dependency roles.**
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 supplies the
run law, which gives the shifted exit value `x_e+1=3^d m`, and the whole-future pd
inequality `3d'-2g<=Q_r<=5d`]], which gives the two depth inequalities of
(d) at pd sources. Its full record criterion bounds every intervening
depth in (e). For consecutive anchors the identity of (a) is
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379's hop identity,
cited for comparison]]; the proof derives the general window identity
directly.

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter places this
global fixed-dimensional exclusion beside the open tower-horn target]].

The proof is in [_proof.md](_proof.md). From the repository root,
`uv run --no-sync python wiki/theory/g1_tower/L914_windowed_chain_finiteness/evidence/main.py`
recomputes the window equation on finite orbits, searches two exact boxes of
the margin condition completely, and checks the margin algebra of (d). It does
not test Evertse's infinite finiteness conclusion numerically.

## Roadmap

The stated conditional result is complete at author standing. Its
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/_index|consumer
sketch]] uses it to bound canonical passages of bounded span on the canonical
face. A passage whose span in even steps is unbounded is outside (b), and the
consumer sketch shows that free-hop tails with polynomially growing depths
force exactly such spans. Clause (e) supplies the margin for a canonical
final passage across two arbitrary windows of bounded total even count.
Neither TENDING nor this result bounds that count, and no growth rate
contradicting the financing cap is supplied.
