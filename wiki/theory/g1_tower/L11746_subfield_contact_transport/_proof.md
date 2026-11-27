---
name: theory/g1_tower/L11746_subfield_contact_transport/_proof
desc: A source-preserving subfield transform transports the entire contact kernel integrally with explicit factors in both metrics.
tags: []
sources: []
created: 2026-10-29T06:20:51Z
updated: 2026-10-29T06:20:51Z
---

# theory/g1_tower/L11746_subfield_contact_transport/_proof

***

Let k>=3, r=2k, T=4^k-1, c=(T-1)/2, b=2k+21, h=c+b,
rho=T-h and R_k=4k+42. Fix a primitive alpha in F_(2^r).
Put s_i=(-1)^Tr(alpha^i), and change just s_c to obtain epsilon_i.
Let G=sum_(i=0)^(T-1) epsilon_i X^i. A contact pair (Q,R) has grade

    delta(Q,R)=max(deg Q,deg R+1),
    QG-R divisible by X^T.

The complete integer lattice K_h contains all such integer pairs of grade
at most h, with the Euclidean norm of EVERY coefficient of Q and R.
The pair component R and the lattice rank R_k are different objects.

## Subfield coordinates of the same source

Put q=2^k, l=q-1, n=q+1 and beta=alpha^n. For 0<j<n define e_j
modulo l by alpha^j+alpha^(qj)=beta^(e_j). The relative trace is in F_q
and is nonzero: vanishing would say alpha^j belongs to F_q, hence n divides
j. The relative trace for j=0 is zero. Trace transitivity gives

    s_(in)=1,
    s_(in+j)=sigma_(i+e_j) for j>0,
    c=((q-2)/2)n+q/2.

Let C_s have entry sigma_(i-j). Coordinates in residue fiber a are in+a.
The (a,b) block of C_0 is J_l if a=b; otherwise its (i,j) entry is
sigma_(i-j+e_((a-b) mod n)-1_(a<b)). Therefore C_0=N D_s with N's
diagonal blocks -J_l and its off-diagonal row-i permutation selecting
column i+e_((a-b) mod n)-1_(a<b). The diagonal identity follows from
J_l C_s=-J_l. Every coordinate and shift belongs to the original alpha;
no unrelated smaller-field primitive generator is substituted.

## Integral inverse numerator and the cuts

Character autocorrelation gives C_s C_s^t=qI-J_l, while C_s J_l=-J_l.
Hence F=diag((C_s^t-J_l)/2) is integral, has entries 0,-1, and satisfies
F D_s=D_s F=(q/2)I. On constants F has eigenvalue -q/2 and on their
orthogonal complement singular value sqrt(q)/2. Thus ||F||_2=p=q/2,
and ||D_s||_2=sqrt(q). This is the clean inverse mechanism also used in
[[theory/g1_tower/L10757_walsh_cofactor_content/_index|L10757]]. Since C=C_0-2s_c P_c,

    C F=pN-2s_c P_c F.

Consequently the two integer cuts defining L say exactly that x=Fz has
input support I and cyclic output support J. These are the complete contact
conditions. F is invertible over Q, so [[theory/g1_tower/L10758_one_flip_contact_border/_index|full contact rank]]
gives rank(L)=R_k. For any integral contact x, z=D_s x is integral and
Fz=px; both cuts hold. Conversely every z in L gives an integral contact
x=Fz. This proves p K_(h,Q) subset F L subset K_(h,Q), without assuming
that the first inclusion is equality or silently saturating a sublattice.

## Both complete metric bounds

Low ordinary convolution has norm at most h+1. Thus

    ||(Fz,R_(Fz))||_2<=sqrt(1+(h+1)^2)||Fz||_2
                     <=p sqrt(1+(h+1)^2)||z||_2.

Conversely ||D_s x||_2<=sqrt(q)||x||_2<=sqrt(q)||(x,R_x)||_2.
The maps are rational isomorphisms of the corresponding real spans, so they
preserve linear independence. These two inequalities apply to every family
realizing successive minima. Their factors have logarithm O(k). The known
scalar p preserves nonzero evaluated crosses and can be removed from a pair
when it occurs in its complete coefficient content.

## What the factorization does not prove

Let E_I inject the input coordinates. Solving the first cut rationally gives
z=p^(-1)D_s E_I x, while the integral substitution gives

    (pN-2s_c P_c F) D_s E_I x=p C E_I x.

This is the original contact matrix times p, not a smaller recursion. The
subfield cuts are coupled. A paid height recurrence must control that coupled
class and all its new denominators. The finite Schur tests in the
[[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/block_elimination|block-elimination analysis]] show that
clean-sign closure and a fixed rank-two correction fail for the tested pivot
order. Other pivot rules and larger correction classes remain possible.

The evidence reconstructs every contact entry and the entire clean
factorization at T=63,255,1023, and transports every vector of the complete
rank-54,58,62 bases. It checks E=2F with ED_s=qI and also the equivalent
F-scaled equations; all fixed factors are explicit.
