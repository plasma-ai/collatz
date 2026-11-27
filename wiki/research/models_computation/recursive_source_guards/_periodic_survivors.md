---
name: research/models_computation/recursive_source_guards/_periodic_survivors
desc: "Exact periodic obstructions to pair drift and a contracting-block or original-exit replacement with a successful first certificate."
tags: []
sources: []
created: 2026-10-28T00:05:00Z
updated: 2026-10-28T00:05:00Z
---

# research/models_computation/recursive_source_guards/_periodic_survivors

***

The [coverage sketch](_coverage_compiler.md) keeps one positive original
n, R=rho(n) and atom throughout changing meetings. The statements and
calculations here are author-recorded. They locate failures of stream-only
renewal and retain a tested repair; they establish no global coverage.
All finite witnesses and their exact replay are in
[the window evidence](evidence/_index.md).

## Pair state and both absorption gates

For the terminal source x_0=Y-10 and a head y_0=3^d*Y-1,
write e=d+p-o and D=y-3^e*x after equal head clocks, with p,o
the respective native odd counts. All denominators of D are powers
of3. Use its parity in the odd-denominator rationals. For source bit b,

| parity of D | b | next e | next D |
| --- | --- | --- | --- |
| even | 0 | e | D/2 |
| even | 1 | e | (3D+1-3^e)/2 |
| odd | 1 | e-1 | (D-3^(e-1))/2 |
| odd | 0 | e+1 | (3D+1)/2 |

These follow by substituting the two native affine steps. The initial
state is (d,10*3^d-1); formal absorption is (0,0). There are exactly
two possible first-entry gates:

    (e,D,b)=(1,1,1),   (-1,-1/3,0).

Same-parity updates with e=0 cannot send a nonzero D to zero; the
opposite-parity formulas give the two displayed gates. A unique-gate
rule is false: the positive example x=4,y=1 uses the second gate,
as do both [terminal guard certificates](../../../theory/models_computation/source_elimination/L5514_terminal_window_guards/_index.md).

## Unbounded-period negative survivor streams

For k>=4 put

    Q=3^k-2^(k+1),
    x=-(3^k-2^k)/Q,
    Y=x+10=9-2^k/Q.

Here Q is positive odd, 0<Y<9 and Y=9 modulo16. The native
rational cycle from x is O^k E. Its first k+1 points are
-1-2^(k-i)*3^i/Q, i=0,...,k; their parities are k odd letters
followed by an even letter, and that final even step returns x.
All points are below -1 and the least parity period is k+1.

If x_t=(3^o*Y+c_t)/2^t, then

    c_t=2^t*x_t-3^o*Y < -2^t.

Every formal iterate of -1 is at least -1: O fixes -1 and both
affine letters preserve the interval [-1,infinity). Thus the pure-exponent
grammar requires c_t>=-2^t. These rational streams exclude all
exponents at all clocks. No classification by a fixed finite list of
bounded-period survivor cycles can cover them.

Each finite prefix nevertheless has positive original lifts. Since
Y=9 modulo16, the elementary order formula for3 modulo2^L gives
a unique exponent A=2 modulo4 modulo2^(L-2). The original step
DA has valuation2, hence a j modulo2^(L-4) satisfying
3^(A0+DA*j)=Y modulo2^L. The evidence retains exact L=128 lifts
for k=4,5,7,11,19. These are varying positive integers, not one
fixed positive counterexample.

The center Y=9 alone admits v2(3^A-9)=2+v2(A-2), for even
A!=2, by elementary squaring. For a general center P/Q, the available
integer-size estimate is only
v2(Q*3^A-P)<=log_2|Q*3^A-P| when the integer is nonzero.
It is O(A+log|P|+log Q), not O(log A). A sharper estimate together
with control of changing center heights is an unsupplied input.
The unbounded-period family is the first test showing why the fixed
center argument cannot simply be reused. No external theorem is assumed.

## Positive periodic renewal and its exact failure

For L>=7 the rational source fixed point of O^4 E^(L-4) is
x=65/(2^L-81)>0, with Y=x+10=9 modulo16. A complete forced
compiler calculation through600, with every d in[-600,600], gives:

| L | first nonnegative constant | first match (t,d) through600 |
| --- | --- | --- |
| 7 | 30 | (48,7) |
| 8 | 19 | none |
| 9 | 19 | (19,1) |
| 10 | 14 | none |
| 11 | 13 | (149,-33) |
| 12 | 13 | (54,-9) |
| 13 | 14 | none |
| 14 | 15 | none |
| 15 | 16 | (16,-1) |

