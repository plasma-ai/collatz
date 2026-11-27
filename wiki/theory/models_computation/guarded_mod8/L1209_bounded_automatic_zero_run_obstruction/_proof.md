---
name: theory/models_computation/guarded_mod8/L1209_bounded_automatic_zero_run_obstruction/_proof
desc: "An interior forced window, regular source transfer and a finite endpoint minimum."
tags: []
sources: []
created: 2026-10-24T17:40:00Z
updated: 2026-10-24T17:40:00Z
---

# theory/models_computation/guarded_mod8/L1209_bounded_automatic_zero_run_obstruction/_proof

## 1. Definitions, scope and arithmetic input

Let T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n. Put
E4={n: T^i(n)=7 mod 8 for some 0<=i<=4} and
Omega_H={n>=H: 3 does not divide n, n outside E4}.
Binary words are read most significant bit first; bin(n) includes the
leading 1. Let Ublock=10110110 and W=10110110110 be parity blocks.
The letter U without the subscript denotes the upper value, not Ublock.

For a word w, Z(w) is the sum of 2^r over its zero runs, including empty
runs between successive ones and at both ends. A natural three-state
automaton computes it: start (1,v,s)=(1,1,0), apply

    0: (1,v,s) -> (1,2v,s),
    1: (1,v,s) -> (1,1,s+v),
    output s+v.

The only imported input is
[[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_index|L1201 Section D, fixed-word occurrence in the binary digits of Ublock/W Terras residues]].
It allows a fixed initial parity prefix to be extended so that its finite
residue contains any prescribed binary word. All uses of that input retain
its author standing. The rest of this argument is derived below; no
independent verification is asserted.

The first construction uses sigma=W^k. It proves that an interior output
run of ceil(3 log_2 m) zeros leaves a positive fraction of unit sources
with Z=O(ell log ell), where m=|sigma| and ell is input bit length.
The regular transfer then preserves any fixed positive-density source
language. Section 6 supplies the extra endpoint condition required for
the full bounded-upper theorem.

## 2. Carry distribution and the conditional bridge

Let N=2^j, Q=2^q, A a positive odd integer, and b any integer. For uniform
u in {0,...,N-1}, put

    C(u)=floor((A u+b)/N) mod Q.

Its distribution has total-variation distance from uniform on Z/Q at most

    Q/(2A) + (A+2)/(2N).                              (CT)

To prove this, first take a real U uniform on [0,N). The variable
(AU+b)/N is uniform on an interval of length A. The portion of that
interval in the unit cells of any one residue modulo Q differs from
A/Q by at most 1: whole Q-periods cancel, and the remaining arc has
length below Q. Summing over residues gives TV <= Q/(2A). To replace
U by integer u, each of the at most A+2 intersected unit cells has a
preimage interval in [0,N); its integer count differs from its length by
at most 1. The TV rounding cost is at most (A+2)/(2N). Reduction modulo Q
cannot increase TV. The proof is uniform in b.

Now let v range uniformly over F bits, with F>j+q. Write

    v=u+N z+NQ h,  0<=u<N, 0<=z<Q, 0<=h<2^(F-j-q).

Prescribing q output bits of Av+b at positions j,...,j+q-1 to be w fixes

    z=A^(-1)(w-floor((Au+b)/N)) mod Q.                 (BR)

There is exactly one z for each u,h. Conditional on the prescription,
u and h therefore remain independent and exactly uniform. The marginal
of z is within (CT) of uniform, because multiplication by A^(-1) and
translation permute Z/Q. No independence between u and z is claimed.

For A=3^(7k), m=11k, j=2m and q=ceil(3 log_2 m)+2, the bound (CT) tends
to zero exponentially. Thus the short bridge z is nearly uniform while
the two surrounding long input pieces are exactly uniform. This uses
the permitted freedom to lengthen the free interval to F=4m. The estimate is elementary and uses no p-adic logarithm theorem.

