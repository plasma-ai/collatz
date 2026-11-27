---
name: theory/models_computation/guarded_mod8/L1208_triangular_lexicographic_obstruction/_proof
desc: "Positive scalar recurrences, endpoint residue connectivity and separate reversal induction."
tags: []
sources: []
created: 2026-10-24T17:40:00Z
updated: 2026-10-24T17:40:00Z
---

# theory/models_computation/guarded_mod8/L1208_triangular_lexicographic_obstruction/_proof

## 1. Conventions and warrant

The canonical word is LwR, where w is the binary expansion below the leading
1; binary letters are f and t. The label of each binary letter is the
value of its preceding prefix modulo 16. The left marker resets that
residue to 1; the right marker is labelled by n modulo 16. Canonical values
in this proof mean evaluation of the composed symbol maps at the zero
vector. Put T(n)=n/2 for even n and (3n+1)/2 for odd n, and let E4 be
the set hitting 7 modulo 8 at one of times 0,...,4. A lower index denotes
higher priority throughout.

This is the author-recorded argument for
[[theory/models_computation/guarded_mod8/L1208_triangular_lexicographic_obstruction/_index|the stated obstruction]]. It consumes the finite-family
arithmetic in L1201 and the definitions and live-rule invariant in
L1200/L1204, at their author standing. No independent verification is claimed.

## 2.1 Statement and order soundness

Every labelled symbol acts on N^r by F_sigma(z)=A_sigma z+b_sigma, with
A_sigma lower triangular, positive integer diagonal and all coefficients
nonnegative integers. Use lexicographic order, coordinate 1 highest.
Words are composed either forward or in reverse. Assume all A rules,
all B rules and the 50 live D copies are retained and weak for every input.

For Omega_H={n>=H: 3 does not divide n, n outside E4}, the canonical
value Phi(n) is one constant vector for sufficiently large H. Thus no A,
B or live D copy can be strict. A finite sequence of these stages removes
only forced-hit copies, never all B or all D.

The maps preserve weak and strict lexicographic order: the first differing
coordinate stays the first differing coordinate, multiplied by its positive
diagonal coefficient. The order is well founded by induction on r.
Strictness consequently persists through every finite context.

Closure of rational series under reversal does not by itself preserve
this triangular induction. Also an invisible coordinate need not have
slope 1: F(x)=2x evaluated from zero is a counterexample. Zero support
and reversal are handled directly below; no natural component-growth
or polynomial-configuration theorem is used.

## 2.2 Arithmetic interfaces

**One-step pairs.** For each guarded edge between unit sources n and
their images Tn outside E4, fixing n modulo 768 realizes the same endpoint
labels modulo 16 and the same predicates. Choose n uniformly in a large
dyadic interval in that class. Both n and Tn then have asymptotically
uniform frequencies of every fixed binary word. Indeed the output is an
arithmetic progression of fixed step in an interval of comparable length.
Both distributions have bounded density relative to uniform words of one
of finitely many adjacent lengths. The usual disjoint-window count estimate
therefore applies simultaneously. The two lengths differ by O(1).

Exhaustive enumeration modulo 768=3*256 gives 13 vertices

    G={0,1,2,3,4,5,6,8,9,10,11,12,13}

and this strongly connected adjacency list:

    0:0,8    1:2,10    2:1,9     3:5,13    4:2,10
    5:0,8    6:3,11    8:4,12    9:6      10:5,13
   11:1,9   12:6      13:4,12.

The modulus is exhaustive: E4(n) depends on n modulo 128, E4(Tn) on
n modulo 256, the endpoint labels on n modulo 32, and the unit condition
on n modulo 3. Every edge has arbitrarily large representatives, with
both endpoints above any fixed cutoff. This is not an orbit sample.

**Expanding pairs.** L1201 proof Sections B, D and F supply actual finite
positive U/W segments x0 -> ... -> x1, for arbitrarily large k, with

    ell1-ell0 >= delta*k,       ell0,ell1 <= C*k+O(1),

