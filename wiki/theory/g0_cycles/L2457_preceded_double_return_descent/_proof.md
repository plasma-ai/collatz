---
name: theory/g0_cycles/L2457_preceded_double_return_descent/_proof
desc: "The complete author argument, precise coverage and controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2457_preceded_double_return_descent/_proof

***

Use the shortcut words P=110, Q=11010, O=1 and R=Q O P P Q.
A state (d,c) denotes sigma(x)=(211x+c)/3^d. The full table is
as follows; each entry is the target word and successor state.

| State | (d,c) | P output,next | Q output,next | R output,next |
| --- | --- | --- | --- | --- |
| a | (4,-565) | 001, e | 00111, b | 00111101011010011, f |
| b | (4,-436) | 100, g | 10010, h | not admitted |
| c | (4,-430) | 110, a | 11001, b | 11001101011010011, f |
| d | (4,-355) | 011, c | 01110, d | not admitted |
| e | (5,-646) | 101, e | 10111, b | 10111101011010011, f |
| f | (5,-598) | 101, g | 10110, h | not admitted |
| g | (5,-592) | 110, e | 11011, b | 11011101011010011, f |
| h | (5,-436) | 111, c | 11110, d | not admitted |

## Coverage of the cyclic grammar

The states a,c,e,g remember predecessor P; b,d,h remember Q;
f remembers R. Every P row ends in the first class, every Q row
in the second, and every R row in f. Thus R is available exactly
when its preceding macro is P. There are eight recurrent context
states and twenty admitted rows, with no transient seeds required.

For every legal context of four macros, applying the table to all
compatible starting states gives one endpoint. The complete list
has 41 contexts. The evidence enumerates all strings of length four,
rejects precisely those with an internal Q R or R R pair, and
checks nonempty singleton endpoints for every remaining string.
It also checks the shifted-context law for every legal fifth macro.
Assign to each source boundary the state determined by its preceding
four macros. This gives a closed state chain in one source turn.
For shorter cycles the periodic prehistory supplies the four-symbol
context; the target still reads only one actual source turn.
Three-symbol contexts do not suffice: one of the17 legal contexts
has two possible endpoints. This does not affect the four-context law.

## Complete boundary exit count

Source counts are E(P)=1, E(Q)=2 and E(R)=6; no source exit crosses
a macro boundary. For a table row v let I(v) be the internal number
of 10 pairs in its output. For consecutive admitted rows u,v, put
B(u,v)=1 when u's last output bit is 1 and v's first is 0, and 0
otherwise. The table has 48 admitted consecutive row pairs. Every
one satisfies

    E(source(v))-I(v)-B(u,v) >= 1_(source(v)=R).

This is a zero-potential certificate: no hidden cycle or mean-weight
estimate is needed. The evidence recomputes all 48 inequalities from
the literal outputs. Summing them over the complete source turn
saves at least the number of R blocks, which is positive by hypothesis.

## One source turn and ordinary transfer

For a literal bit word v of length A and K ones, write
F_v(x)=(3^K x+N(v))/2^A and Delta=2^A-3^K. Closing a state
chain sigma_(i+1) F_source=F_target sigma_i in one source turn
forces the same total K and A: state slopes change by 3^(f-e)
and return to their starting value. Its constant identity is

    N(target)=alpha N(source)+beta Delta,

where sigma_0(x)=alpha*x+beta has coefficients in Z[1/3].
The actual ordinary source has Delta dividing N(source), and
gcd(Delta,6)=1. Its target value is both in Z[1/3] and a rational
with denominator dividing Delta, so it is an integer. Every target
intermediate vertex is likewise integral: its denominator can divide
only powers of six and the same conductor. The word supplies its
literal parity at every step. Since Delta>0 and its numerator is
positive, the whole target cycle is positive.

Every source macro here has A<2K, and summing preserves that strict
inequality. The target therefore cannot be a repetition of the trivial
10 cycle. Taking its primitive root cannot increase its number of
presented exits. A strict saving contradicts selection of a nontrivial
ordinary source with least primitive exit count. A periodic extension
used only to read a short cyclic context does not repeat the actual
source turn or manufacture a rank saving.

## Scope and controls

Every admitted R has precisely the stated P predecessor. R after Q
or R, and Q O P^j Q with j>=3 after P, are not silently added.
The construction carries all incoming and outgoing equations, and
does not rely on reset of an arbitrary open continuation. Its
positive-conductor and ordinary-source transfer distinguishes the
cycle conclusion from the rational and signed controls. Multiplier
five changes the affine equations. The native comparison cycles
remain in the evidence.

**Verification record.** Complete author table, context enumeration
and boundary certificate, with exact arithmetic. No independent
review is recorded.
