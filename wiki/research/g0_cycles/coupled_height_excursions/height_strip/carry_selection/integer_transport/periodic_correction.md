---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/periodic_correction
desc: "Exact periodic minimum carries, both conductor entry tests, and finite failures of cyclic legalization and conductor correction."
tags: []
sources: []
created: 2026-10-27T15:35:48Z
updated: 2026-10-27T15:35:48Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/periodic_correction

***

The target is a legal periodic half word for one globally least primitive
positive ordinary unit source in the changing-height even-even domain.
The existing consumer is held. The unresolved step is source-conditioned
acceptance, not reconstruction of an accepted target. This page retains
an exact reduction and three failed selection rules; none refutes the
ordinary-unit implication.

## Periodic minimum and the two input gates

Use the source notation of
[[theory/g0_cycles/L2687_periodic_minimum_carry/_index|L2687, which proves the following reduction]].
Put B=min(P,Q), C=max(P,Q), L_i=2^alpha_i B_(i+1)-3B_i,
J_i=2^alpha_i C_(i+1)-3C_i. These are periodic modulo t even though
U is antiperiodic. At a sign crossing L=1+3|U| and J=2^H-3|U|;
otherwise they are the boundary forcings 1 and 2^H in some order.
Both stay between 1 and 2^H. Write

```text
N_B=sum c_i L_i=D B_0,
N_C=sum c_i J_i=D C_0,
R_i=B_i+k_i,
2^alpha_i k_(i+1)-3k_i=2^q_i-L_i,
k_t=k_0, D k_0=N(q)-N_B, -B_i<k_i<C_i.
```

L2687 proves that N_B is integral exactly when the whole unit U is
integral, and that N_B belongs to D*Z exactly when the closed unit
source is ordinary. These tests use the same source, its two coprime
conductors and all inverse phases. They are not independent per-prime
choices. The required near-sources pass through this actual operation:

| Source | N_B | Missing input |
|---|---:|---|
| denominator 11 | 1222/11 | full integer U |
| denominator 24917 | 2418424957/24917 | full integer U |
| denominator 1753 | 12267280/1753 | full integer U, despite every absolute U exceeding one |
| W1016 | 433480 | ordinary unit S; D=6487 does not divide N_B |
| W2337 | 1429572180842 | ordinary unit S; D=43295774645 does not divide N_B |

A nonzero endpoint correction is necessary. L2687 proves that neither
N_B nor N_C is the numerator of any legal periodic word for a primitive
source. Starting a target at a source endpoint forces its deterministic
path to end at the other endpoint. Thus redistributing carries while
keeping the numerator fixed cannot legalize the minimum. For W1016 the
formal minimum powers have heights (2,0,0,0,0,0,0,3,3,1), giving a zero
first physical exponent. The unique legal-numerator decoder rejects that
numerator, with a negative residual -11 at phase seven. W2337 similarly
has a negative residual -1726 at phase sixteen.

For a forcing-coprime ordinary 3x+f source with full unit U, the reduced
unit denominator f divides D. Put G=D/f and b=f B_0. Then N_B=G*b
is in the actual closing lattice G*Z. The target test is G|N(q), not
D|N(q). Tests at actual forcing are useful controls but cannot be
relabeled as ordinary unit tests. In particular a control with f=D has
G=1 and automatic divisibility.

## Exact cyclic legalization

For the minimum forcing L, let l_i=floor(log_2 L_i) and
u_i=ceil(log_2 L_i), computed by exact rational comparisons. Define
d to be the greatest legal word below l, and u to be the least legal
word above the ceiling vector. Repeated edge updates construct them:

```text
d_i := min(d_i, d_(i+1)+alpha_i-1),
u_(i+1) := max(u_(i+1), u_i+1-alpha_i).
```

Each update preserves all competing legal minorants or majorants. The
zero word bounds d below, and the legal height word H bounds u above;
therefore integer monotonicity gives termination and extremality.
Consequently N(d)<=N_B<=N(u). The same construction applies to J
and N_C. This gives two exact legal intervals, not discrete intermediate
values modulo G.

Both intervals can miss all targets in an occupied strip. At f=233 take

```text
e=(1,1,1,1,3,1,1,1,2,1,2,1,5,1,1,3), min X=1015,
(t,a)=(8,13), D=1631, M=14753, G=7.
```

The source has full unit U and normalized minimum 1015/233>1. There
are 84 legal words and twelve targets. For the minimum envelope,

```text
L=(4,1,1,1,1,2,2,2),
d=(1,0,0,0,0,1,1,1), u=(2,1,1,0,0,1,1,1).
```