## 3. The weighted source tail

For a uniform word of length L, Z is O(L log(L+2)) with arbitrarily high
fixed probability. More precisely, for every eta>0 some C_eta satisfies

    P[Z > C_eta (L+1) log_2(L+2)] <= eta

for all L. Here is a proof, rather than an expectation heuristic. A union
bound gives P[an h-bit zero run occurs] <= (L+1)2^(-h). Truncate each run
weight at 2^h. For the zero run beginning at any specified position,

    E[2^min(run,h)] <= 1+h/2.

Summing over all L+1 possible positions is an upper bound on the sum
over actual run starts. Choose h=ceil(log_2(2(L+1)/eta)) and apply Markov
to the truncated sum with failure eta/2. On the complementary no-long-run
event truncation changes no weight. This proves the assertion.

Apply it separately to h,u and the nearly uniform bridge z in (BR).
Their dependence does not affect a union bound. At each join, also
require the end zero runs of the random pieces to have length at most
a fixed B_eta; each marginal failure is at most 2^(-B_eta), plus the TV
error for z. The extra weight created by joining two such runs is then
bounded by a fixed constant. This deals with the joins, which a mere
sum of separate Z values would miss.

The fixed low m-bit Terras residue has uniformly bounded zero runs.
Indeed the block W has map (2187 n+5069)/2048 and fixed point -5069/139,
so

    r_k = -5069 * 139^(-1) mod 2^(11k).

For a negative rational -P/D with odd D>0, produce its 2-adic digits by
q_0=-P, bit_i=q_i mod 2, q_(i+1)=(q_i-D bit_i)/2. All q_i are negative
integers with |q_i|<=max(P,D). A run of r zero digits divides a nonzero
q_i by 2^r, so r<=floor(log_2 max(P,D)). Thus every truncation has
bounded zero runs and Z=O(m). This uses finite rational congruences to
choose the finite input suffix; it does not use a negative or 2-adic
trajectory as the positive witness.

The other fixed pieces are the top K bits and rho of fixed length s.
Their join costs are bounded by the same reasoning. Consequently,
conditional on the output prescription,

    P[Z(bin(x0)) <= C_eta ell0 log_2(ell0+2)] >= 1-eta-o(1). (ZT)

The proof also works for a fixed block prefix beta0 followed by W^k.
Its compatible infinite residue is the preimage of -5069/139 under the
fixed affine map of beta0, hence is again a fixed negative rational
with odd denominator and bounded zero runs.

## 4. Exact positive endpoints

For sigma=W^k, put m=11k, A=3^(7k), let gamma be its affine offset, and

    r=-gamma A^(-1) mod 2^m,       c=(A r+gamma)/2^m.

Fix s=11, K=6, tau=45, r0=-5069/139 mod 2^s, and

    rho=(r0-c) A^(-1) mod 2^s,
    t=tau*2^(F+s)+2^s v+rho,      F=4m,
    x0=r+2^m t,                  x1=c+A t.

Then x0=x1=r0 mod 2^s and t>=2^m. Every prescribed parity is realized
by the positive integer x0. The no-111 word W^k, together with the
matched initial seven parities at x1, makes every point outside E4.
Every point exceeds t, apart from the harmless non-strict lower bound
at the last index, and hence exceeds any fixed cutoff as k grows.
The length difference is k(7 log_2 3-11)+O(1)>0 and ell_i=O(m).

The free output bits immediately above s are Av+b modulo 2^F, where

    b=floor((c+A(tau*2^(F+s)+rho))/2^s).

Set j=2m, R=ceil(3 log_2 m), q=R+2 and w=1+2^(R+1). Condition (BR)
therefore makes precisely the bracketed zero run required in the carry construction.
It has probability 2^(-q) and contributes 2^R to Z(bin(x1)).

