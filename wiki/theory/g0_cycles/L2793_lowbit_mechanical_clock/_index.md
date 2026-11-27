---
name: theory/g0_cycles/L2793_lowbit_mechanical_clock
desc: "Integral closed residue walks have forced low-bit powers and a mechanical clock; clock rearrangements preserve the actual odd orbit."
tags: []
sources: []
id: L2793
statement: |
  For an integral admitted target of L2791, V_j=P'_j Y_j satisfies
  P'_j=lb(V_j)=2^v2(V_j) and
  V_(j+1)=(m V_j+d lb(V_j))/a_j. Thus each integer edge has at most
  one successor. If j0 minimizes h_j=K S_j-Aj, the source clock is
  log2 a_j=ceil(A(j+1-j0)/K)-ceil(A(j-j0)/K), of primitive length
  K/gcd(K,A). On nonzero dyadic arguments for which the compositions
  are defined, G(v)=m v+d lb(v) obeys G(2^s v)=2^s G(v); hence the
  maps F_c(v)=2^(-c)G(v) commute and any K-fold composition with total
  clock A is 2^(-A)G^K. Reordering these divisions changes intermediate
  coordinates only by powers of two, and grouping steps leaves the
  actual primitive odd orbit unchanged. Shortening the displayed clock
  alone is not a primitive-period decrease.
status: proved
tier: 0
depends_on: [L2791]
created: 2026-10-27T16:30:00Z
updated: 2026-10-27T16:49:13Z
---

# theory/g0_cycles/L2793_lowbit_mechanical_clock

[[theory/g0_cycles/_index|..]]

***

## Proof

[[theory/g0_cycles/L2791_integer_residue_transport/_index|L2791 gives whole odd integrality of Y]].
Since P' is a positive integer power of two, P' is exactly the low bit of
V=P'Y. Substitution into its forcing row proves the deterministic formula.
For a general positive integer candidate V, it is a partial map: its
successor must be positive and integral. A closed walk must also have
every derived exponent f>=1; determinism does not remove this requirement.

Let j0 attain min h, extending all quantities periodically. The gauge is

\[
 \log_2 P_j=S_j-S_{j0}-\lceil A(j-j0)/K\rceil.
\]

Substitution in c_j=e_j+log2 P_j-log2 P_(j+1) gives the displayed
mechanical clock. Put g=gcd(K,A). The ceiling differences repeat after
K/g terms. If they had a period L, their average A/K times L would be
an integer, so K/g divides L. This proves the exact primitive clock
length; it does not give the orbit's primitive length.

For a nonzero dyadic v define lb(v)=2^v2(v), positive even when v<0.
The identity lb(2^s v)=2^s lb(v) proves the homogeneity of G. It gives
F_c F_e=2^(-c-e)G^2 wherever both sides are defined, and induction gives
the K-fold identity. After j steps any ordering has coordinate
2^(-sum of the first j clock exponents)G^j(v). The odd part is therefore
independent of that ordering. Grouping G steps into displayed blocks
also cannot reduce the number of actual distinct odd phases.

## Failure of the one-lap shortcut

A finite graph cycle need not close in the number of source phases.
For the 3x+295 source (1,1,3), the clock is (4,2,4) and the source
maximum is 2891. There is the deterministic two-lap component

    V=(1954,1613,2567,1999,1573,2507),
    P'=(2,1,1,1,1,1),
    r=(-1666,-1397,-2243,-1756,-1317,-2123).

All target odd phases are below 2891, but their true primitive period is
six. The six layered states (j mod 3,r_j,P'_j) are distinct and this
component has no one-lap return. The rank rises from (3,2891) to
(6,2567). This does not claim that the whole graph has no other component.

## Standing and scope

**Standing.** Author-recorded proof, tier 0. The
[[research/g0_cycles/nonaffine_words/residue_transducer/evidence/_index|evidence checks the two-lap component and 12318 clock identities]],
including the native minus, multiplier-five and negative-unit controls.
The homogeneity identity applies to those controls too; it is not an
exclusion argument for their cycles. A rewrite changing actual odd states
is outside the clock-rearrangement limitation.

## Roadmap

The deterministic reduction is complete. A lower-rank one-lap fixed walk,
or an exclusion of the alleged source, remains to be constructed in
[[research/g0_cycles/nonaffine_words/residue_transducer/_index|the ordinary supplier sketch]].
