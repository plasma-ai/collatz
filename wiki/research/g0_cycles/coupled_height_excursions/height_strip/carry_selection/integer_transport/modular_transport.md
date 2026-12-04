---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/modular_transport
desc: "Source-centered binary edits, their exact cyclic correction, and literal transport with both conductor gates retained."
tags: []
sources: []
created: 2026-10-27T17:47:49Z
updated: 2026-10-27T19:48:21Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/modular_transport

***

The live question is whether one ordinary unit source forces an accepted
legal periodic half word. The construction below keeps the full target
conductor and moves the endpoint. Its acceptance on every admitted source
is open. A fixed-cut version is false, and its repair by literal transport
has exact successful tests on the failed controls.

## Entry conditions belong to one source

Use the notation of
[[theory/g0_cycles/L2687_periodic_minimum_carry/_index|the periodic minimum reduction]]:
P,Q are the normalized source coordinates, S=P+Q, U=P-Q,
B=min(P,Q), D=2^a-3^t, M=2^a+3^t and

```text
N(q)=sum_i 3^(t-1-i)*2^(alpha_0+...+alpha_(i-1))*2^q_i,
F=N(0)+N(H)=D*S_0,
g=N(r)-N(ell)=M*U_0,
N_B=D*B_0=(F-D*abs(g)/M)/2.
```

The entire unit U is integral exactly when N_B is integral; the physical
unit source is ordinary exactly when N_B belongs to D*Z. In particular,
an integer N_B without its D divisibility is not the complete source.
The separate half identities

```text
N(ell)=D*P_0-2^a*U_0,
N(r)=D*Q_0+2^a*U_0
```

describe translations modulo D and reflections modulo M. They provide
no compatible target word on their own.

For a rational source with reduced denominator f, put
f_D=gcd(f,D), f_M=gcd(f,M) and G=D/f_D.
[[theory/g0_cycles/L2691_modular_transport_conductor/_index|L2691 proves the exact all-phase split]]:
f=f_D*f_M, den(S_i)=f_D and den(U_i)=f_M. At actual forcing f a
legal target requires G|N(q) and has R_0=f_M*(N(q)/G). These are
different from the unit test unless f=1.

## Binary endpoint selection and its missing phase correction

At an ordinary unit source consider

```text
N_n=2^n*N_B mod F,  n>=0.
```

Every such numerator is still a multiple of D. The unresolved task is
to make its exact legal-word decoder accept. With full unit U but rational
unit S, the actual-forcing form is R_n=2^n*B_0^f mod S_0^f, with
N_n=G*R_n. Here S_i^f=f*S_i and B_i^f=f*B_i. Each candidate is tested
by the full literal half seam, not just a conductor congruence.

Applying the same reduction independently at each phase fails. To see
the missing term, write m=2^n, k_i=floor(m*B_i^f/S_i^f),
Rhat_i=m*B_i^f-k_i*S_i^f, and
L_i^f=2^alpha_i*B_(i+1)^f-3B_i^f. Then

```text
Ehat_i=2^alpha_i*Rhat_(i+1)-3Rhat_i
      =m*L_i^f-k_i*f*(1+2^H_i)
       -2^alpha_i*(k_(i+1)-k_i)*S_(i+1)^f.          (1)
```

The last term is an actual cyclic reset term. Ehat need not have the
form f*2^q. At H_i=0, S_i^f is even and B_i^f is odd; for n>=1 the
phasewise remainder is even (possibly zero), whereas any legal phase
has valuation zero.

If the chosen endpoint is an actual target, its unique literal phases
R_i give z_i=R_i-Rhat_i, with z_0=z_t=0, and

```text
2^alpha_i*z_(i+1)-3z_i=f*2^q_i-Ehat_i,
sum_i c_i*(f*2^q_i-Ehat_i)=0.                      (2)
```

This is the complete correction equation. The following five occupied
full-U controls have nonzero compensating z and satisfy every equation
in (1)-(2). Cuts refer to their retained source words.