Its four legal interval words contain no target. The maximum envelope
interval contains two words and no target. This refutes this particular
interval restriction, including the rule choosing just the endpoints.
The global target set remains occupied.

## Nearest conductor correction

Let V be the complete set of legal numerators. Resolve every nearest
tie toward the smaller number and alternate nearest projection onto V
and G*Z, starting at N_B or N_C. Each map is monotone, so a finite
orbit reaches a fixed pair. The distance of that pair can be positive
even when V meets G*Z.

A second forcing-233 source gives the exact obstruction:

```text
e=(1,1,1,1,1,2,1,1,1,3,2,1,2,4,1,3), min X=727,
U=(-3,3,3,3,5,4,3,3), S_0=23963/233.
```

It has 191 legal words and 26 targets. The two starts and terminal pairs
are

```text
81424 -> 81352 -> 81354 -> 81352,
86317 -> 86524 -> 86527 -> 86524.
```

The values 81352 and 86524 belong to V; 81354 and 86527 belong to
7*Z. The positive gaps are two and three. The terminal legal heights are
(3,3,1,1,1,0,0,2) and (2,3,2,1,1,0,1,2). Their componentwise minimum
has numerator 72604, divisible by seven. Thus meet repairs this example,
but this isolated repair does not prove closure selection.

## Meet, join and both conductor neighbors

The strengthened operation seeds from both envelopes, both projection
traces and both nearest legal starts, then closes under meet, join and
nearest legal projection of both neighboring conductor multiples.
[[theory/g0_cycles/L2690_envelope_conductor_closure_completeness/_index|L2690 refutes its completeness]]
with an occupied forcing-2617 source of normalized minimum above one
and full unit U. The complete correction family contains eighteen words,
all with residues 2, 3 or 4 modulo five; all 46 targets lie outside it.
The fixed family is closed under every operation. This is an exhausted
finite closure, not a capped search.

These examples all have fractional unit S and shorter targets. They do
not disprove a theorem using ordinary unit S and global leastness. The
relevant remaining input is N_B in D*Z together with the entire same-source
return structure. Merely enlarging the family of correction operations
does not supply a reason that this input forces acceptance.

## Boundary blocks and the exact seam

A complementary exact calculation retains the whole signed U transport.
Set A_i=sum_(j<i)alpha_j and

```text
V_i=3^(t-i)*2^A_i*U_i,
w_i=c_i*sign(h_i)*(2^H_i-1)=V_i-V_(i+1).
```

Flipping source boundary signs on a collection of blocks changes the
signed numerator g to g-2*sum w_i. A block contributes just the
difference of its two V endpoints. If both unit S and U are ordinary,
periodic target acceptance is equivalent to

```text
sum of flipped w_i == 3^t*U_0 (mod D),
```

together with every legality condition. Without ordinary S the target
signed residue is -F modulo D, not zero. The block law proves transport
of integer corrections; it does not produce compatible block endpoints.

Boundary signs are themselves insufficient in occupied controls. The
forcing-5063 source has 32 legal boundary words and no boundary target;
its sole strip target has q=(1,1,1,0,0,0,1) and H=(1,1,1,1,1,1,2),
so an interior height is essential. Complete enumeration and source
transport checks are included in the shared evidence.

## Remaining link and controls

The end-to-end sketch is unchanged at its essential implication:
obtain the two ordinary source coordinates; construct a legal periodic
q with D|N(q), equivalently an accepted endpoint or periodic carry;
then use the existing literal consumer to contradict primitive-period
leastness. The first and last links are held. The middle existence link
is open and equivalent to the commissioned supplied implication. No K
classification or solution is asserted.

The periodic envelope and block identities are tested on the denominator
controls, W1016/W2337, retained actual-forcing legal-word and reset controls,
and forcing 59/2741. L1078 supplies only local averaged paths and is not
an input to a closed-source algorithm. The known primitive 3x-1 and
5x+1 controls lack the even-even antecedent; their doubled words are
nonprimitive with U=0. This is not sign or multiplier separation.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/leastness_controls|leastness comparison]]
separates ordinary S, ordinary U, normalized size and leastness. A
forcing-uniform existence assertion can be false while a unit proof
using forcing-uniform identities remains possible. The preserved
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/joint_returns|joint-return route]]
still lacks an ordinary S fixed point and coverage of arbitrary admitted
sources. Its reset terms cannot be dropped. Neither this reduction nor
finite zero-acceptance tests proves that a global unit selector is impossible.
