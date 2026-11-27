---
name: theory/g1_tower/L11754_one_anchor_contact_contraction/_proof
desc: "A strict evaluated-content contraction for one full contact forces a cheap transverse contact to evaluate independently."
tags: []
sources: []
created: 2026-10-29T09:45:00Z
updated: 2026-10-29T09:45:00Z
---

# theory/g1_tower/L11754_one_anchor_contact_contraction/_proof

***

The source and grade conventions are those of
[[theory/g1_tower/L11745_one_flip_partner_defect/_index|the complete trace-contact lattice]].
The proof uses the rational-function line bound in
[[theory/g1_tower/L11743_two_window_contact_grade/_index|the two-window theorem]]
and the many-vector bound in
[[theory/g1_tower/L11744_cheap_trace_contact_space/_index|the cheap-space theorem]].

Fix k>=3, the prescribed one-flip G, T, h, and w=A/B with coprime 0<A<B,
w<1/8. All norms are full pair Euclidean norms. For U=(Q,R) in K_h put
S=(QG-R)/X^T and define the INTEGER evaluated triple

    E_h(U)=(B^h Q(w), B^(h-1) S(w), B^(h-1) R(w)).

For E_h(U)!=0 let g_U be the positive gcd of its THREE coordinates and
M_U=max(|Q(w)|,|R(w)|)>0. The height h is the common ambient grade, not
silently the individual grade of U. The integer g_U is evaluated content;
it is neither the complete coefficient gcd of U nor the primitive cross
content. Define

    kappa(U)=g_U [1+(8/7)||U||_2/M_U].                    (AC)

THEOREM. If kappa(U)<B-A, there is V in K_h with
||V||_2<=2^H(k,k+19), the bound of L11744, and det(U,V)(w)!=0.
Consequently, cofinally finding any U of log norm o(kT) satisfying (AC)
proves L11749. No cofinal existence assertion is proved here.

Proof. The rational-function line through U has grade<=h dimension at most
h-(c-k)+1=3k+22, by L11743 and its required X-factor convention. L11744
supplies 3k+23 independent complete contact pairs of norm at most 2^H.
At least one lies outside that line. Choose V of minimum norm among ALL
integral contacts outside it; the lattice is discrete, the set is nonempty,
and ||V||<=2^H. Thus det(U,V) is a nonzero polynomial.

If their evaluations are dependent, V(w)=t U(w), including t=0. Contact
also gives S_V(w)=t S_U(w), so E_h(V)=t E_h(U). Writing E_h(U)=g_U e with
e primitive integral shows t g_U is an integer. Write t=beta/alpha in
lowest terms with alpha>0; then alpha divides g_U. For either component
of V, Cauchy--Schwarz on its coefficient series gives absolute value at
w at most ||V||/sqrt(1-w^2)<(8/7)||V||. Therefore

    |beta|<=g_U (8/7)||V||/M_U.

The integral pair alpha V-beta U specializes to zero. Gauss's lemma for
primitive D=BX-A and D(0)!=0 gives

    W=(alpha V-beta U)/D in K_(h-1),
    det(U,W)=alpha det(U,V)/D != 0.

In the COMPLETE Euclidean metric, multiplying a polynomial by D has
minimum singular value at least B-A: ||BXP-AP||>=B||P||-A||P||.
Apply to both components and combine their squared norms. Hence

    ||W|| <= [g_U/(B-A)] [1+(8/7)||U||/M_U] ||V|| < ||V||.

But W is another integer contact outside the rational-function line of U,
contradicting the choice of V. Thus V(w) is independent of U(w). This
argument does not assume a simple root or pay a chain of intermediate jets.
It uses a strict norm decrease on a globally minimal transverse contact.

An exact computational guard, avoiding floating point, is

    B-A>g_U,
    [7(B-A-g_U)M_U]^2 > (8g_U)^2 ||U||_2^2.             (AC-exact)

Contrapositive relevant to the gap: if the short family supplied by L11744
and a cheap anchor all specialize to one line, that anchor must have
kappa(U)>=B-A. The inequality records the precise required combination of
large evaluated content and small real evaluation. It is not a generic
last-minimum statement, a bank-cone assumption, or a converse criterion.

Special direct-sum fact. If g_U=1 then the full integer root hyperplane is

    K_h intersect {det(U,V)(w)=0} = Z U + D K_(h-1),

and the sum is direct as abelian groups. Dependence gives integral t by
primitivity, and subtracting tU proves the inclusion; the other inclusion
and directness follow by evaluation. For g_U>1 the quotient over this
subgroup has order dividing g_U. Clearing a full evaluated functional by
HNF is unnecessary when g_U=1; the two leading-coordinate cuts obtain
K_(h-1) directly.