| Source | f | Cut | n | S at cut | B at cut | Accepted R | G |
| --- | --- | --- | --- | --- | --- | --- | --- |
| forcing47 | 47 | 5 | 141 | 541 | 200 | 170 | 209 |
| forcing2617 | 2617 | 5 | 470 | 93901 | 43025 | 42338 | 5 |
| corridor233 | 233 | 6 | 15 | 6933 | 3350 | 2611 | 7 |
| projection233 | 233 | 4 | 12 | 17343 | 8089 | 7414 | 7 |
| closure2617 | 2617 | 0 | 93 | 19605 | 8494 | 7073 | 5 |

These witnesses show how the carry correction repairs the actual
phasewise operation. They do not prove that one of the endpoint choices
must decode legally.

## Why a fixed cut fails, and a tested repair

[[theory/g0_cycles/L2692_fixed_cut_binary_supplier/_index|L2692 refutes selection from the signed binary orbit at every crossing cut]],
even on an occupied full-U source with unit minimum above one. At cut
four of closure2617, its 312 signed residues miss all 46 target values.
At cut six of forcing47, twenty signed residues miss all seven targets.
Both moduli are divisible by three; multiplying by three enters a class
that no target occupies. Another cut supplies a target whose literal
transport leaves the failed orbit. Thus the repair must retain transport
between phases rather than assume those orbits are conjugate.

Use the finite state space (i,R), where i is modulo t and
0<R<S_i^f is an integer. Allow:

1. A binary edge (i,R)->(i,2R mod S_i^f), unless its output is zero.
   Intermediate binary states need not satisfy the strip-height bound.
2. A literal edge to (i+1,V) only if q=v_2(R)<=H_i,
   2^alpha_i*V=3R+f*2^q, and V is an integer with
   0<V<S_(i+1)^f and v_2(V)<=H_(i+1).

Start at either source endpoint at one cut. Its literal source circuit
has length 2t and reaches both endpoints at every cut. Consequently
this closure contains all endpoint binary orbits at all cuts. Accept
only a state whose next t **consecutive literal edges**, without binary
edits, return to that exact state. A mixed-edge cycle or the source's
2t cycle is insufficient. If accepted, q_i=v_2(R_i) gives
alpha_i+q_(i+1)-q_i>=1, since f and R_i/2^q_i are odd. All legal
heights, the target conductor and the periodic seam then hold.

The retained traces construct targets from the two failed cuts above,
the two forcing-233 correction controls, forcing2617, (10,16) and
(23,37). They use respectively 15,18,16,19,20,12 and 36 operations.
The latter two use their actual reduced forcings D and target modulus
one; their successful replays are not ordinary-unit successes.
The checker verifies each edge and then independently replays and
decodes the complete target. It need not repeat a large search to
verify a short construction.

## Exact obstruction to this operation on the near-sources

L2691 gives more than an input cofactor test. For d=f_M>1, all phase
moduli S_i^f and the forcing f are divisible by d. Both source endpoints
are units modulo d. Every binary or literal edge preserves this unit
condition, while every target is divisible by d. Therefore no sequence
of the actual operations can reach any target at any cut.

| Control | f_D | f_M | Missing premise |
| --- | --- | --- | --- |
| denominator 11 | 1 | 11 | integer unit U |
| denominator 24917 | 1 | 24917 | integer unit U |
| denominator 1753 | 1 | 1753 | integer unit U |
| forcing 59 | 1 | 59 | integer unit U |
| forcing 2741 | 1 | 2741 | integer unit U |
| forcing 5063 | 83 | 61 | both unit conductors |
| forcing 103427 | 59 | 1753 | both unit conductors |
| sparse 62167915 | 499 | 124585 | both unit conductors |
| L1077 closed source | 84997 | 439291 | both unit conductors |
| (10,16) | 6487 | 1 | ordinary unit S |
| (23,37) | 43295774645 | 1 | ordinary unit S |

The first two M cofactors are proper divisors of M=209 and 124585.
The proof uses those cofactors themselves and does not replace them by
the whole conductor. The all-|U|>1 sparse control is excluded by the
same operation invariant, regardless of its real-size properties.

