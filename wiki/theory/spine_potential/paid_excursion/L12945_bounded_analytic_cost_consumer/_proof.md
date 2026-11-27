---
name: theory/spine_potential/paid_excursion/L12945_bounded_analytic_cost_consumer/_proof
title: "L12945: Proof"
desc: "Bounded analytic source cost forces rationality."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L12945: Proof

***

For shortcut T(x)=x/2 at even x and (3x+1)/2 at odd x, fix one
positive integer m. Put X_n=T^(4n)(m), O_n equal to the number of odd steps
before time 4n, p_n=3^(O_(n+1)-O_n), and

    16X_(n+1)=p_n X_n+b_n,  Y_n=X_n/3^O_n,  g_n=b_n/3^O_(n+1).

The full linear carry matrix at height h and width K has raw entries

    Araw_(i,j)=b_(i+j)3^(O_(i+K+1)+O_j-O_(i+j+1)), i<h, j<=K.

Dividing each row by its full nonzero integer gcd gives A(h,K); a zero row
remains zero. These equations are equivalent to sum_j c_j3^O_j g_(i+j)=0.
The original linear value is phi(c)=sum_j c_jX_j, with endpoint X_(h+K).

The coefficient stopping time sigma(m) is the first u>=1 with 3^o_u<2^u.
A positive coefficient survivor means sigma(m)=infinity. Every local word,
state and endpoint below belongs to this same original.

Assume one ordinary positive m has sigma(m)=infinity.With the literal definitions,

    g_n=b_n/3^O_(n+1),   Y_n=X_n/3^O_n,
    16Y_(n+1)=Y_n+g_n.

Since b_n<=65 and 3^O_n>=16^n,

    0<=g_n<=65/16^(n+1),
    Gamma_n:=16^n Y_n=m+sum_(i<n)16^i g_i,
    m<=Gamma_n<=m+65n/16.                               (AB)

Fix a real r>1/16. For an actual finite integer relation c killing the first
h carry rows, with its actual original value S=X dot c!=0, define

    B_r(c) = (sum_j |c_j| 3^O_j r^j)/|S|.               (AN)

All support is included. In particular 3^O_j is the actual original prefix
weight, not a constant block multiplier or a density approximation.

**Analytic compactness consumer AC (author proof).** If there are such
relations at unbounded heights h with B_r(c)<=C_m for a fixed r>1/16 and a
finite C_m, then G(z)=sum g_n z^n is rational. Therefore AC contradicts the
positive-survivor nonrationality theorem L11424.

Proof. Extend each finite vector by zeros and put

    a_(h,j)=c_j 3^O_j/S.

Then sum_j a_(h,j)Y_j=1 and sum_j a_(h,j)g_(i+j)=0 for i<h. Also
sum_j |a_(h,j)|r^j<=C_m. A diagonal subsequence converges coordinatewise
to a_j, with sum |a_j|r^j<=C_m by finite partial sums. The tail estimates

    sup_(j>=J) Y_j/r^j
      <=sup_(j>=J)(m+65j/16)/(16r)^j ->0,
    sup_(j>=J) g_(i+j)/r^j
      <=(65/16^(i+1)) sup_(j>=J)(16r)^(-j) ->0

pass both source and every fixed row to the limit. Thus

    sum a_jY_j=1,        sum a_j g_(i+j)=0 for every i>=0.  (AL)

The power series F(z)=sum a_j z^j is analytic on |z|<r and is not zero,
because its source pairing is 1.

For completeness, analytic annihilation here implies a finite recurrence.
On the Banach space of sequences v with norm sup_n 16^n|v_n|, let
(Lv)_n=v_(n+1). Its operator norm is 1/16. The bound AB puts g in this
space, and AL says F(L)g=0, with absolute operator convergence. Choose
s between 1/16 and r such that F has no zero on |z|=s. There are finitely
many zeros inside that circle. Let P be their polynomial, counting
multiplicity, and H=F/P. Both H and 1/H are analytic on a neighborhood of
the closed s-disc. Their Taylor series therefore define inverse operators
H(L) and (1/H)(L). They commute with P(L), so F(L)g=0 implies P(L)g=0.
This is a finite constant-coefficient recurrence.

Although the diagonal limit might have irrational real coefficients, the
sequence g is rational. The infinite recurrence matrix has rational entries
and finitely many columns. Its rank is attained on finitely many rows and is
the same over Q and C; a nonzero complex nullvector therefore gives a nonzero
rational nullvector of the whole matrix. Hence G is rational over Q as well.
This proves AC.

Where integrality enters: L11424 uses the ordinary fixed positive integer
trajectory to turn eventual parity periodicity into a positive cycle and a
coefficient dip. The analytic part of AC by itself is a general sequence
lemma. It is not an integrality argument for arbitrary 2-adic words.

The division by actual S is legitimate for this analytic consumer because it
preserves the exact source pairing 1 in AL. It does NOT erase the old image
quotient S/16^h in the finite divisibility consumer, nor furnish an upper
bound for Pi_m(H). It is a different conditional route to the same win.
Integer scaling cancels from AN; in the general AC formulation no primitive
height gain is being claimed. The arithmetic must still enter a proof of its
uniform bound using the original positive source.

Equivalently, every hypothetical positive survivor would force the infimum
of AN over all finite widths at height h to tend to infinity. This is a
conditional lower-divergence theorem, not a counterexample to a universal
survivor-exclusion supplier: no such survivor has been exhibited. Proving
the opposite upper bound from its arithmetic would exclude the survivor.
Its proposed upper supplier is a whole-target contradiction step; no strict
logical weakening is asserted.
