---
name: theory/models_computation/L9644_short_square_native_nonvanishing/_proof
desc: "Exact argument, coefficient costs, scope and controls."
tags: []
sources: []
created: 2026-10-28T08:02:56Z
updated: 2026-10-28T08:02:56Z
---

# theory/models_computation/L9644_short_square_native_nonvanishing/_proof

***

For a nonempty exponent word W, use the native affine map
f_W(x)=(3^{|W|}x+B_W)/2^{sum W}. Its numerator is defined by
B_empty=0 and B_(W,e)=3B_W+2^{sum W}. Write T_W=2^{sum W},
Q_W=3^{|W|} and D_W=T_W-Q_W. A complete source of positive
conductor D has rotations x_i=rho_i/D with the original, unreduced D.

This construction excludes the all-zero vector of weighted native differences.
It does not assert that any resulting difference has magnitude below two.
Assume a primitive nonterminal ordinary cycle of length K. Every odd
rotation x_i is at least three. Multiplying its source recurrences gives

    2^{A/K} = (product_i (3+1/x_i))^{1/K}
             <= 10/3 < 2^{7/4},

so 4A<7K. The last comparison is exact: 10000<10368.

The exponent word is primitive: if it were a proper power V^m, then
the affine map f_V and its power would have the same unique fixed point,
because 3^{|V|}/2^{sum V} is positive and unequal to one. The ordinary
cycle would already close after V, contrary to its minimal period.

**Short-square lemma.** Such a primitive positive-conductor word contains
a proper consecutive square U U with

    U in {(1),(2),(1,2),(2,1)},  2|U|<K.             (P5.1)

If there is no 11 or 22, every run over {1,2} alternates. If there is also
no 1212 or 2121, each such run between entries at least three has length
at most three. Charge a separating entry at least three to the following
run. For run lengths 0,1,2,3 the minimum total weights are respectively
3,4,6,7 on 1,2,3,4 entries. Each ratio is at least 7/4, contradicting
4A<7K. If there are no entries at least three, the cyclic word is
alternating and supplies a two-letter square. A square covering the
entire word violates primitivity; the exceptional one- or two-letter
positive-conductor cases cannot satisfy 4A<7K. Hence the square is proper.
The finite test exhaustively checked 1,296 primitive positive-conductor
words over exponents 1..4 at lengths 2..8 under 4A<7K. This checks the
selector; the argument proves it at all lengths and exponents.

For any native prefix P write

    T_P=2^{a_P}, Q_P=3^{k_P}, D_P=T_P-Q_P,
    epsilon_P=1 if D_P<0, and -1 if D_P>0,
    c_P(x)=epsilon_P(f_P(x)-x)=a_P^* x+b_P^*,
    a_P^*=|D_P|/T_P>0, b_P^*=epsilon_P B_P/T_P.

The star distinguishes the chart slope from the exponent weight. For
the four short prefixes in (P5.1) these charts are

    c_1(x)=(x+1)/2,       c_2(x)=(x-1)/4,
    c_12(x)=(x+5)/8,      c_21(x)=(x+7)/8.            (P5.2)

All are positive when x>=3, and all four have |D_P|=1. Their actual
native endpoint-minus-start definitions make them even integers on
one ordinary source. This parity does not follow for an arbitrary
positive rational source and is not being assumed there.

Choose cut s_0 at U U, cut s_1 one U later, and any third cut after
s_1 and before the period closes. Give the first two cuts chart U;
give the third cut its actual one-step prefix chart. Every such
one-step chart also has positive slope and positive value on a
nonterminal ordinary source. Charts are allowed to overlap the cut
arcs: their coordinates still refer to actual native endpoints.

For an arc W_s between successive cuts the induced map is

    c_{s+1}=ell_s c_s+beta_s,
    ell_s=(Q_{W_s}/T_{W_s}) (a_{s+1}^*/a_s^*)>0,
    beta_s=a_{s+1}^* B_{W_s}/T_{W_s}
                   +b_{s+1}^*-ell_s b_s^*.         (P5.3)

The product of the ell_s is Lambda=3^K/2^A<1. More decisively, the
first arc is U and its endpoint charts are identical, so

    beta_0=0,  c_1=(Q_U/T_U)c_0.                    (P5.4)

This follows by direct substitution, or by observing that f_U(x)-x
is an eigenfunction of composition with f_U.

Positive odd weights making every induced map contracting always exist,
with an explicit finite cost. For m cuts (here m=3), set

    v_s=sum_{j=0}^{m-1} product_{t=0}^{j-1} ell_{s+t}.

Then v_s-ell_s v_{s+1}=1-Lambda>0. Choose a positive integer B clearing
the denominators of all v_s and Lambda, so V_s=B v_s and
delta=B(1-Lambda) are positive integers. Take an integer
M>=max(1,ceil(max ell_s)) and put

    h_s=2M V_s+1.

These weights are odd and satisfy

    h_s-ell_s h_{s+1}=2M delta+1-ell_s>0.

Their height is at most 2MB max v_s+1. Set z_s=h_s c_s,
mu_s=ell_s h_{s+1}/h_s<1 and d_s=z_{s+1}-z_s. On the homogeneous
first edge,

    d_0=(mu_0-1)h_0 c_0<0.                         (P5.5)

Thus the complete weighted difference vector cannot be zero on any
hypothetical ordinary nonterminal source. This proof uses native
closure, positivity and the repeated prefix. It does not assume the
source is nonintegral. Each d_s is a literal vector with sum zero,
support at most four, mass at most 2(h_s+h_{s+1}), and height at most
2 max(h_s,h_{s+1}) if coordinates coincide (the uncombined coefficient
height is max(h_s,h_{s+1})). Its original numerator uses D_full.

**Standing:** (P5.1)--(P5.5), including finite weight cost and nonvanishing,
are author-proved. They do not bound |d_0| from above. This is a repair
of one load-bearing link, not a proof of cycle exclusion.
