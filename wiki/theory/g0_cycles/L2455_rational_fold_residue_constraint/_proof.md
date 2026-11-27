---
name: theory/g0_cycles/L2455_rational_fold_residue_constraint/_proof
desc: "The noncommuting normal rows force all denominator residues, and exact constant-block cycle periods contradict that quotient."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2455_rational_fold_residue_constraint/_proof

The constants a,b are fixed. In sigma_s(x)=(a x+c)/(b 3^d), use
m=c when d>=0 and m=c 3^(-d) when d<0, so the stored state (d,m)
is integral. The forced target bit is f=(e+m) mod2. The next d is
d'=d+e-f; the normalized carry is

    m'=(3^e m+b 3^d' f-a e)/2,               d,d'>=0;
    m'=(3m+b-3a e)/2,                       d>=0,d'=-1;
    m'=(3^f m+b f-a 3^(-d') e)/2,            d<0.

These formulas are equivalent to sigma_next T_e=T_f sigma_s.
Every denominator is odd, so the parity rule is literal whenever
the source bit is literal. No integrality modulo b is assumed away.

## The complete residue quotient

Each state has a unique residue r_s modulo b on which its value has
no b in the denominator. In the unnormalized notation it is
r_s=-c/a modulo b; powers of three and a are invertible modulo b.
The row identity implies

    r_(P s)=(9r_s+5)/8,
    r_(Q s)=(27r_s+23)/32                 modulo b.       (1)

Both maps are permutations of Z/bZ. Therefore the finite nonempty
set of residues of a closed state set is invariant under their
inverses too. If F and G denote these affine permutations, then

    FG(x)-GF(x)=3/16.

Consequently FG(GF)^(-1) is translation by 3/16, a unit modulo b.
Its orbit contains every residue. Hence the state set covers all
b residues and contains at least b states. In particular a fold
with b>1 cannot have a synchronizing memory: a word acts as a
permutation on this residue quotient and cannot collapse it.

## What constant-block periodic states would require

Suppose a state is periodic under P with least period r. Evaluate
its affine map at the literal P-fixed source -5. Its target is a
negative rational shortcut cycle with A=3r and K=2r. Its denominator
divides a power of three times b, and its cycle conductor is prime
to three. Thus z=-b sigma_s(-5) lies on a positive ordinary cycle
of the shortcut 3x-b map. Its primitive shortcut period is 3h and
odd count 2h for some h. After h source P blocks the target value
and d both return, so c returns as well. Therefore r=h exactly.

Similarly, a state of least Q-period r, evaluated at 23/5, gives
a positive ordinary 3x+5b cycle through z=5b sigma_s(23/5), with
primitive shortcut period 5r and odd count 3r. The three-power
denominator clears by the same conductor argument. The assertions
concern the ordinary integer z, not an assumed integer source 23/5.

These possible target cycles have small odd minima. For 3x-b with
A/K=3/2, an odd minimum m>=6b would give

    sqrt(8) = geometric_mean(3-b/z_i) >= 17/6,

contrary to 288<289. Thus m<6b. For 3x+5b with A/K=5/3,
m>=29b would give

    2^(5/3) = geometric_mean(3+5b/z_i) <= 92/29,

contrary to 32*29^3>92^3. Thus m<29b.

The evidence follows every positive odd start below the applicable
bound until it reaches an already resolved path, becomes nonpositive
in the minus case, or closes. No upper bound is placed on visited
heights. A step guard causes failure rather than silently declaring
an unresolved orbit harmless. Every required start resolves.

For each denominator below the indicated census has only state period
one among the cycles with the required A/K ratio. The last column
exhibits a longer period in the source residue permutation (1).

| b | Constant input | Required longer residue period |
| --- | --- | --- |
| 5 | P | 4 |
| 7 | P | 3 |
| 11 | P | 10 |
| 17 | Q | 16 |
| 19 | P | 18 |
| 23 | P | 11 |
| 29 | Q | 14 |
| 31 | Q | 10 |
| 37 | P | 36 |
| 53 | P | 52 |
| 59 | P | 58 |
| 71 | P | 35 |
| 73 | P | 6 |
| 79 | P | 39 |
| 83 | P | 82 |
| 101 | P | 20 |
| 217 | Q | 30 |
| 449 | P | 56 |
| 503 | P | 251 |
| 583 | P | 260 |

Choose a state in that residue orbit, which exists by the complete
quotient. Repeated constant input eventually reaches a periodic
state, whose period must be a multiple of the residue period.
The census allows only period one, a contradiction. This proves
the listed exclusions without a multiplier or state search box.

It would be false to assume that rational-denominator P states are
always fixed. For b=217 the ordinary 3x-217 cycle with odd minimum
313 has 36 odd vertices and shortcut length 54. With a=1,b=217,
the state (d,m)=(0,-308) sends -5 to -313/217 and has P-period 18.
This exact control is replayed; the Q census, not a
fixed-P assertion, excludes b=217.

## A conditional supplier that permits several source turns

The residue argument also removes a real integrality issue from
finite rational folds at unexcluded denominators. Suppose S is
closed under the whole source alphabet, including P,Q, and w is
one positive ordinary cycle of totals K,A. Choose at an ordinary
source cut a state with its residue guard satisfied. Its target
initial value has only a power of three in the denominator.
Iterating w in the finite state set eventually closes a state after
r source turns. The target then has totals rK,rA and positive
conductor. Its remaining three-power denominator clears, so it is
a positive ordinary periodic orbit. If A<2K it is nontrivial.

If, in addition, every possible periodic state at a source minimum
m satisfies sigma_s(m)<m, the resulting ordinary target has a smaller
minimum. This contradicts a choice of source minimizing its ordinary
minimum among all nontrivial positive cycles. Positivity at the
periodic target follows from its positive conductor. A finite list
of target phases before or after that cut can supply the same strict
comparison instead of sigma_s(m) itself.

This is a separate minimum-rank argument. It supplies no inequality
between the primitive exit counts of the original source and a
target assembled after r turns. In particular it cannot be substituted
for a missing one-turn exit comparison. The positive rational
minimum-increase control in
[[theory/g0_cycles/L2454_contextual_long_return_descent/_proof|the long-return
dictionary]] prevents treating minimum decrease as automatic.

## Controls and limits

The constants -5,23/5,3/16 and the two census bounds use multiplier
three and forcing plus one. The negative-source calculation explicitly
retains genuine ordinary 3x-b cycles rather than excluding them.
The four 3x-1 and 5x+1 comparison cycles remain literal in the evidence.
No argument here changes the H19 nesting, normalized alias examples
or arbitrarily long ordinary open continuations.

Only a uniform finite state set closed under both normal blocks is
excluded at the listed denominators. Context-dependent restrictions,
unbounded states, other denominators, dyadic slope phases and a
selector using one ordinary closed source are not excluded. The
conditional minimum supplier still needs its actual finite closed
set and strict minimum comparison.
