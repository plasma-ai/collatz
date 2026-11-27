---
name: theory/models_computation/L9573_finite_lookahead_native_compilers/_proof
desc: "Uniform native affine compilers with one or two future symbols have exact minimax source slope 153/16."
tags: []
sources: []
created: 2026-10-28T20:18:16Z
updated: 2026-10-28T20:18:16Z
---

# theory/models_computation/L9573_finite_lookahead_native_compilers/_proof

***

Put p=243, q=128 and r=p/q. Inputs obey qg'=pg+106+epsilon
with their exact integer guards. Let a compiler read the next t input
digits. At state s it uses

    y_j = u_s g_j + c_s, u_s>0,

and at each de Bruijn transition s->s' emits a nonempty native shortcut
word. Every source in the state's exact q^t-cylinder must give an integer
y; every transition preserves the affine endpoint identity. This is a
specific uniform compiler class, not an assertion about all arithmetic
operations on one hypothetical integer.

Integrality on those cylinders implies u_s=U_s/q^t, U_s positive integral.
If U_s has 2- and 3-exponents a_s,b_s, the native edge multiplier forces
all U_s in the strongly connected graph to share the same prime-to-six
part and forces

    edge length = 7+a_s-a_(s'),
    odd count   = 5+b_(s')-b_s.                     (10.1)

Both quantities are checked for validity and the length must be positive.
This permits variable output lengths. Along a state cycle of m edges,
the output has exactly 7m steps and 5m odd inputs. Along an arbitrary
infinite input, the total output time is 7j+O(1), and the compiled orbit
diverges if the original does.

## One-symbol optimum

The comparison orbit 17g+12 has a smaller intermediate value at time one
for epsilon=0 and at time four for epsilon=1. Taking these values gives

    z_0(g)=(17g+12)/2,
    z_1(g)=(153g+113)/16.

The required integrality follows respectively from g=18 and 87 modulo 128.
The complete native transition table is

| Input-state transition | Output word | Length | Odd count |
| --- | --- | --- | --- |
| 0->0 | 1111100 | 7 | 5 |
| 0->1 | 1111101100 | 10 | 7 |
| 1->0 | 1110 | 4 | 3 |
| 1->1 | 1111100 | 7 | 5 |

This is an explicit operation outside the constant-output-profile model.
Its largest source slope is 153/16. Every infinite compiled chain is an
ordinary integer Collatz orbit and is eventually positive and unbounded.
Sign invariance of the shortcut map then makes its initial integer positive
as well. All four transition guards and both affine endpoints were checked
on every length-six input word at its unchanged original source.

The slope bound is sharp within the one-symbol compiler class. A better
compiler would have 1<=U_s<=1223, since q=128. The two constant-input loops
must be among the 21 native 7/5 words. Their affine fixed-point equations
and source integrality reduce the possibilities to a finite list. Testing
through U_s=1224 gives 223 and 226 state candidates. Exact cross-edge
composition leaves exactly the table above and no strictly better choice.
The parameter bound is forced by a claimed improvement; it is not a
heuristic search cutoff.

## Two-symbol optimum

States are
00,01,10,11 and u_s=U_s/16384. To improve 153/16 requires
U_s<156672. Constant states have 7/5 return words; the 01,10 cycle has a
14-step/10-odd return word. For each such periodic state, with input return
offset C_s and D=p^m-q^m, its constant must be

    c_s=(u_s C_s-B_s)/D,

where B_s is one of the complete native return-word offsets. The source
residue r_s imposes u_s r_s+c_s integral. These conditions give all possible
state constants, with no replacement of the source at a join.

Through U_s=156672 the complete state lists have sizes
28612,3663,3674,28612. There are 508 shared prime-to-six parts. The exact
native-edge join makes 4120 tests and leaves exactly one complete compiler:

    u_00=u_01=17/2,       c_00=c_01=6,
    u_10=u_11=153/16,     c_10=c_11=113/16.

It is the one-symbol compiler with the extra bit ignored. All 128
length-seven native input words were replayed through the resulting graph.

The exact minimax slopes at t=1 and t=2 are both 153/16. A proposed
induction with strict improvement at every lookahead extension already
fails at 1->2. This does not prove a lower bound for every t, and no claim
that arbitrary rational or nonlocal operations reduce to this class is made.

## Why the finite search is complete

A rational affine function integral at every source in a residue class
modulo q^t has slope U/q^t with integral U. Comparing the coefficient of
g along an edge gives

    3^k/2^n = (p/q) U_(s')/U_s.

Prime factorization proves the common prime-to-six core and (10.1).
Following a state cycle telescopes the potentials; its length and odd
count are forced, irrespective of its individual edge lengths.

For t=1 both states have constant self-loops. If b is their native
offset, the fixed-point equation is c=((106+epsilon)u-b)/115.
At the guard residue r_epsilon the integral value is
(H_epsilon U-b)/115, where H_0=17 and H_1=79. Thus enumerating
1<=U<=1224 and the complete 21-word alphabet includes every state
of a putatively better compiler.

For t=2 use the cycles 00, 11, 01->10->01 and its rotation. For each
state let m be that cycle length, C its input offset,
D=p^m-q^m and r_s its source residue modulo q^2. Then

    c=(u C-b)/D,
    u r_s+c = [U (D r_s+C)/q^2-b]/D.

The integer (D r_s+C)/q^2 is computed exactly. Enumerating all return
offsets b and 1<=U<=156672 therefore lists every possible state,
including cases with denominators that cancel. For each shared core,
the edge lengths and odd counts are forced by the potentials. The
remaining offset is determined by endpoint equality. It is checked
by decoding its unique parity cylinder and recomposing the literal word.
All eight graph edges are tested. No bound on edge lengths beyond their
forced values, and no bound on source height, is imposed.

For each surviving edge, the slope identity and computed offset establish
the affine endpoint equality identically in g. Both endpoints are integers
on the entire input edge cylinder. A composed shortcut word has exactly
one source residue modulo its power-of-two denominator, and endpoint
integrality recovers that residue and all intermediate parities. Hence
the checked native word is valid on the entire cylinder, not only on the
displayed replay sources.

The finite enumeration leaves the displayed compiler and no other
compiler at or below that bound. The exhaustive loops, expected lists,
offsets and native replays are retained together in the executable
evidence. A greater lookahead or a source-conditional/nonlocal operation
is outside this finite minimax theorem.
