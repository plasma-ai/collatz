---
name: theory/models_computation/unit_return_trace/L8160_unit_carry_height_complex/_proof
title: "The exact unit carry lift and its finite height complex \u2014 proof"
desc: "Exact argument, finite certificates, and scope."
created: "2026-10-28T05:30:00Z"
updated: 2026-10-28T05:34:54Z
---

# The exact unit carry lift and its finite height complex — proof

***

[[theory/models_computation/unit_return_trace/L8148_commuting_radix_height/_index|The outgoing lattice and radix construction supplies the phase quotient and canonical rational digits]].
For completeness, denominators in Lambda divide D0, which is coprime
to m and every q_i. If one coordinate is integral, the local relation
and these units force every coordinate integral. Projection of G to any
coordinate in (1/D0)Z/Z is therefore injective; since |G|=D0 it is an
isomorphism. Thus G is cyclic and every coordinate of rho(g) is strictly
between zero and one when g!=0.

## Carries and the independent phase trace

Every nonnegative lattice point has a unique form y=n+rho(g), n>=0
coordinatewise integral. Adding x changes its class to g+u and gives

    kappa(g)=x+rho(g)-rho(g+u).

This is an integer vector, each coordinate equal to floor(x_i) or ceil(x_i),
so it is nonnegative. Summing round the order-d orbit of u telescopes the
fractional representatives, giving sum_j kappa(g+ju)=dx in Z_(>0)^r.

On the module Z[t_0,...,t_(r-1)][G], define
U_t e_g=t^kappa(g)e_(g+u). Each class orbit is a weighted d-cycle.
The only nonconstant term in its determinant is the product of all edge
weights, with the d-cycle permutation sign, so

    det(I-zU_t)=(1-z^d*t^(dx))^(D0/d),
    Tr(U_t)=D0*t^x if d=1, and 0 otherwise.

After setting t_i=1, diagonalization in the characters of the cyclic
group gives the same geometric sum D0 at u=0 and zero otherwise.
This derives the calibrated phase traces 1,0,0,3,3 independently of
enumerating fixed stable firing states. It supplies no bound excluding u=0.

For a radix a>=2 coprime to D0, let res_a(y) be the coordinate rational
residue in {0,...,a-1}, and set R_a(y)=(y-res_a(y))/a. In phase coordinates

    eta_a(g)=rho(g)-a*rho(a^(-1)g) in {1-a,...,0}^r,
    R_a(g,n)=(a^(-1)g, floor((n+eta_a(g))/a)).

Therefore nonnegative n need not remain nonnegative. The carry square is

    R_a(y+x)=R_a(y)+R_a(x)+b_a(y,x),
    b_a(y,x)=floor((res_a(y)+res_a(x))/a) in {0,1}^r.

It cannot be suppressed to obtain false commutation.

## The finite cubical lift

For each phase g, take the integer-coordinate cubical orthant with vertices
n+rho(g), n>=0. A cell (g,n,I), with oriented coordinate set I, has boundary

    d(g,n,I)=sum_(i in I)(-1)^position(i,I)
                  ((g,n+e_i,I\{i})-(g,n,I\{i})).

Quotient by cells whose minimum vertex is above at least one upper face
y_i=H. These cells form a subcomplex. Crossing cells remain; their
discarded faces become zero. A phase has width H+1 in each coordinate
when g=0, and width H when g!=0, since its fractional coordinates are
all nonzero. This is actual height y_i<=H, not floor(y_i)<=H.

The cell map U shifts phase and minimum vertex by the formula above,
preserving I and orientation. Since x>0 it maps the discarded subcomplex
to itself. It therefore descends and satisfies dU=Ud and d^2=0.
On an absolute interval [0,1], merely killing an exiting image would fail:
U(edge 0->1)=0 but U(d edge)=-[1]. The crossing edge 1->2, with relative
boundary -[1], is exactly what the relative completion retains.

In one coordinate of width w, the two-term differential is S-I on the
finite vertex module, where S^w=0. Its inverse is
-(I+S+...+S^(w-1)), over the integers. Each phase complex is a tensor
product of such contractible factors, hence contractible. The direct sum
is acyclic. Separately, U^d shifts by dx, a strictly positive integer vector.
After H+1 such blocks every cell exits, so U^(d(H+1))=0. Every degree trace
and thus the alternating trace is zero, including on the terminal fixture.

At infinite height the absolute orthants instead have H_0=Z[G] and no
higher homology. U translates their components by u, giving phase trace
D0*1_(u=0). This removes the finite upper-height boundary and is a different
trace. The cubes here are all coordinate cubes; no identification with
legal firing cubes or a native-prefix complex is asserted.

## Actual upper faces

After d inputs, p=dx is a positive integer vector and the phase returns.
In a width-w box, exactly min(p_i,w) coordinate values cross face i and
max(w-p_i,0) stay inside. Independence of the coordinate ranges gives

    E_J(w,p)=product_(i in J)min(p_i,w)
                 *product_(i not in J)max(w-p_i,0).

There is one width-(H+1) phase and D0-1 width-H phases. Thus the displayed
face formula follows. Summing over nonempty J gives

    (H+1)^r+(D0-1)H^r-product_i max(H+1-p_i,0)
                           -(D0-1)product_i max(H-p_i,0).

These are unsigned vertex exits, not signed trace terms. A rational
profile uses d original inputs, explicitly distinguished from one input.
The formulas retain the terminal, both production-five, minus-sign,
threshold-ten and proper-denominator controls. Once D0,p,H are specified,
these face counts give no further word-sensitive exclusion.