For each u, x0 is an affine function of h with coefficient a power of 2,
which is invertible modulo 3. Hence the conditional fraction of units is
2/3+O(2^(-(F-j-q))). Combine this with (ZT), choosing eta small first.
A fixed positive fraction are units with controlled source value; all
later points remain units. No independence of the unit event and Z is
assumed. This proves the controlled-source assertion.

## 5. Regular source languages

The source-language assertion is stronger than marginal digit-frequency
smoothing. It preserves the probability of ANY fixed regular language,
even one with nonsynchronizing permutation components.

Use the conditional construction (BR), and split u=2^d u_hi+u_lo, with
d=floor(m/4). On all but a fraction at most

    (A+1) 2^d / N                                           (BC)

of the u_hi blocks, floor((Au+b)/N) is constant throughout the block.
There are at most A+1 carry boundaries, each spoiling at most one block.
On a good block z depends only on u_hi, while u_lo is still uniform.
For A<=3^m, j=2m, the bound (BC) tends to zero exponentially.

Reading the free input bits from most to least significant, their shape
is

    h | z(u_hi) | u_hi | u_lo.

Here h has length F-j-q tending linearly to infinity, and the uniform
final piece u_lo has length d tending linearly to infinity. Let D be a
complete deterministic finite automaton recognizing a fixed language L.
A long uniform h puts D in a closed strongly connected component with
probability 1-O(exp(-c_D |h|)). To see the bound, from each nonclosed
state a word of bounded length reaches a closed component; each bounded
packet has a uniformly positive chance to do so.

Within a closed component, paths of the same length from a fixed state
end in the same cyclic class. The distributions after a uniform d-bit
word from any two states in one cyclic class differ by
O(exp(-c_D d)). Indeed a sufficiently large power of the transition
matrix restricted to one cyclic class is strictly positive; its minimum
entry gives a contraction on distributions, and iteration gives the
exponential estimate. This also proves the assertion for periodic and
permutation components; synchronization is not assumed.

Couple the conditional and unconditional source words using the same h.
Their middle words may be different, but have the same length. Once h
is in a closed component, those middle words leave its component and
cyclic phase unchanged. The final uniform u_lo therefore erases their
difference in distribution, with the estimate just proved. Charge bad
u_hi blocks to (BC). The fixed suffix rho followed by r may depend on m:
applying any fixed suffix to a distribution cannot increase TV, so this
causes no loss. The same holds for any fixed top prefix. Thus

    |P[x0 in L | forced output window]-P[x0 in L]|
       <= (A+1)2^d/N + O_D(exp(-c_D min(d,F-j-q))).       (RL)

The O_D constants are fixed for the language. In particular, if the
unconditioned probability is >=p>0, the conditional probability is
>=p-o(1). Choose eta<p/4 in (ZT); their intersection then has conditional
probability >=p/2 for large m. Both endpoint values have the strict
Z inequality on that intersection.

A fixed equality V(n)=B for a nonnegative natural weighted automaton is
regular: cap each prefix-state coordinate at B+1. Capping commutes with
addition and multiplication over nonnegative integers, and the finitely
many capped vectors determine whether the final scalar is exactly B.
Fold prefix-mod-16 labels, the mod-3 unit test and any fixed finite tuple
of upper equalities into the finite state. Thus (RL) applies to a specified
upper-minimum SOURCE language once its positive free-bit density is proved.

This is not a proof that x1 has that same upper value. Neither finite
source-state mixing nor a positive source-language density establishes
endpoint closure. The [source-only minimum diagnostic](diagnostics.md) exhibits that distinction.

## 6. Endpoint closure for every bounded automatic upper value

**Theorem.** Let U be any finite-valued nonnegative integer binary
automatic function on positive integers. Using the fixed-word occurrence
input of L1201 D and the auxiliary lemmas above, for every H the map

    n -> (U(n), Z(bin(n)))

cannot be lexicographically weak on every step n -> Tn for which both
endpoints lie in Omega_H. This includes nonsynchronizing finite upper
automata. It is an obstruction for this specified lower value and this
bounded upper class, not for arbitrary matrix-level lexicographic values.

