---
name: research/models_computation/relational_induction/original_price_clauses/progression_returns/exponent_clauses/centered_returns
desc: "Asymmetric centered returns with an integer source-decrease trace, a finite-bank obstruction and total admission still open."
created: 2026-10-29T17:03:39Z
updated: 2026-10-29T17:03:39Z
---

# research/models_computation/relational_induction/original_price_clauses/progression_returns/exponent_clauses/centered_returns

***

Write E(x)=x/2 and O(x)=(3x+1)/2, each with its actual parity guard.
A word F has affine data (A,C,2^L), meaning F(x)=(Ax+C)/2^L,
where A is a power of 3. All original inputs and induction substitutes
are ordinary positive integers. Formal rational preimages used below are
algebraic signatures, not new inputs or induction calls.

The [cycle-lift construction](cycle_lifts.md) supplies an actual source and
paid head reaching rho_8(v)=(1+v,1+6561v). This page proves restrictions on
fixed-word returns and gives native returns beyond those restrictions.
It proves a trace implication for an explicitly decreasing macro policy.
Existence of an admitted macro at every reachable state remains open, as
does coverage of all original inputs. These are returns, not complete
closures of the new source families.

## Actual original-source interface

The letter h in this section is a valuation parameter, not a top-bit head.
For h>=3940, positive odd t, and h-3940=2k+epsilon, define

    Delta=243*2^h*t,  N=527+Delta,
    n=(512*2^N-1129)/729,
    p=2^(N-1)-1,
    W=(3^Delta-1)/2^(h+2),
    v=2^epsilon*3^(2479+k)*W.

Here epsilon is 0 or 1. The source integrality guard is N=41 modulo 486,
W is positive odd and not divisible by 3, and

    n-p=[295*(2^(N-1)-1)-105]/729>0.

The inherited native prefixes take n to S_N=3^N-1 at clock N+9 and
p to S_(N-1) at clock N-1. The finite parameterized cycle run then gives
rho_8(v) at equal post-top clocks 3942+2k. The two original clocks still
differ by 10. Neither reached endpoint is repriced as an original.

## Pure powers of 3 force equal suffix lengths

Let F=(3^a,C,2^L) and G=(3^b,D,2^M). A uniform centered identity

    G(1+3^j*v)-1=3^ell*(F(1+v)-1)

forces, by comparison of coefficients,

    3^(j+b-a)*2^(L-M)=3^ell.

Unique factorization gives L=M. Interchanging the endpoints or taking a
merger does not remove this restriction. Equality on any infinite guard of
distinct actual source parameters already forces coefficient equality.
Thus asynchronous scheduling alone does not enlarge this fixed-word
pure-power interface.

At common length L the remaining necessary and sufficient affine condition is

    d_F=3^a+C-2^L,  d_G=3^b+D-2^L,
    d_G=3^(j+b-a)*d_F,

with denominators cleared if the exponent is negative. Full native guards
and any claimed decrease must also hold.

A complete finite census at j=8 tests all such native prefixes through
length 16, allowing reversed orientation and lexicographic decrease of
(j,v). The direct residue computation and a separate cylinder tree agree:

| Parameter stratum | Classes modulo 65536 | Classes without an accepted return or merger | First uncovered guard |
| --- | ---: | ---: | --- |
| v odd | 32768 | 32734 | v=1 modulo 65536 |
| v=2 modulo 4 | 16384 | 16375 | v=2 modulo 65536 |

These counts do not assert eventual absence. There is, however, an exact
obstruction to a finite bank of nontrivial fixed-word pure-power returns.
The virtual representative v=3 gives (4,19684). Their first arrivals at 1
are at clocks 2 and 51. Checking the affine conditions at clocks 1 through
51 gives no pure-power centered identity. Thereafter the literal endpoints
alternate between 1 and 2 in opposite phases. Such endpoints cannot have a
positive finite displacement ratio about 1, in either orientation. Hence no
nonempty fixed native prefix pair on this representative gives a pure-power
centered return or merger at any length.

This representative is not an actual lifted source. To transfer only the
finite-bank obstruction, fix h=3940 and put

    g=3^(243*2^h),  W_h(t)=(g^t-1)/2^(h+2).

The odd-power factorization and repeated squaring give, for distinct positive
integers t,s,

    v2(g-1)=h+2,
    v2(W_h(t)-W_h(s))=v2(t-s).