and uniform fixed-window frequencies in each fixed macroscopic subinterval
of both endpoint words. Their low s>=7 bits agree, so their final mod-16
labels agree. Every point is outside E4 and eventually above any cutoff.
The free variable v occurs in x0 with coefficient invertible modulo 3;
a fixed positive proportion of choices therefore have unit source.
Intersect that event with the asymptotically full typicality events.
All later points are units as well.

These are arithmetic inputs for deliberately constructed finite families,
at L1201's author standing. They assert no randomness of a given integer
orbit. No arctic value comparison or L1205 configuration theorem is used.

## 2.3 Positive affine recurrence lemma

After four initial positions, a binary letter's prefix-mod-16 label is
its preceding four bits. The 32 labelled binary letters consequently
have frequency 1/32 on typical words. Suppose a_sigma>=1 and, for a fixed
final residue q, g_sigma(q),h(q)>=0. Right-to-left scalar evaluation is

    S_q(w)=a_1...a_L h(q) + sum_i a_1...a_(i-1) g_(sigma_i)(q).

Call q active if h(q)>0 or some g_sigma(q)>0. An inactive q gives S_q=0
exactly, regardless of the slopes. Put

    lambda=(1/32) sum_sigma log(a_sigma).

For an active q, lambda>0 and fixed c>0,B(q)>=0, typical words satisfy

    log(1+c*S_q(w)+B(q))=lambda*L+o(L).               (R)

For the upper bound, S_q<=C_0(L+1) product_i a_i. A positive terminal
value gives the matching lower bound. Otherwise a letter with positive
forcing occurs in the last epsilon*L positions, by macroscopic window
typicality. Its summand contains the product over all preceding positions.
The omitted logarithmic weights are O(epsilon*L). Take epsilon small
first, then L large. This proves (R), uniformly over finitely many q.

For left-to-right evaluation the same argument uses positive forcing in
the first epsilon*L positions. If lambda=0, every a_sigma=1, since all
their logarithms are nonnegative, and S_q=h(q)+sum_i g_(sigma_i)(q)
exactly. No internal-product classification or tail estimate is needed.

## 2.4 Forward induction

Induct on coordinate k, keeping for every j<k:

- Phi_j is constant on Omega_H;
- every binary suffix coordinate j equals psi_j(q)=(b_R^q)_j, where q
  is the full numeral's final residue, including atypical suffixes.

The lower coordinates agree at both endpoints of a retained canonical
step between Omega_H numerals. Along its weak lexicographic derivation
they must stay equal, coordinate by coordinate. Hence Phi_k is weak
throughout the derivation and Phi_k(Tn)<=Phi_k(n).

The suffix induction gives the recurrence of Section 2.3 with

    a_sigma=(A_sigma)_kk,
    g_sigma(q)=(b_sigma)_k+sum_(j<k)(A_sigma)_kj psi_j(q),
    h(q)=(b_R^q)_k,
    Phi_k(n)=c*S_q(w)+B(q),       c=(A_L)_kk>=1,

where B(q)>=0 is fixed. If no q is active, suffix coordinate k is zero
exactly. Phi_k is then a residue function; graph connectivity and weak
descent make it constant. This closes the invisible-coordinate case.

Otherwise suppose lambda>0. An edge from an inactive source residue to
an active target residue contradicts weak descent on typical one-step
pairs by (R). Activity is backward closed in a strongly connected graph,
so every q is active. On the common-residue expanding pair, (R) gives

    log(1+Phi_k(x1))-log(1+Phi_k(x0))
          =lambda*(ell1-ell0)+o(k)>0,

a contradiction. Thus lambda=0 and every binary a_sigma=1.

Put m(q)=c*sum_sigma g_sigma(q)/32. Typical one-step pairs give
m(q)<=m(r) on each edge r->q. Strong connectivity makes m one constant.
The expanding pair then gives

    Phi_k(x1)-Phi_k(x0)=m*(ell1-ell0)+o(k),

so m=0. Every g_sigma(q) is nonnegative; all are zero for q in G.
Every binary suffix coordinate k therefore equals h(q), exactly.
This supplies the suffix induction, including initial and terminal windows,
because the resulting coefficient identities hold for every label.
Finally Phi_k is a residue function and the graph makes it constant.

