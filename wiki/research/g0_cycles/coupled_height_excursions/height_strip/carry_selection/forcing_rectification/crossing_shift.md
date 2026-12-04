---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/crossing_shift
desc: "Exact crossing coordinates separate ordinary low blocks, full source closure and the broader finite-path reversal problem."
tags: []
sources: []
created: 2026-10-27T14:42:49Z
updated: 2026-10-27T14:42:49Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/crossing_shift

***

The [[theory/g0_cycles/L7907_crossing_shift_reconstruction/_index|crossing reconstruction theorem]]
is an exact encoding of the same ordinary source used by the
[[theory/g0_cycles/L7902_ordinary_unit_rectification_supplier/_index|open supplier]].
It does not supply a target. Antiperiodicity and nonzero U give a crossing;
rotate to its positive orientation and put

    U_0=u>0>U_1, h_0=H>0, L=2^H, z=x_0, w=x_t,
    L-1=3u+2^alpha_0 |U_1|, z=Lw+u.

For half words omega,omega' of totals a+H,a-H, the exact equations are

    Dz=rho(omega)+2^a u,
    Dw=rho(omega')-2^(a-H)u,
    Mu=L rho(omega')-rho(omega),
    D(2z-u)=rho(omega)+L rho(omega').

Positive words with integer 0<3u+1<L, the M equation and full D
divisibility reconstruct an ordinary positive unit source; primitivity
and changing height remain separate tests. On any legal profile,
ordinary F/D and g/M are together equivalent to ordinary integrality of
the whole source. This restores the source hypothesis, rather than
giving a new weaker supplier input. The target-producing implication
still needs a positive t-word v with D dividing rho(v).

## Scope repair in the crossing lemma

The rational identity z=Lw+u and real inequality 0<3u+1<L hold at a
crossing without ordinary integrality. They do not imply a binary deletion
statement. The integer U hypothesis does imply

    nu_2(3z+1)=nu_2(3u+1)<H,

even if z,w still have odd nonunit denominators: 3Lw is divisible by 2^H
in the 2-adics, and 3u+1 is an ordinary positive integer below 2^H.
The real floor identity additionally needs ordinary z,w.

An exact counterexample to extending both conclusions to rational sources is
the positive crossing of the forcing-59 word, rationalized to unit forcing:

    H=2, u=47/59, z=643/59, w=149/59,
    omega=(2,1,4), omega'=(1,1,1).

Here z=4w+u and 0<3u+1<4, but

    3u+1=200/59, nu_2(3u+1)=3,
    3z+1=1988/59, nu_2(3z+1)=2.

Also floor(z/4)=2 is not w. The unit-scaled forcing-125 crossing has
integral u=1 and does retain the first-letter statement, but its rational
w=1501/125 still is not floor((12133/125)/8). This separates the two
integrality uses. The ordinary-source statement survives; its floor and first-letter
conclusions have the distinct integrality hypotheses above.

The single-letter transfer remains false in its precise class. If
1+3u=2^m, the first exponent of omega equals m<H, so making the proposed
leading-term shift leaves a zero first exponent. No legal positive word
is constructed by that operation. This does not refute multiple changes.

## Complete crossing-count tests

The census counts all cycles at the declared forcing and dimensions,
without a starting-value guess. For a cycle represented by a t-word of
total a and positive forcing d, its least odd value m obeys

    (3m+d)^t >= 2^a m^t.

The largest possible m is obtained by binary search using exact integer
powers. Testing every odd m up to that bound, stopping if the trajectory
falls below m, gives all cycles whose primitive counts divide (t,a).
The same bound applies at (2t,2a). Full-period sources are then checked
for changing height. Adjacent integer comparisons certify the exact
minimum bound; no floating threshold is used.

| d | (t,a) | exact minimum bound | half cycles | full primitive 2t cycles | changing-height sources | positive crossings of those sources |
|---:|---|---:|---:|---:|---:|---:|
| 59 | (3,5) | 337 | 0 | 6 | 5 | 5 |
| 2741 | (9,17) | 3896 | 0 | 8 | 8 | 8 |
| 2617 | (9,15) | 14971 | 56 | 12 | 12 | 12 |
| 5063 | (7,12) | 17995 | 2 | 30 | 30 | 40 |
| 125 | (37,59) | 6220 | 0 | 1 | 1 | 1 |
| 251 | (25,40) | 7985 | 0 | 1 | 1 | 1 |

The forcing-2617 test gives even/even parity and
therefore does not distinguish a parity theorem from no theorem. The
empty half cells give a stricter test. Forcing 59 has an odd
number of *in-scope* sources and no half target; one of its six full
primitive cycles has constant height and is outside this scope. The
125 and 251 controls each have exactly one full primitive source, of
minimum 899 and 1445 respectively, and no half target. Their unit-scaled
U modes are ordinary. They refute a forcing-independent implication even
if constant-height sources are included.

**Failure point:** odd crossing contribution per source does not give
the required parity relation to half targets. A new involution using
ordinary unit S in addition to U is not constructed. Restricting a count
by the original full conductor predicate is not by itself that involution.
No unit-specific parity theorem is refuted, since the controls lack its
ordinary unit source. Retrying unweighted half-swap or mere crossing
parity has no support from these tests.

## Complete shift-word tests and the separate seam problem

For every H with 3<=H<=a-t, enumerate omega in W(t,a+H) and omega'
in W(t,a-H), hash L rho(omega') modulo M, and retain

    u=(L rho(omega')-rho(omega))/M in Z,
    0<3u+1<L.

Compute z=(rho(omega)+2^a u)/D exactly, never rounding it. Every retained
pair is replayed as its full rational source; its actual crossing and
first letter are checked. An integer z would reconstruct the entire
ordinary cycle. No word or value cutoff beyond the listed cell is used.

| (t,a) | integral-U word pairs before the small-range test | positive crossing pairs | pairs passing full D |
|---|---:|---:|---:|
| (3,5) | 0 | 0 | 0 |
| (5,8) | 0 | 0 | 0 |
| (5,9) | 4 | 2 | 0 |
| (7,12) | 21 | 8 | 0 |
| (7,13) | 65 | 22 | 0 |
| (9,15) | 154 | 46 | 0 |
| (9,16) | 424 | 122 | 0 |
| (9,17) | 1276 | 290 | 0 |
| (11,18) | 880 | 236 | 0 |

For example, (t,a,H,u)=(5,9,3,1) admits

    omega=(2,1,5,1,3), omega'=(1,2,1,1,1),
    z=2053/269, w=223/269.

It has the integral small low block and the exact shift algebra, but
fails full D. The 125/251 retained sources are the stronger controls
with every unit-scaled source value above 1. The elementary low-block
repair also fails: u=1 follows the fixed orbit 1, giving total 2t
instead of a; u=3 follows 3,5,1 and does not return to 3. At 125,
251 and 2617 the respective t-step totals are 74,51 and 18, instead
of 59,40 and 15. The first matching valuation is not a closing word.

**Failure point:** the M-integral small-shift language has nonordinary
members, and no theorem excludes its D-integral members for all t,a.
Finite emptiness in these cells is not such a theorem. Universal source exclusion remains unproved.

There is also an important distinction from L7906. Put A=2^a, c=3^t,
L=2^H, and let two ordinary finite unit paths have words omega,omega'
of totals a+H,a-H and returned sum

    x+L y=L x_t+y_t.

Define k=x-L x_t=y_t-L y and g=L rho(omega')-rho(omega). Then

    U_0=x-Ly, U_t=Lx_t-y_t=U_0-2k,
    delta=U_0-k=x-y_t=L(x_t-y) in 2L Z,
    M k-g=D delta,
    U_0 U_t=delta^2-k^2.

Reversal says |delta|<|k|. Exact exchange says delta=0, and then
k=U_0 and Mu=g. The shift-word census imposes this latter closing
condition. There is no supplied argument forcing delta=0 from reversal.

For an actual ordinary finite example, take

    x: 43,65,49,37,7,11; omega=(1,2,2,4,1),
    y: 27,41,31,47,71,107; omega'=(1,2,1,1,1).

Here t=5,a=8,H=2, S=151, k=-1, delta=-64 and g=333.
The sum and valuations return, but the odd values are not exchanged.
This example is nonreversing; it does not refute a proposed additional
theorem for reversing pairs. It does show why ordinary paired paths
cannot simply be called a complete source. Rotating a local crossing
inside a nonclosed pair need not preserve its returned-sum seam.

The identities give a limited additional diagnostic: if a reversing
pair has delta nonzero, then |g|>4cL. Indeed k, g have the same sign
at a reversal and |delta|>=2L, while g=Mk-D delta forces
|g|>2c|delta|. Thus |g|<=4cL forces an exchanged pair whenever a
reversal exists. This is not an exclusion of the exchanged case and
does not supply a target. No universal |g| bound of this strength is
claimed.


The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|retained evidence]]
recomputes all displayed finite counts, crossing identities and controls.
The finite-path distinction above is relevant to the separate open
[[theory/g0_cycles/L7906_ordinary_unit_seam_nonreversal/_index|non-reversal assertion]].
None of these finite calculations proves the supplier or a universal
source exclusion.
