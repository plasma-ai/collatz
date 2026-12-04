---
name: theory/g0_cycles/shifted_gcd/L10135_periodic_zero_source_extension/_proof
desc: "Exact periodic residues, matching valuations, carry controls and all-radius constant-context exclusions."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:48:47Z
---

# theory/g0_cycles/shifted_gcd/L10135_periodic_zero_source_extension/_proof


**Standing: exact symbolic identities and an all-radius constant-context
exclusion proved; the general ordinary first return remains open.**

Keep a=3^266, b=2^422 and
K=1551848006402113504948370330097145984603738386486617026684794267558205.
For an ordinary source set
Z=2^17*(3^82*u+N_source), where
N_source=11839660693375499763094865902530833059878748532867040171455559530.
The map is Psi(Z)=3^(v2(Z)-156)*odd(Z)+K. The argument retains the
full radius and first unspecified input. The adjacent evidence checks
u=2 modulo 243 along every prescribed physical row for the actual K.

Write a_i=3^(266+w_i), b_i=2^(422+w_i). Starting with P=Q=1,
S=0, append a letter by S <- a_i*S+b_i*Q, P <- a_i*P,
Q <- b_i*Q; the complete affine map is (P*Z+K*S)/Q.
A radius-j context specifies the bits w_-j,...,w_j. Its future
valuation class has modulus 2^(1+sum_(i=0)^j(422+w_i)); its past
class has modulus 3^(266+sum_(i=-j)^(-1)(266+w_i)). Their unique
combined least nonnegative representative is rho. These are the
[[theory/g0_cycles/shifted_gcd/L10124_common_coast_phase_packing/_index|complete context congruences]].
The extra input at j+1 is required to make an edge of this full graph.

Let a complete binary word w have length m and positive closing data
P,Q,D=Q-P, Z_0=p/q=K*S/D in lowest terms. For any r>=1, take its
periodic context of radius j=r*m-1. Its full modulus is

    M_r=2*(P*Q)^r/3^w_0.

The same proof as L10130 gives 0<p<M_r and

    q*rho_r=p+M_r*k_r,
    k_r=(-p*M_r^(-1) mod q),      0<=k_r<q.

For q>1, gcd(k_r,q)=1 and in particular k_r>0. For q=1, k_r=0.
The radius update is the exact finite-residue recursion

    k_(r+1)=(P*Q)^(-1)*k_r mod q.                 (3)

The zero source rho_r already has r*m prescribed physical inputs.
After those inputs its actual ordinary endpoint is

    Y_r = [p+(2*P^(2r)/3^w_0)*k_r]/q.             (4)

This follows by applying the affine r-lap map to rho_r-Z_0;
(P/Q)^r*M_r=2*P^(2r)/3^w_0. The coefficient multiplying k_r in
(4) has two-adic valuation exactly one. Since v2(p)=422+w_0,
the endpoint has the next **same periodic letter** if and only if

    2^(422+w_0) divides k_r.                      (5)

To check the boundary of this equivalence: if v2(k_r)=421+w_0,
the two terms in the numerator have the same valuation and cancel
to a strictly higher valuation, so this is the wrong letter, not
an allowed equality case in (5). If v2(k_r) is smaller, that term
sets the lower valuation; if it is larger, p sets the required one.
An extra letter of either binary type requires k_r=0 or
2^421|k_r, but that weaker condition is not sufficient for both
possible first letters and is not used as an exact substitute.

More generally, let S_t be the sum of the first t dyadic exponents
in the cyclic word, with S_0=0. Exactly t additional periodic inputs
are followed precisely up to the largest t for which

    S_t <= v2(k_r),                               (6)

when k_r>0. At each step the error from the rational reference
is multiplied by an odd numerator and divided by that dyadic
denominator, so (5) iterates with the full cumulative exponent.
For q>1, k_r<q<=D<Q=2^S_m. Thus t<m: a nonordinary zero source
cannot follow another complete copy of its periodic context after
the r copies it was prescribed. It may leave the periodic spelling
by taking the other allowed letter; this is not a universal exit
from the binary slice. All switching extensions are still needed.

There is also an exact formula for the first graph edge. If (5)
holds, the next full-context carry is

    h_next=floor(3^(266+w_1)*k_r/(2^(422+w_0)*q)),

