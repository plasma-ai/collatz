---
name: theory/g1_tower/L11693_complete_window_source_separation/_proof
desc: Exact subtraction, residue-class capacity, and original-source pullback.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:27:47Z
---

# theory/g1_tower/L11693_complete_window_source_separation/_proof

At an odd native state write x_i+1=2^d_i u_i with u_i odd.
A complete row includes every intervening letter of the accelerated map
T(x)=(3x+1)/2 on odd x and T(x)=x/2 on even x. Its data are

    3^D_i u_i+A_i=2^k_i u_(i+1).

For the assertion it suffices that D_i,k_i are positive integers and
A_i,u_i are positive odd integers. A label consists of d_i and the
ordered list of all m row triples, including their complete carries.
Composition gives 3^D u_i+Y=2^M u_(i+m), where M is the sum of the k_i.
Identical labels at a,b therefore give

    3^D(u_a-u_b)=2^M(u_(a+m)-u_(b+m)).                 (1)

Since 3 is odd, 2^M divides u_a-u_b. Equal starting depths and equal
banks would give equal full states x_a=x_b. Thus distinct full states
make (1) nonzero, and positivity gives

    2^M<=|u_a-u_b|<max(u_a,u_b).

For a fixed label all its banks are distinct elements of one residue
class modulo 2^M. An interval of U consecutive integers contains at most
ceil(U/2^M) members of that class. Summing over labels proves the capacity
inequality. Distinctness is a hypothesis: repeating a state on a cycle
does not create another slot. Distinct banks across different depths
are not required.

Set P_0=K_0=C_0=0 and

    P_(i+1)=P_i+D_i,       K_(i+1)=K_i+k_i,
    C_(i+1)=3^D_i C_i+2^K_i A_i.

The two exact prefix identities, subtracted after clearing powers of
two, give

    F(u_0)=2^K_b(u_a-u_b),
    F(X)=A X+B,
    A=3^P_a(2^(K_b-K_a)-3^(P_b-P_a)),
    B=2^(K_b-K_a)C_a-C_b.                            (2)

Because b>a and each clock is positive, A is odd. Hence
g=gcd(A,B) is odd and v2(F(u_0)/g)=v2(F(u_0)) when F(u_0) is nonzero.
Equation (1) supplies the lower bound K_b+M. Both original prefix
carries are present in (2); no incoming connector or endpoint has been
discarded. Nothing in this argument bounds max(|A|,|B|)/g.

The use of one ordinary integer source is explicit in (2) and in the
finite interval capacity. A 2-adic bank has no such real interval bound.
Equal states on the 3x-1 or 5x+1 control cycles give F(u_0)=0, which
remains permitted.
