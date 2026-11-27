---
name: theory/g0_cycles/nonlinear_supported_generation/L9108_junction_charge_and_exchange/_proof
desc: "Affine deviation composition, rotation integrality, mixed gaps and disjoint additive carry changes."
tags: []
sources: []
created: 2026-10-28T13:33:06Z
updated: 2026-10-28T13:33:06Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9108_junction_charge_and_exchange/_proof

***

For a positive-exponent word w=(a_0,...,a_(k-1)), put

    A=sum a_i,
    C(w)=sum_(j=0)^(k-1) q^(k-1-j)*2^(a_0+...+a_(j-1)),
    D(w)=2^A-q^k.

Composition of the affine rows gives F_w(x)=(q^k*x+d*C(w))/2^A.
When D(w) is nonzero its fixed point is d*C(w)/D(w). In the following,
source arcs belong to one actual positive integer cyclic source; they
may be repeated or overlap, and they need not partition that source.

## Junction charge

Let arc v_i have length l_i, exponent sum A_i, source start s_i and
source end e_i. Set g_i=e_i-s_(i+1), cyclically. The target deviation
delta_i from s_i at the start of arc i obeys

    delta_(i+1) = (q^l_i/2^A_i)*delta_i + g_i.

Composing around the target and multiplying by 2^(sum A_i) gives

    D'*delta_1 = sum_i 2^B_i*q^h_i*g_i,
    B_i=sum_(j<=i) A_j,       h_i=sum_(j>i) l_j.

Since delta_1=x'-s_1 and x'=d*C(w')/D', the same charge is
d*C(w')-s_1*D'. In particular, because s_1 is an integer,

    D' divides the charge  iff  D' divides d*C(w').

This is the full modulus, including prime powers. For native offset d,
the equivalent carry modulus is |D'|/gcd(|D'|,|d|); for ordinary d=1
it is |D'| itself.

For the left rotation w^+ of a word starting with a_0, direct expansion
gives q*C(w)+D'=2^a_0*C(w^+). Since D' is odd, divisibility of d*C(w)
by D' passes to every rotated carry. Each C(w) is odd, as is d, so
every integral rotated fixed state is odd. The displayed identity then
shows that the transition exponent is exactly the prescribed positive
exponent. All carries are positive, hence all fixed states are positive
exactly when d/D'>0. This proves the integral-cycle criterion, possibly
with a repeated word whose primitive cycle is shorter.

## Minimum descent and its limitation

If D'>0 and every g_i is nonpositive with at least one negative, the
charge formula applied at each cyclic arc boundary gives delta_i<0:
each weight is positive. Inside an arc a deviation is multiplied by a
positive factor, so it remains negative at each intermediate state.
If the selected arcs include the original global minimum, the target
minimum is smaller. Integrality, positivity, support and nontriviality
of an ordinary target still have to be checked separately.

For a complete partition of a source cycle, the multisets of arc ends
and arc starts coincide. Under every permutation of the arcs,
sum g_i=0. Consequently g_i<=0 for all i forces every g_i=0, which
does not give strict descent. A more general selection must allow mixed
signs and compare actual global minima; rejecting every mixed-sign
packet would discard valid native descents.

## Equal-clock block exchanges

If disjoint blocks u_j are replaced by v_j with the same length and
exponent sum individually, the powers of 2 and q preceding and following
every block remain unchanged. Expansion of C therefore gives the exact
additive formula

    C(w_new)-C(w_old)
      =sum_j 2^prefixA_j*q^suffixk_j*(C(v_j)-C(u_j)).

For an adjacent swap at positions i,i+1, with positions starting at zero,
the local carry changes from q+2^a_i to q+2^a_(i+1). Its contribution is

    q^(k-2-i)*2^prefixA_i*(2^a_(i+1)-2^a_i).

Independent block choices can thus be joined by their exact residues.
The identity does not guarantee a nonempty accepted combination, convert
a signed collision to nonnegative occupation, or pay any target prime.

## Exact support failure with a coupled repair

For q=3,d=59, take the actual source cycle

    (185,307,245,397,625,967),    w=(1,2,1,1,1,4).

Replace the local block (2,1,1) by (1,1,2). Its carry changes from
29 to 19, so the full carry changes from 925 to 745 by
2*3^2*(19-29)=-180. The unchanged conductor is 295, giving

    185+59*(-180)/295 =149.

The target is the genuine native cycle

    (149,253,409,643,497,775),    w'=(1,1,1,2,1,4).

Its effective conductor is 5, so this is not conductor absorption by
the offset. It is a strict minimum descent. Its unpaid target primes
are exactly 11,23,31,71,149,409,643, so it is not a supported target.

The same target, rotated to start at 253, is obtained by concatenating
source arcs (start index,length)=(0,1),(0,2),(4,3), where index zero
is 185. The word is (1,1,2,1,4,1) and the junction gaps are
(122,-380,122). The charge is 295*(253-185); the target's global
minimum is still 149. This illustrates both valid mixed gaps and the
distinction between an anchored initial value and global minimum.

For an ordinary source this particular single triple replacement would
require D to divide 10: the weighting factor is a unit modulo D, since
D=2^A-3^k is prime to 6. It cannot transfer integrality when D>13.
This statement classifies that single local change, not longer coupled
changes or source-dependent nonlinear operations.

**Verification.** The general statements have the author proofs above.
The finite witness checker recomputes both native cycles, all carries,
the arc concatenation, its charge and its unpaid primes. The argument
does not assert a universal supported ordinary descent.