and the next canonical residue is the numerator in that floor
modulo q. The index w_1 is cyclic when m=1. This follows from
q*Psi(rho_r)=p_1+M_next*(3^(266+w_1)*k_r/2^(422+w_0)).
In particular the next carry need not be zero just because the
extra input is allowed. The ratio permits carries 0,1,2 for the
01 boundary, 0,1 for 11, and only zero for 00 or 10. This exact
branch rule retains the source, radius and extra input together.

### An all-radius consequence for the constant contexts

For the all-A spelling the reduced denominator divides b-a, while
for all-B it divides 3a-2b. Direct integer inequalities give

    3/4<a/b<4/5,
    0<b-a<b/2,       0<3a-2b<b/2,       b/2=2^421.

The actual K is smaller than both unreduced denominators. Their
fixed values cannot be integers: these denominators are prime to
the dyadic numerator and cannot divide K. Thus their reduced
q is greater than one and k_r is nonzero. For all-B the rational
reference is negative, but |p|<M_r and coprimality still put its
positive-source k_r in [1,q-1]; the same calculation (4) applies.
In either case 0<k_r<2^421, so the first unspecified valuation is
1+v2(k_r)<=421. Consequently **no constant context has an outgoing
full-context zero edge at any radius**, under the actual K.

More generally the same no-extra-input argument works for any
positive-closing periodic reference with 1<q<2^421. This is an
exact domain restriction, not an argument assuming all words have
small denominators. It does not include q=1.

### Countertests and the exact failure of the attempted extension

The test checks (3)-(6) for 0,1,01,001,011,00011,0011011 at r=1,2,3,5.
The actual sampled unspecified valuations range from one to six;
no complete graph claim is inferred from that sample. All original
source congruences and physical rows pass. The positive 0-to-000
lift is retained and replayed: its old carry is positive with 844
bits. Therefore none of these results uses the false induction that
a finer zero is a coarse zero. The all-context radius<=5 controls
are in L10129; this test does not claim to replace their coverage.

The existing changed-offset control K'=b-a has q=1, k_r=0 and the
ordinary fixed point Z=b at every radius. It passes (3)-(6) with
indefinite matching. This checks why merely writing a nonnegative
residue cannot make it positive for the actual K.

A second control tests the stronger temptation to ban every zero
edge using the slopes and the raw enclosure alone. Keep the actual
a,b but take word AB and set

    P=3a^2, Q=2b^2, D=Q-P, S=b*(3a+2b), M=2PQ,
    K'=-b*M*S^(-1) mod D,

choosing its positive odd representative below 2D. Here gcd(D,S)=1,
so K' exists and is a unit modulo D. The source has k=b, follows
exactly one extra periodic input, and has an actual zero-to-zero
full-context edge from BAB to ABA. At the next cut its k is 3a,
which is odd, so the following extra input is forbidden. The code
checks both least representatives, the physical edge equality and
the one-step matching count. This is a changed K control, not an
ordinary source for the actual K or a countercycle. It refutes an
algebra-only assertion that zero-to-zero edges are universally absent.
The same construction with prescribed k=2^841 or 2^842 gives
first full-context carries one and two, respectively, while still
following exactly one extra periodic input. Those exact tests check
the floor formula above and refute the stronger claim that an allowed
extra input always keeps the carry zero. None changes the actual K.

The best repair reached here is the exact residue and valuation
restriction (3)-(6), with the actual K and the source retained. Its
failure point is now explicit. To turn it into a general exclusion
one must control the full-word residue k_r for arbitrary words,
including proving k_r is nonzero in the q=1 candidate case, or
exclude every allowed switch before a zero return. The first
alternative is exactly D not dividing K*S, as L10130 warns. The
second still needs a symbolic treatment of the changing full
context; a bound only on periodic repetition does not supply it.

This does not strengthen L10130 to strict negativity. It gives
an all-radius first-input restriction and identifies precisely why
the periodic extension cannot be iterated through arbitrary
switches. The constant-context result is a test of the mechanism,
not a global cycle exclusion.

## Verification scope

Author-recorded only. The finite checks retain actual source congruences, the positive finer-zero lift and explicitly changed-constant controls. They are not a census of all radii or all words, and no independent examination is asserted.
