---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/minimum_paths
desc: "Arbitrarily deep ordinary integer minimum paths survive without closure; a conditional logarithmic run ceiling still leaves arbitrary switching."
created: 2026-10-29T17:40:00Z
updated: 2026-10-29T17:40:00Z
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/minimum_paths

These author-recorded arguments use the same ordinary canonical returns
as [the minimum selector](minimum_selection.md).

## Literal minimum paths at every depth

**False:** two-sided ordinary paths with a true physical minimum become
impossible at some fixed depth without using closure. There is an
exact construction at every depth d.

Write

    u=83/175, v=-2203/139,
    P_0(x)=u+(81/256)(x-u),
    P_3(x)=v+(2187/2048)(x-v).

Choose x>=131 in the nonempty CRT progression

    x=-2203/139 modulo 2^(11d+1),
    x=83/175 modulo 3^(4d+4).                       (13)

The denominators are invertible in the respective moduli. The preceding
d inverse P_0 returns and following d P_3 returns are all ordinary
odd canonical integers 50 modulo 81. The congruences give the remote
odd future and ordinary past endpoints; their lower-level congruences
give every intermediate row. Every preceding inverse P_0 value and
every following P_3 value exceeds x.

Choose the initial physical sheet so central x is an actual physical
input. The alternating native A/B identities give one literal positive
unit integer path with full valuations. Its physical minimum is x:
the internal A values are above min(X,P_a(X)) for X>=5, while the
pre-final B values are at least 2X+1 and its endpoint is P_a(X).
This is neither a denominator clearing nor an unrelated matching.

For the internal lower bounds, put W=(3/2)^a(X+1)-1. The A block after
its padding has intermediate values

    W, (3W+1)/8, (9W+11)/16, (27W+49)/64,

and endpoint 2P_a(X)+1, where P_a(X)=(81W+83)/256. Since W>=X>=5,
each intermediate value is at least min(X,P_a(X)); the first potentially
small difference is (3W+1)/8-P_a(X)=(15W-51)/256>0.
The B block has pre-final values

    2W+1, 3W+2, (9W+7)/4, (27W+25)/8,

all at least 2X+1, and endpoint P_a(X). These are the same native
alternating block identities used in the ordinary source grammar, not
independently chosen integral matchings.

The path does not close. Its initial canonical value
u+(256/81)^d(x-u) exceeds its final value
v+(2187/2048)^d(x-v) for x>=131,d>=1. Both actual endpoints use the
same sheet, so they too differ.

For a direct comparison, let s=256/81 and t=2187/2048. The endpoint
increments from x are (s^d-1)(x-u) and (t^d-1)(x-v).
For d>=1, (s^d-1)/(t^d-1)>31, whereas (x-v)/(x-u)<2 for x>=131.
This proves the strict endpoint separation for every depth.

[The exact replay](evidence/main.py) verifies every literal physical valuation, minimum
and distinctness for d=1 through 12. The central values include

    d=1: 6501839,
    d=2: 3669147809231,
    d=3: 127227506443974095,
    d=12: 23671670026189715463901746383294692459168229547730748900183668175.

The arbitrary-depth existence proof is CRT and the displayed fixed
point formulas, not extrapolation from these tests. This refutes only
a closure-free local nonexistence assertion. It does not contradict
the cyclic minimum selector or an integer-conditioned cycle exclusion.

## Charge run length to the closed height budget

The preceding paths have growing minimum height. Compare that height
with the actual cycle's budget instead of declaring local paths
impossible.

**Proved, conditional on the stated published premise.** Use Rhin's
1987 Proposition, display(7), at the statement-only reading depth of
[[../library/rhin_1987_pade_effective_measures/proposition|the source Proposition]]. Its proof is
not rederived here. Its statement is
|u_0+u_1 log(2)+u_2 log(3)|>=H^(-13.3) for integer coefficients and
H=max(|u_1|,|u_2|)>=2. Taking (u_0,u_1,u_2)=(0,E,-K), with E>K,
gives Lambda=E log(2)-K log(3)>=E^(-13.3)>E^(-14).
Hence D=3^K(exp(Lambda)-1)>3^K/E^14. Positivity also forces
A<3N: otherwise 3^K/2^E>=(3^7/2^11)^N>1. Thus E<11N.
The height bound in [the selector](minimum_selection.md) yields

    X_min<V_N:=(129N/128)*(1+(11N)^14)-1.             (14)

If the outgoing word at the minimum contains d padding 3 blocks, then

    139 X_d+2203=(3^(7d)/2^(11d))*(139 X_min+2203).

The left side is even. Ordinary integrality therefore implies

    2^(11d+1) divides 139 X_min+2203,
    2^(11d+1)<=139 X_min+2203<139 V_N+2203.           (15)

This gives a logarithmic run-length ceiling at the actual minimum,
without bounding the entire remaining word by this one run length.
Without Rhin, the same divisibility can be used with exact U from [the selector](minimum_selection.md);
only the polynomial form(14) consumes that published result.

**First test and failure point.** Equation (15) permits at most 13
outgoing3 blocks for N61 and 15 for N179. The selected phases of the
two calibrations have respectively two and zero such blocks. Thus
this repair passes its exact check but does not reject these words
by run length; the ordinary endpoint sections reject them instead. Arbitrary switching can
avoid long constant runs. No theorem here supplies a run violating
(15), or shows that adaptive endpoint sections must then reject.

The remaining exact input is a uniform ordinary-source estimate
placing the selected phase's section outside its height interval,
with a depth chosen from that same source, or an admitted literal
strict component. The unrestricted rational version of local
nonexistence is false; the ordinary closed-source input is open.
Increasing depth until a known q>1 is detected is still circular
as a supplier, for the circularity reason in [the selector](minimum_selection.md).
