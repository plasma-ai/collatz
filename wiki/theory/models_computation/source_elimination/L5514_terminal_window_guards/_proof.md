---
name: theory/models_computation/source_elimination/L5514_terminal_window_guards/_proof
desc: "Native word certificates, exact original guard lifts, rank normalization and signed transport."
tags: []
sources: []
created: 2026-10-28T00:05:00Z
updated: 2026-10-28T00:05:00Z
---

# theory/models_computation/source_elimination/L5514_terminal_window_guards/_proof

***

Use L5513's definitions, with A=A0+DA*j,
A0=121033243190 and DA=125524238436, v2(DA)=2.
The source reaches Y-10, Y=3^A, at original clock N+36 without
rank payment, by L5511. All subsequent ranks are compared with that
same R. No assumption that the old companion's termination absorbs
the source is made.

## Native identities and guards

The retained finite word certificates have the following data. For a
native source word S, T_S(Y-10)=(3^o*Y+c)/2^t. For a native head
word U, T_U(3^(A+d)-1)=(3^(d+p)*Y+c')/2^t.

| j representative | t | d | o | p | next source odd checkpoint |
| --- | --- | --- | --- | --- | --- |
| 0 | 226 | -3 | 110 | 113 | 229 |
| 8 | 536 | -13 | 254 | 267 | 537 |

In both rows c=c' and o=d+p. The common constants are respectively

    271826567861290009750878216355080319044782823912284750810958311249711

and

    123280650223478984853211210652933365135283335513734965783053138267110829141516927250258276762708105230524233501963194856769327934649396663796924242960872199503727.

The evidence assets retain every letter; the checker regenerates them
from modular native trajectories, independently recomposes the displayed
affine constants and verifies the entire words. It exhausts all d in
[-t,t], so its exclusion of earlier formal matches includes every
possible coefficient match at those earlier clocks. This is a finite
exact calculation, not an inference from sampled exponents.

The specified t-letter source word fixes Y modulo2^t. To see uniqueness,
two starts first differing at binary position i have the same first i
letters, and after that common prefix their difference is odd, so the
next letter differs. Squaring and induction give
order(3 modulo2^M)=2^(M-2) for M>=3. Therefore fixing Y modulo2^t
in this progression is equivalent to fixing j modulo2^(t-4). This
gives the guards j=0 modulo2^222 and j=8 modulo2^532. Every
companion word is also fixed, since multiplication by3^d is a binary
unit. Thus the native affine identities hold on those entire infinite
original guards.

The original b=2*3^(A+d-1)-1 is positive, has rank2^(A+d)<R,
and takes one odd step to the head3^(A+d)-1. It meets the source
at clocks N+262/227 or N+572/537 respectively.

## No earlier payment on the stronger guards

It is not enough to compare raw increment ranks at an even endpoint.
The respective strengthened guards fix the source letters through index
229 or537, including that index's odd bit. They require Y modulo2^230
or2^538, equivalently j=0 modulo2^226 or j=8 modulo2^534.
Both checkpoints are far inside W=floor(N/35). L5513 therefore
controls all preceding even runs as well as all odd checkpoints.
Together with L5511's original prefix, no canonical rank decreases
through the meeting.

Suppose a smaller-rank positive companion met at a terminal clock
s<t with companion clock q and s+q<=N/35. Its initial powers of
two either normalize to L5513's odd-companion theorem, producing an
earlier formal match excluded by the complete calculation, or give a
source rank decrease. The latter has just been excluded. No assertion
is made about companion clocks outside this window.

For the j=8 representative, v2(35*3^A-363)=8, checked modulo2^9.
Its first nine letters are OOOOEEEEE and
x_9=(3^4*Y-745)/512. It is the first tested actual exit from the
positive rational OOOOEEEE return. The
[[research/models_computation/recursive_source_guards/_periodic_survivors|return analysis]]
explains why that test is relevant without claiming uniform exit coverage.

## Transport and controls

The positive original atom is 4/R^2. The difference of the literal
source and companion prefixes has boundary delta_n-delta_b and norm
at most N+37+2t. Since R>2^(N-3), the weighted cost is below
256*(N+37+2t)*4^-N, summable on each proved progression. The atom
has been transported, not deleted: absorption still needs the induction
hypothesis for smaller rank. Unmatched original guards retain their
signed terminal flux and their positive atoms.

The original native OO entry at n=3 modulo4 is specific to3x+1.
The first odd image is even for3x-1 and5x+1, so those certificates
fail their literal entry guard. The complete positive control cycles
through5 and17 for3x-1 and through13 and17 for5x+1 retain their
positive mass in the executable checks.