In particular positivity of the offset does not guarantee a merger
within581 further letters. This finite result says nothing about
eventual all-exponent renewal.

For L=8, x=13/35 and Y=363/35. At phase zero, if the companion's
next eight native letters have odd count p and additive constant K,
then substitution into x=(81x+65)/256 gives the exact return

    e'=e+p-4,
    D'=(3^p*D+K-65*3^e')/256.

The native residue of y=3^e*x+D modulo256 chooses the word;
p and K are not free controls. For every e divisible by12 the state
(e,(1-3^e)*13/35) has y=x and is fixed by this return. Only e=0
is formally absorbing. Divisibility by12 ensures that D has only
powers of3 in its denominator, as required by the original pair state.
The same formula is fixed for other e in the larger odd-denominator
state space, but those states are not asserted reachable here. Some
nonzero states are reachable from initial
pure-exponent companions: d=-7 meets the rational source numerically
at clock30 with e=-12; d=55 does so at486 with e=60, from a
positive initial companion. Consequently a strict per-chain drift
away from every nonabsorbing state is false. This does not refute
the statement that some exponent eventually absorbs.

For every d in[-80,80] an all-time exclusion is available. The checker
follows exact rational values until either a numerical meeting with
nonzero e, after which e stays fixed, or a repeated pair(y,t modulo8)
disjoint from the source, after which no numerical meeting can occur.
All161 inputs reach one of these certificates by clock921:18 meet
with unequal coefficients and143 enter disjoint periodic pairs.
No cutoff is interpreted as exclusion. At a numerical meeting,

    (3^(d+p)-3^o)*363=35*(c_source-c_companion),

so 3^e=1 modulo35 and e is a multiple of12, the exact order.
This does not force e=0. These are all-time results on a finite
exponent palette at a rational source; an all-d classification is open.

An odd-modulus quotient with companion bits allowed freely is a sound
overapproximation for unreachability. It does not separate the target
on the tested moduli5,7,11,13,17,19,25,35,49,121: the target is
reachable at depths3,1,4,3,6,3,3,7,7,10 respectively. This failure
leaves open quotients that retain native binary constraints and the
exact exponent. It is not an obstruction to every modular method.

## Repair by original rank payment or an actual exit

For an actual positive integer terminal Y-10, k native OOOOEEEE
blocks give

    x_(8k)=13/35+(81/256)^k*(Y-363/35).

Each complete block strictly decreases the positive integer value,
since the fixed point is below1. In the original progression let
k0=ceil(N/24)+5. If k0 complete blocks occur, then
rho(x_(8k0))<R. Indeed81/256<1/3 and
A-k0<=5N/8-3; using3^5<2^8 gives

    3^(A-k0)<2^(N-24/5)<2^(N-4),
    x_(8k0)<1+2^(N-4),
    rho(x_(8k0))<=x_(8k0)+1<2^(N-3)<R.

All N exceed the small thresholds. This conditional native-block
theorem asserts no populated original guard with k0 blocks. It gives
an exhaustive alternative for one fixed original: rank payment during
the contracting run, or an actual exit before8k0. A uniform O(log A)
shadow bound is unnecessary for this alternative. Exit coverage is
still required and R must not be reset.

The first block has the exact nonempty original guard Y=25 modulo256,
equivalently j=8 modulo16, and endpoint(81Y-745)/256. The integer
calibration A=22 sends31381059599 to9929163389 in that block; it
is only a check of the algebra. The actual j=8 original exits after
eight letters, and L5514 supplies its clock536 merger with a new
companion on a full original guard. Thus carrying the integer exit
into the corrected compiler survives its first test despite the
rational fixed states. Uniform exit rules for variable k and exit
phase remain open.

## Whole-source obligation

The next construction is a reusable transition for these exit states,
or a recursion with progress measured against the original R or its
original atom. For a general checkpoint z*3^K+a with positive odd
3-free z, the odd-companion algebra has error below(|a|+3)*6^u.
If this is below3^K/2 and

    z*3^K*2^(-t-1)*((|a|+3)*6^u)^(-log_3(3/2))>R,

then a smaller-rank odd companion must have the same core z and the
form2^g*3^h*z-1. This is a conditional interface, not a theorem
that every unresolved original enters it. Even normalization remains
separate. Supplying all other entries and excluding infinitely many
unresolved transitions of one fixed original are still unknown.
Neither binary cylinder counts nor the signed cost of the proved
subfamilies bounds remaining original-source mass.
