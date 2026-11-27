---
name: theory/models_computation/fixed_source_rigidity/L11314_fixed_source_branch_flow/_proof
title: "Proof of L11314"
desc: "Complete author argument for fixed-source branch flow and positive sections."
tags: []
sources: []
created: "2026-10-30T00:45:26Z"
updated: "2026-10-30T00:45:26Z"
---

# Proof of L11314

***

**Standing.** Author-recorded, without independent review.

Let p>q>1 be coprime integers, c=p-q, and let s>=1 be an ordinary
integer. An integral binary path satisfies q y_(j+1)=p y_j+c e_j,
y_0=s and e_j in {0,1}. Modulo q its digit is forced by
y_j=-e_j modulo q. Its edges can therefore be written

    y_j=q k_j-e_j,       y_(j+1)=p k_j-e_j,       k_j>=1.

States strictly increase. Each branch has distinct k_j. Define

    A(z)=sum_(j:e_j=0) z^k_j,       B(z)=sum_(j:e_j=1) z^k_j,
    Df(z)=f(z^q)-f(z^p).

These are zero-constant 0/1 series, and each edge contributes
z^(y_j+1)-z^(y_(j+1)+1). Coefficientwise telescoping gives

    z DA+DB=z^(s+1).                                           (E)

For a finite prefix with L edges the exact identity is instead

    z DA_L+DB_L=z^(s+1)-z^(y_L+1).                             (E_L)

The terminal monomial is part of the identity, including when the last
state has no allowed next digit.

## Converse and uniqueness

View n=y+1>=2 as vertices. The A edge qk+1 -> pk+1 and B edge
qk -> pk are increasing. Each vertex has at most one incoming edge,
because residues 0,1 modulo p are distinct, and at most one outgoing
edge, because residues 0,1 modulo q are distinct. In (E) the coefficient
at n is outflow minus inflow. Induction on n forces all edges before
s+1 to zero, the source edge to one, and all successive edges to one.
If the next edge fails to exist, the equation is inconsistent. Every
other edge has coefficient zero, since a decreasing backward chain is
finite and starts below its endpoint. Thus (E) has a solution in
`z C[[z]]` exactly when this one source has an infinite integral path;
the solution is unique and automatically binary and nonnegative.

Allowing constants adds the two homogeneous modes: k=0 on the A branch
is y=0 and on the B branch is y=-1. They are not positive-source
exclusions. For p/q=3/2 every positive integer has an infinite path,
so (E) has actual nonpolynomial solutions in that control.

## Positive residue sections

Let Lambda_(q,t) extract coefficients at exponents qj+t and write
A_t=Lambda_(q,t)A and B_t=Lambda_(q,t)B. Put

    r=p^(-1) modulo q, 1<=r<q,       ell=(p r-1)/q.

The source on an infinite path is 0 or -1 modulo q. Projecting (E)
to exponent residues 1 and 0, respectively, gives

    A(z)=A_0(z^p)+z^ell B_r(z^p)+[s=0 mod q] z^(s/q),
    B(z)=z^(p-ell) A_(q-r)(z^p)+B_0(z^p)
         +[s=-1 mod q] z^((s+1)/q).                           (P)

Each of the other q-2 residue projections is a negative sum of series
with nonnegative coefficients and has zero right side. Both summands
therefore vanish individually. Equivalently,

    A(z)=A_0(z^q)+z^(q-r) A_(q-r)(z^q),
    B(z)=B_0(z^q)+z^r B_r(z^q).                               (Q)

The q=2 control has no forbidden projections. For finite prefixes the
projections of the terminal term in (E_L) remain. If y_L is the first
forbidden source residue, exactly one forbidden branch projection carries
its defect. This is not repaired by zero extension.

For q<p<2q the native step is also ceil(p y/q): the additive residue
c e is between 0 and q-1 and is the unique required integral remainder.
This identifies the restricted ceiling digits {0,c}; it proves no normality
or eventual escape. The full native source classes, physical charts and
entry guards remain additional to this scalar equivalence.
