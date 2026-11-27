---
name: research/models_computation/non_well_founded_loop_exclusion/coupling_interfaces
desc: "Exact component interfaces, growth tests, and the continuous failure of a positive two-state phase construction."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:55:01Z
---

# research/models_computation/non_well_founded_loop_exclusion/coupling_interfaces

***

These author calculations constrain the
[[research/models_computation/non_well_founded_loop_exclusion/reducible_couplings|open reducible construction]].
Use its coefficient system, with S=F+T, V=A+B+C and
D=VS-SV>=0. No independent verification or cycle theorem is claimed.

## Initial blocks and visible coordinates

Let U be a nonzero irreducible S-block with S_OU=0, where O is
its complement. For any carry XY>=ZW with X,W ternary and Y,Z
binary, its UU block is

    X_UU Y_UU-Z_UU W_UU-Z_UO W_OU >=0.

Summing the six carries gives

    V_UU S_UU-S_UU V_UU-S_UO V_OU >=0.

Pairing with positive Perron vectors of S_UU makes the commutator
zero and the last term nonpositive. Hence S_UO V_OU=0, all six
UU carry defects vanish, and every individual cross term vanishes.
This justifies exact diagonal carries at this initial block; it
does not make arbitrary off-diagonal carries exact.

Likewise, if r_K is nonzero and F_cK=0 for every c outside K,
the even comparison gives r_K F_KK>=r_K. It follows that
rho(F_KK)>=1: if the radius were below one, the nonnegative inverse
(I-F_KK)^(-1) would contradict that inequality. Thus a contracting
coordinate cannot become visible merely by adding output weight;
binary coupling into its output is needed.

The general eigen-pairing identity is

    lDv=(mu-lambda)lVv>=0

for genuine whole-S eigenvectors lS=lambda l, Sv=mu v with
l,v>=0. It does not automatically apply to isolated class Perron
vectors when S has coupling. The equal-rate slack example in
[[theory/models_computation/non_well_founded_loop_exclusion/L5369_joint_component_carry_structure/_index|L5369]]
rules out the stronger claim that equal rates prohibit all slack.

## Leading growth tests use actual integers

Suppose a positive weak Collatz potential H is bounded above by
K ell(n)^p lambda^ell(n), and an observed constant diagonal path
gives H(n)>=c lambda^ell(n), with c>0 and lambda>1. The actual
all-odd segment from 2^k m-1 to 3^k m-1, for fixed m>=2, changes
binary length from k+O(1) to k log2(3)+O(1). Weak descent would
bound exponential growth by a polynomial in k, a contradiction.

A two-sided digit-count comparison is sharper. Suppose

    c f^z(n) t^o(n)<=H(n)<=C f^z(n) t^o(n),

where 0<c<=C, f,t>0 and z,o count digits after the leading one.
For m=(4^k-1)/3, the odd comparison 2m+1 -> 3m+2=4^k+1
compares counts (z,o)=(k-1,k) with (2k-1,1). It forces f<=t.
For m=4(4^k-1)/3 the corresponding counts are (k+1,k) and
(1,2k), forcing t<=f. Thus f=t. Powers of two force this common
value to be at least one, and the preceding all-odd comparison
forces it to be at most one. It is exactly one. These are uniform
two-sided hypotheses; a single dominant-looking numerical sample
does not supply them.

If a strict certificate instead had H(n)<c for every n and
sup_(n>=N)(c-H(n))->0, it would imply the full Collatz conjecture.
Along any orbit avoiding one, the positive deficit c-H is
nondecreasing. Uniform convergence at infinity would keep that
orbit bounded, hence eventually periodic, while strict loop exclusion
rules out a nonterminal period. This is a conditional strength
observation, not a proof that the general certificate problem is
strictly weaker than, or equivalent to, the cycle target.

## A positive two-state phase fails continuously

Consider phase matrices

    P=f I+(1-f)1 pi, Q=t I+(1-t)1 tau,

with distinct positive probability rows pi,tau, 0<f,t<1, and
observed row pi. Require nonnegative exact ternary carries and
(A+B+C)1=3*1. Since P is irreducible, AP=PA makes A1 a constant
vector. BP=QA and CP=PB give the same row sum for B and C, so
all three are stochastic.

On the one-dimensional quotient by the constant column, the six
carries give one common ternary multiplier a with a(f-t)=0.
If f!=t, then a=0. AP=PA gives A=1 pi, BP=QA gives B=1 pi,
and AQ=QB would imply piQ=pi, contrary to pi!=tau.

If f=t=u, the commuting equations give

    A=a I+(1-a)1 pi, C=a I+(1-a)1 tau.

The equations CP=PB and AQ=QB respectively give

    B=a I+(1-a)1*((1-u)pi+u tau),
    B=a I+(1-a)1*(u pi+(1-u)tau).

Thus a=1 or u=1/2. The former, together with BP=QA, would force
P=Q. In the latter case BP=QA forces a=1/3, giving the unique
exact carry completion

    A=I/3+2*1 pi/3,
    B=I/3+1*(pi+tau)/3,
    C=I/3+2*1 tau/3.

Its odd defect is piQ-piC=(pi-tau)/6, which has both signs.
Therefore this family cannot be the positive observed-C phase in
a certificate. Upper triangular interblock coupling cannot repair
a negative phase entry of the odd row; a nonnegative reverse
ternary term would only subtract from it. This continuous calculation
decides the family without using a finite parameter grid as proof.

## Remaining construction and first test

The proposed value is evaluated on the finite digits of one integer,
not on a cycle numerator. For binary digits b1,...,bk after its
leading unit, where k=floor(log2 n), a coupled matrix has the form
M_b=((P_b,p_b),(0,U_b)). Its phase column is exactly

    x(n)=P_bk ... P_b1 a_I
         +sum_(j=1)^k P_bk ... P_b(j+1) p_bj
                       U_b(j-1) ... U_b1 a_O,
    Z(n)=U_bk ... U_b1 a_O, H(n)=s x(n)+t Z(n).

Empty products are identities. In the stochastic phase and clock
case, nonnegative coupling gives x(n)>=min(a_I)*1 and an upper
bound on x(n) linear in k, while Z(n) stays between the smallest
and largest entries of a_O. Thus H is a finite-digit value with
an explicit height bound H(n)<=K0+K1 floor(log2 n). This formula
alone gives no dynamic decrease: the open task is to make every
carry and boundary admissible and a dynamic row nonzero and nonnegative.
The all-odd integer segments compare actual binary lengths k+O(1)
and k log2(3)+O(1); they are the available size test for that object.
Any exact feasible completion would be a size-sensitive tool in
its own right. Another excluded subclass is not a substitute for it.

A different exact phase algebra with nonzero observed C row remains
a live possibility. For a fixed phase P,Q,A_I,B_I,C_I and observed
row s satisfying sP=s and sQ>=sC_I, attach a critical remainder.
Fix its diagonal matrices and the positive leading-unit column.
Solve all carry, boundary and dynamic inequalities for the five
nonnegative upper triangular interblock matrices and remainder output.
With those fixed inputs this is an exact linear feasibility problem; an
explicit feasible completion must be checked against the full
coefficient system and all four native cycle controls.

The scalar accumulator with stochastic critical clock is excluded
by L5377. A bounded clock funding a zero observed C row is excluded
by L5378. The two-state phase above is excluded algebraically.
The remaining test therefore needs a phase outside these hypotheses,
or a remainder outside their contraction and stochastic reductions.
Longer reducible chains and blocks with internally zero binary rows
also remain open. These are construction obligations, not assertions
that every such choice will work.