Here is the endpoint-closed construction; it repairs exactly the defect
in the source-only minimum diagnostic. Choose a complete deterministic digit automaton with
finite output computing U, and augment it by the numeral residue mod 3.
Let M be its finite transformation monoid. Choose an idempotent e in
its minimal ideal, represented by a nonempty binary word P. Then eMe
is a group, acting by permutations on the image of e.

For completeness, if R=eXe, minimality gives e=aRb. Sandwiching a,b
by e and using the fact that a one-sided inverse in a finite monoid
is two-sided proves R invertible in eMe. Also any s in the minimal
ideal is recurrent under right multiplication: write s=a s t b,
put h=t b, and choose n with h^n idempotent. Iteration gives
s=a^n s h^n and hence s h^n=s; after the letter word t, the word
b h^(n-1) returns to s. Passing from transformations to their actions
on a state proves that the state after P lies in a closed strongly
connected component C of the digit automaton.

Use L1201 D's fixed-word occurrence input to choose a fixed Ublock/W parity
prefix beta0 whose s-bit Terras residue has the form yPz; take s>=7.
Choose the fixed top window 1 P 0^8. Let Cfg be the states c in C with
c e=c and for which appending z makes the numeral a unit modulo 3.
This set is nonempty. The projection of C on mod 3 is all three
residues, since that digit graph is irreducible and C is closed. The
action of P, and then of z, permutes residues mod 3. Applying e to C
therefore leaves unit choices among its e-fixed states.

For c in Cfg let V(c) be the output U after reading z, and choose c_*
minimizing V. Write B=V(c_*). Use sigma=beta0 W^k and the same matched
integer formulas, now with the fixed s,top determined above. The source
word below its leading 1 has form

    P 0^8 v h_k P z,

where h_k is fixed once sigma is fixed and does not depend on F. For
every h_k, the map e mu(h_k)e is a group element on the image of e.
It has an inverse, so a state d in C satisfies d h_k P=c_*.
Uniform free words reach d from the state after P0^8 with probability
bounded below at every sufficiently large compatible length. Adjust
F=4m by a bounded amount to meet that cyclic phase. Consequently the
regular source event U(x0)=B and 3 not dividing x0 has probability >=p>0,
uniformly in k.

There are arbitrarily large k for which x1 also starts with 1P. Indeed
the odd count is a0+7k; the fractional parts of (a0+7k)log_2 3 meet an
arbitrarily small fixed interval immediately above 0 infinitely often.
Multiplying the window 1P0^8 by the corresponding near-one mantissa,
and adding c<3^a, preserves 1P for all free bits when k is large.
The low s bits are already shared, so x1 also has form 1 P h' yPz.
For every unit source on this subsequence, the target's state before z
therefore lies in Cfg, and U(x1)>=B exactly.

Assume the proposed lexicographic pair is weak. Its upper value is then
weak along the whole positive segment. On the source minimum event,

    B=U(x0) >= U(x1) >= B.

Thus every upper value on the segment equals B. The regular transfer
(RL) preserves a positive fraction of the source minimum event after
forcing the heavy output window. The negative rational residue for
beta0 W^k has bounded zero runs, so (ZT) still supplies a controlled
source on a positive fraction of that event. On one such actual segment,
Z(x1)>Z(x0), contradicting lower weak descent while the upper is equal.

No natural polynomial-configuration theorem is used in this bounded-upper
result. The finite occurrence premise from L1201 is explicit; no claim of
independent verification is made.

## 7. Verification scope

From the repository root run
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/evidence/main.py`.
Its exact finite checks test the constructions and retained witnesses;
they do not verify a quantified asymptotic theorem or confer independent standing.

Finite tests do not establish the asymptotic probability assertions.
No cyclic control is certified by an obstruction theorem: weak descent
around a cycle still precludes any strict decrease.