Complete generated components have sizes 230 for denominator 11,
2842 for forcing 59 and 31223 for the least forcing-191 source.
Each is closed under all legal edges and contains no literal t seam.
The first two have the M obstruction. The last has full integer unit U
but unit minimum 47/191<1 and nonordinary unit S. Its empty target
cell is already the scoped refutation
[[theory/g0_cycles/L2689_least_full_u_denominator_supplier/_index|L2689]].
Neither a state cap nor disappearance of the M obstruction is reported
as acceptance or as a complete exclusion.

## Finite coverage and the remaining implication

The retained list contains 316 distinct full-U source rotation classes.
Of them 315 have a binary target witness at some cut; the remaining
one is the empty forcing-191 control. Among the occupied cases, 172
have G>1 and 78 have normalized physical minimum above one. This
list is a finite witness set, not an exhaustive search over unbounded
forcings or source periods.

A separate complete enumeration covers all primitive positive words
with t<=8, 3^t<2^a<4^t, nonconstant H and full unit U, modulo
rotation: 161 classes, of which forty have t<=7. Every class has a
retained binary target witness. The fixed-sum necklace enumeration is
compared with independent rooted composition enumeration through t=7.
At t=8 the counts for a=13,14,15 are 12,34,75. These are finite
tests of the operation, not a source-conditioned distribution theorem.

Simple target-pairing parity is not an acceptance argument: the exact
forcing-47 target set has seven members, and a retained forcing-233
source has 21. Both counts are independently reconstructed from legal
heights and positive exponent compositions.

**Open link.** Prove that an admitted ordinary unit source has a state
in this generated component with an unedited literal t seam, or derive
an incompatible ordinary-S fixed point from failure of every such seam.
Both unit conductors belong to the same source; neither leastness nor
the absence of the M obstruction currently supplies that implication.
The checked finite successes and repaired fixed-cut failure leave this
route live, without changing the acceptance condition.

For controls, L1078 has only local paired paths and no closed source
to which this graph applies. The known primitive 3x-1 and 5x+1 cycles
replayed by the shared evidence have no even-even antecedent; their
doubles are nonprimitive and have U=0. The conductor obstruction itself
is algebraic and does not prove global sign or multiplier separation.

All exact inputs and scope are retained with the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|shared evidence]].


## Exact reverse edges and further construction witnesses

A reverse search uses precisely the predecessors of the two original
operations. For a state (i,V), reverse binary edges solve 2R=V modulo S_i:
there is one candidate when S_i is odd, and either zero or two when S_i is
even. Retain only 0<R<S_i. For a reverse literal edge, j=i-1 modulo t,
enumerate 0<=q<=H_j and form

```text
R=(2^alpha_j*V-f*2^q)/3.
```

Retain a positive integer R<S_j with v_2(R)=q only if the original literal
operation maps (j,R) to (i,V). These are reverse edges for finding a
forward path, not additional mathematical moves.

Twenty-four further occupied full-U sources have retained forward traces
from the phase-zero minimum to a target. The final six traces have lengths
60,51,37,43,56,46 and were obtained using target paths as reverse goals.
Every trace is replayed using only the forward operations and ends at an
unedited literal t-step fixed point. Using an already known target as a
reverse goal establishes reachability, not target existence.

The missing-M invariant of L2691 also holds for these predecessors: d=f_M
divides f and every S_i, the dyadic and ternary coefficients are units
modulo each prime of d, and unit source endpoints stay units under every
forward or reverse edge. A target is zero modulo d. The new enumeration
is checked in both directions on all thirteen native closed-source controls.
The operation does not admit the denominator-11/24917/1753 near-sources
by silently dropping their missing integrality premise.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|shared evidence owner]] retains the 24 complete forward traces.
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/target_counts|exact target-cycle count]] explains the limits of finite occupancy
statistics. Neither these traces nor the reverse search prove the universal
ordinary-source acceptance statement or even reachability for every occupied
changed-forcing full-U strip.