Consequently W_h is a parity-preserving permutation modulo every 2^K, and
multiplication by 3^2479 preserves that property. Every odd finite residue
of v is realized by positive odd t in the actual original-source family.
For any finite word bank, take K larger than all its word lengths and
choose v(t)=3 modulo 2^K. These actual inputs follow exactly the virtual
representative's prefixes. None admits a bank identity, since such an
identity would also hold at the representative. There are infinitely many
such actual inputs, so finitely many literal singleton exceptions do not
repair the bank.

This restriction does not exclude unbounded parameter-dependent words,
ratios with a power of 2, other paid originals, or finite certificates for
individual actual sources. It does not refute universal relational induction.

## Four source-realized returns

For the following guards use h=3940+epsilon and k=0 in the original
interface. The exact native words and affine triples are retained in
`evidence/assets/center_witnesses.json` and recomputed by the evidence entry
point. Both endpoints return to a relation centered at 1:

| Guard on v | Source/head lengths | New source parameter v' | New displacement ratio |
| --- | --- | --- | --- |
| 1 modulo 2^51 | 51 / 51 | 3^25*(v-1)/2^51 | 3^7 |
| 3 modulo 2^51 | 50 / 51 | 3^24*(v-3)/2^50 | 3^7/2 |
| 25 modulo 2^100 | 100 / 100 | 3^48*(v-25)/2^100 | 3^12 |
| 18 modulo 2^90 | 90 / 90 | 3^44*(v-18)/2^90 | 3^10 |

For each row, take the native seed paths from 1+r and 1+6561r to 1,
padding with OE cycles to the indicated lengths. The seed equations are
A(1+r)+C=2^L and B(1+6561r)+D=2^M. Subtracting them from the general
affine formulas proves the displayed identities. Shifts of v by 2^max(L,M)
preserve every native letter. On actual sources v>r and A<2^L, giving
ordinary integral 0<v'<v. The ratio 3^7/2 is compatible with integrality
because v' is even on its guard.

The corresponding least positive t values, checked by modular exponentiation
in the actual original formula, are respectively

    1264622927638725,
    1542068969230927,
    1143141854711148553187109831485,
    39798637553075770890647277.

The first three have h=3940; the last has h=3941. For K<=h+1, let
alpha_h=(3^(243*2^h)-1)/2^(h+2) modulo 2^K. Expanding
(1+2^(h+2)*alpha_h)^t shows W_h(t)=alpha_h*t modulo 2^K.
The coefficient is odd, so each required v guard is an explicit unit
congruence on t (after dividing v by 2 when epsilon=1). Its positive odd
solutions form an infinite family. Original payment and N=41 modulo 486
are unchanged.

As in the cycle-lift construction, T^i(S_N)>2^N>n through these suffixes:
N>=2(h+K+5) is more than enough for the lower bound
(3^N-1)/2^i at i<=h+2+K. Thus these returns precede physical original-price
descent. They do not assert such descent.

The 50/51 return escapes the equal-length obstruction. The last two returns
raise j from 8 to 12 or 10 despite decreasing the actual source parameter.
They refute the requirement that every useful return decrease (j,v).
They do not refute the possibility of choosing other decreasing returns.
At the virtual representative v=25 the complete first-100-clock check has
no earlier pure-power return, and all subsequent centered returns have
exponent 12 by OE padding. No conclusion of eventual absence at an actual
source different from that representative is inferred.

The large initial ternary factor is also not a transition invariant. On
v=8001 modulo 8192 the native words

    F=EOEOEOOEOEEEO,  G=EOEOEEEEEEEOE

give rho_8(v) -> rho_5((729v-25)/8192). The actual h=3940,t=7429
realizes this guard. The parameter decreases, but its 3-adic valuation
changes from 2479 to 0. The updated affine carry must be retained.

## An asymmetric common-preimage compiler

For a state (1+u,1+lambda*u), retain lambda as a positive rational and keep
all integrality and native-history constraints. For words F=(A,C,2^L) and
G=(B,D,2^M), define

    r_F=(2^L-A-C)/A,
    r_G=(2^M-B-D)/(lambda*B).

A centered affine return exists at these independent clocks exactly when
r_F=r_G=r. Its data are

    u'=(A/2^L)*(u-r),
    lambda'=lambda*(B/2^M)/(A/2^L).

This follows by equating the constant and linear coefficients of the two
displacements from 1. A rational r is a formal shared preimage, not an
induction argument. For example the preceding 13-letter return has
r=25/729. If r is a positive integer and F is a native seed certificate
from 1+r to 1, then C>=0 gives A/2^L<=1/(1+r); u>r implies u'<u.
For other signatures the decrease inequality needs its own proof.