Nonzero forcing is detected near the right end of typical words. Zero
suffix support is handled separately; no slope constraint is imposed on
invisible coordinates. Marker and ternary-letter values are not assumed zero.

## 2.5 Reversed induction

For reversed composition evaluate F_L(0)=b_L, then scan the original
numeral's binary letters left to right. Inductively, lower prefix coordinates
j<k equal (b_L)_j, while their canonical outputs are constant on Omega_H.
The k-th prefix value obeys

    u'=a_sigma*u+g_sigma,       u_initial=(b_L)_k,
    g_sigma=(b_sigma)_k+sum_(j<k)(A_sigma)_kj (b_L)_j.

The last marker gives Phi_k(n)=c(q)*u+B(q), c(q)=(A_R^q)_kk>=1.
If the initial value and all forcing vanish, u=0 exactly. Otherwise
the left-to-right version of (R) and the common-residue expanding pair
exclude lambda>0. Thus observable binary slopes are 1.

The additive coefficient is m(q)=c(q)*sum_sigma g_sigma/32. The
one-step graph makes it constant, and the expanding pair makes it zero.
All g_sigma therefore vanish. Every prefix coordinate k equals (b_L)_k,
and the canonical value is a residue function, constant by the graph.
This proves both reversed induction statements without transposition.

## 2.6 Incidence of every retained live rule

Only one arbitrarily large outside-E4 unit step containing a selected
rule is needed; no constant configuration or linear-use count is consumed.

- A live D copy has a five- or seven-parity window without 111. Extend
  it by zeros to length eight. The resulting residue modulo 256 gives
  both n and Tn outside E4 and has arbitrarily large unit representatives.
  The exact diagnostic finds an endpoint class for all 50 copies.
- For each B rule, fix such a low residue with first parity 1. Choose
  arbitrarily large unit representatives in its leading-mantissa band
  (1,4/3), (4/3,5/3), or (5/3,2). The canonical carry sweep ends at the
  corresponding B rule. Each open band contains such representatives.
- For A with prefix q, binary bit b and carry d, put the nine-bit pattern
  binary4(q) b reverse(w5(d)) 00 high above that fixed low residue, where
  w5(0)=00, w5(1)=01, w5(2)=11. The two low zeros reset every carry to 0;
  the next two bits make it d; the four higher bits set the unchanged
  prefix label. The expanded dynamic rule pre-executes only the two
  lowest transitions. Further high digits adjust the source modulo 3
  and its size without changing the occurrence. This re-derives the
  pattern fact used in L1207 without consuming its comparison proof.

Both canonical endpoint vectors are equal; all intermediate steps are
weak. A strict occurrence would make the endpoint comparison strict.
Thus every A, B and live D copy survives. Induction over stages proves
the stated obstruction. This proves the asserted affine obstruction.

## 2.7 Exact polynomial extension

The same proof covers

    F_sigma,k(z)=a_sigma,k*z_k+P_sigma,k(z_1,...,z_(k-1)),

with a_sigma,k>=1 and P any polynomial with nonnegative integer
coefficients. Substituting the fixed lower suffix/prefix coordinates
turns P into the same nonnegative forcing g. Markers have the same form;
these maps preserve lexicographic order as before. Hence this specified
nonlinear extension also collapses on Omega_H.

This does not cover nonlinear dependence on the current coordinate,
internal-state priority blocks, signed coefficients, or every polynomial
termination order. The conclusion is restricted to the displayed polynomial form.

## 3. Integrality, controls and verification

The comparisons use one finite positive numeral at each endpoint of an
actual finite derivation. The left marker is reached during each carry
sweep; left-infinite 2-adic words cannot serve as these witnesses. The
residue graph and affine offsets are specific to the positive 3x+1 map.
A cyclic control cannot have a strict step under any weakly oriented
context-monotone order, so the retained 3x-1 and 5x+1 cycles remain
uncertified. No assertion of convergence follows from a rank obstruction.

From the repository root run
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/evidence/main.py`.
Its exact finite checks test the constructions and retained witnesses;
they do not verify a quantified asymptotic theorem or confer independent standing.
