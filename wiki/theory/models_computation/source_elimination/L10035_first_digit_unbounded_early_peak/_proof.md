---
name: theory/models_computation/source_elimination/L10035_first_digit_unbounded_early_peak/_proof
desc: "A first ternary departure does not bound an early inverse excursion."
tags: []
sources: []
created: "2026-10-29T15:30:00Z"
updated: 2026-10-29T15:40:53Z
---

# theory/models_computation/source_elimination/L10035_first_digit_unbounded_early_peak/_proof

***

## Two finite positive comparisons

Use the L5511 family, its original canonical price R, and source cut four.
Its shifted value there is H(R)=(27R+12)/16. Put W=x+1, so native
inverse letters are E:W->2W-1 and O:W->2W/3 when 3 divides W.
A canonical endpoint has W even and prime to 3.

Take either comparison price R0=124 or R0=220. The ordinary comparison
originals are 123 and 219, and their fourth iterates are 209 and 371.
Complete iteration of every positive integer smaller than the comparison
original reaches the 1,2 cycle and avoids its target. The targets also
reach that cycle, so they are not periodic. Exact complete paths for
all smaller canonical heads are retained, and the checker independently
iterates every smaller integer. This is a finite calculation, not an
invocation of the Collatz conjecture.

Both R0 satisfy R0=28 mod96. At H(R0), each possible first inverse
letter leaves a ternary unit 2, so the second letter must be E.
Writing an inverse value W(R)=aR+b, the root has a=27/16,b=3/4;
after one letter b=1/2, and after two letters b=0. Thereafter b<=0,
because E maps b to 2b-1 and O maps it to 2b/3.

## The complete bounded component

Fix integer P>=7. Enumerate every native inverse word at R0 for which
all leading coefficients a remain <=P, recording its first boundary
edges with a>P. Stop a ternary unit 1 only after testing the endpoint:
all subsequent E steps remain unit 1 and make W odd, so there can be
no further canonical endpoint on that tail.

Every retained W(R0) lies in [2,R0*P]. Beyond depth one this follows
from b<=0; the earlier values satisfy the same bound directly.
Distinct inverse words cannot give the same value: equal lengths
would have the same deterministic forward word, and unequal lengths
would make the target periodic. Thus there are at most R0*P nodes,
with no depth cutoff. Let o_max be their largest O count.

At each canonical endpoint the complete smaller-head check gives
W(R0)>=R0. After depth one, b<=0 then implies a>=1. Hence for R>=R0,

    W(R)-R=(a-1)*(R-R0)+(W(R0)-R0)>=0.          (1)

The exceptional earlier nodes have a>1,b>0 and obey the same conclusion.
No endpoint in this component can become originally cheaper.

For any word with length s and O count o,

    W(R)-W(R0)=2^(s-4)*3^(3-o)*(R-R0).

The guards R=R0 mod3^(o_max+1) and R=R0 mod32 preserve every ternary
unit, native divisibility and parity in the component. The latter
binary guard holds for every family original. Thus every actual path
staying in the component has exactly the retained native choices.
Only E can cross a boundary a>P. At that edge |b|<=2R0*P+1 and

    a-P>=1/(16*3^o_max).

It follows that

    R>16*(2R0*P+1)*3^o_max                       (2)

puts every boundary value above P*R. An actual inverse path whose
shifted peak is at most P*R cannot leave the component for a paying
branch. Unit-one tails remain harmless. Equation (1) proves the
claimed absence of a cheaper endpoint inside this peak allowance.

## Fixed ordinary lifts with a later native payer

The family and its entry are supplied by
[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511]].
The elementary identities and actual binary payment supplied by
[[theory/models_computation/source_elimination/L10032_unbounded_early_inverse_peak/_index|L10032]] are

    R_j=1 mod3,  R_j=28 mod32,
    v3(R_j-R_j')=1+v3(j-j'),
    v2(3^A_j-3^A_j')=4+v2(j-j').

Digit lifting makes R_j=R0 mod3^(o_max+1) a unique j class modulo
3^o_max. Combine it by CRT with

    j=326211293769454532 mod2^117.

There are infinitely many ordinary nonnegative representatives, and
R_j tends to infinity among them. Therefore (2) holds for infinitely
many fixed originals. The ternary guard gives v3(R_j-28)=1 and
(R_j-28)/3=2 mod3 for R0=124, or 1 mod3 for R0=220.
If necessary the ternary guard can be strengthened to exponent 2;
the component already contains an O branch, so o_max>=1.

The binary guard fixes the actual terminal merger of 3^A-10 with
3^(A+13)-1 at relative clock 121. The head 2^(A+13)-1 has price
2^(A+13)<2^(N-1)<R, and the full native clocks are N+157 and A+134.
This proves the later payment for every constructed original. The
source is chosen before replay; independent finite lifts are not
asserted to define one infinite surviving integer.

## Reproduction and scope

The complete first-test components are:

| R0 | P | Nodes | Boundary edges | o_max |
|---:|---:|---:|---:|---:|
| 124 | 32 | 88 | 28 | 13 |
| 124 | 1024 | 2067 | 594 | 27 |
| 220 | 32 | 111 | 34 | 11 |
| 220 | 1024 | 2518 | 729 | 32 |

For each, the shared evidence reconstructs the full tree, fixes a
retained ordinary CRT representative, checks every transferred native
unit and boundary, and replays the signed later merger.
The proof excludes a finite peak bound that depends only on the first
nonzero ternary departure depth and digit, even when that depth is one.
It leaves open a bound using more of the original, an adaptive later
cut, arbitrary unequal clocks, and actual rank decrease. The result
uses a positive comparison integer's complete finite smaller bank;
it is not a rational-cycle argument for global nonpayment.