Matching exact rational signatures of independent native prefix lists
avoids a Cartesian search of word pairs. On the actual h=3940,t=7429
source, the full 512-bit guard gives the following eight consecutive
source-decreasing junctions. Clocks are relative to the rho_8 endpoint:

| Source clock | Head clock | New ratio |
| ---: | ---: | ---: |
| 13 | 11 | 324 |
| 128 | 128 | 9 |
| 162 | 160 | 36 |
| 171 | 165 | 64 |
| 196 | 195 | 6 |
| 198 | 195 | 8 |
| 293 | 289 | 16 |
| 298 | 294 | 16 |

The evidence reconstructs every native prefix from the actual v residue,
matches exact signatures, and checks each source decrease as an affine
inequality for all initial v>=3^2479. Every source endpoint is a positive
integer, so its displacement from 1 is nonnegative. The same words apply
on the actual original guard t=7429 modulo 2^512. The original paid p is
unchanged. The retained asset includes the suffix words and full global
affine triples, not just a count of successes.

Four head-only letters OEOE normalize the final ratio 16 to 9, leaving
rho_2 at clocks 298/298. This normalization does not decrease the source.
It is attached to the preceding finite decreasing macro. No further
source-decreasing match was found on this selected trace in the 512-clock
window. This is a bounded search boundary, not an all-clock obstruction.

## Conditional trace and the precise open premise

Keep the unchanged ordinary original n, a paid original p<n, both actual
native histories, and the oriented unpaid source X=1+u. The parameter u is
always a nonnegative ordinary integer. Do not interchange source and paid
head merely to choose a smaller rank.

At each boundary, close if X<n or the actual paths merge. Otherwise admit
only a fully guarded finite native macro that closes or returns to the
same original price with 0<=u'<u. Any head normalization is specified
inside this finite macro. If every reachable boundary admits such a macro,
an infinite boundary sequence would strictly descend in the nonnegative
integers. Within a macro, use its remaining letter count below its stored
entry u. The lexicographic pair (entry u, remaining count) decreases at
every step, with entry u reset only after a strict source decrease.
At u=0, X=1 closes. The finite macro and strong induction at p<n therefore
give a sound conditional assembly.

This proves a trace for admitted macros, not their total availability.
An unbounded unsuccessful search cannot be treated as a finite macro.
No rank is supplied for arbitrary source-only steps or unrestricted head
replacement. The exact missing premise is total source-conditioned
admission of a closing or strictly source-decreasing finite macro on every
reachable state, together with coverage of original histories outside this
interface. Complete unrestricted semantic paid co-orbit coverage remains
C-equivalent: C provides finite terminal words; the reverse implication
is ordinary strong induction. No strict weakening or keystone warrant is
claimed for a restricted constructor.

A tested continuation starts at the actual t=7429 rho_2 state at 298/298,
retaining the original p and all updated carries. It needs an arithmetic
admission argument or a different paid supplier or transition if the
shared-preimage recurrence stalls. Increasing a bounded word list alone
cannot supply totality. The remaining q>=4 cases, other q=2,3 residues,
s=1,2 exits and original histories outside the three progressions remain
open in the [whole construction](../_index.md).

## Controls and standing

Existence of a contracting positive cycle center is not specific to 3x+1.
For the shortcut 5x+1 map the native cycle is
1 -> 3 -> 8 -> 4 -> 2 -> 1, with word OOEEE and data (25,7,32).
Consequently

    T5^(5k)(1+32^k*w)=1+25^k*w.

Every block is native; the remaining powers of 32 supply the next guard.
The multiplier 25/32 contracts. Nevertheless (2,26)=(1+1,1+25*1)
has disjoint orbits, as does the original control pair (3,13).
For 3x-1 the original pair (3,7) has disjoint orbits
{3,4,2,1} and {7,10,5}. Thus neither finite inputs nor a contracting
canonical macro proves complete admission.

The source orientation preserves these failures. Under 5x+1, source 13 is
the minimum of its cycle and cannot strictly decrease or meet the paid
original 3. Under 3x-1, the unpaid path reaches its cycle minimum 5 and
cannot decrease further or meet the paid cycle. The policy must leave
these branches unresolved. The specific 3x+1 OE word still fails its
native guard in both controls; that narrower observation is consistent
with the existence of other contracting control cycles.

**Current verification record.** All statements and arithmetic checks here
are author-recorded. The [evidence entry point](evidence/_index.md)
recomputes the finite witnesses using exact integers and rational numbers.
Finite checks support only their stated reductions. No independent review,
formal proof, complete coverage, proof of C, or new external open-problem
implication is asserted. Optional B2 and the ordinary GE_bin, E3 and E11
exclusions remain open and are not used as premises here.
