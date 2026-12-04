---
name: theory/models_computation/L9642_variable_prefix_zero_fibre/_proof
desc: "Exact argument, coefficient costs, scope and controls."
tags: []
sources: []
created: 2026-10-28T08:02:56Z
updated: 2026-10-28T08:02:56Z
---

# theory/models_computation/L9642_variable_prefix_zero_fibre/_proof

***

For a nonempty exponent word W, use the native affine map
f_W(x)=(3^{|W|}x+B_W)/2^{sum W}. Its numerator is defined by
B_empty=0 and B_(W,e)=3B_W+2^{sum W}. Write T_W=2^{sum W},
Q_W=3^{|W|} and D_W=T_W-Q_W. A complete source of positive
conductor D has rotations x_i=rho_i/D with the original, unreduced D.

Let the prefixes P_i share type (p,a), with t=2^a, q=3^p and numerators
B_i. Keep one Bezout pair u q+v t=1. At cut i put

    c_i = u y_i + v x_i = (x_i+u B_i)/t.

Let the tails have type (l,b), Q_V=3^l, T_V=2^b, and numerator C_i.
The full common type has Q=q Q_V and T=t T_V. For a transition from
label i to label j, direct substitution gives

    c_j = (Q c_i + A_ij)/T,
    A_ij = C_i + v Q_V B_i + u T_V B_j.               (P3.1)

On an ordinary source each c_i has the same parity u+v. Thus a common
interval follows from span(A_ij)<2(T+Q), and forces a small nonzero
even difference if the weighted difference vector is not identically
zero. Distinct labels alone do not establish that last condition.

Here is an exact counterexample to that inference and its finite repair.
Take P_0=(1,2), P_1=(2,1), so t=8,q=9,u=1,v=-1 and B_i=5,7. The two
tail words are

    (1,1,2,1,1,3,3),  (4,1,2,1,1,1,2).

They have type (7,12). Form the four product labels, with the first
prefix and first tail as label 0, first prefix and second tail as 1,
second prefix and first tail as 2, and second prefix and second tail
as 3. Full blocks have T=32768, Q=19683, D_0=13085. The intersection
of all edge windows is

    (-3837/2617, 12117/2617).

For the exact zero fibre, an all-zero walk has a constant c=A_ij/D_0.
Group the directed edges by that exact value and enumerate their simple
cycles. The cyclic values are exactly

    12508/13085, 25074/13085, 16326/13085,
    28892/13085, 4140/2617.

The first four occur on self-loops; the last occurs on the mixed cycle
0 -> 3 -> 0. Thus the mixed source really can have all coordinate
differences zero. Every periodic zero walk contains a simple cycle in
one fixed-c graph, so this enumeration also covers arbitrary lengths.
None of these five values is an even integer. This removes the exact
zero fibre for this four-label grammar, without assuming it away.

When a difference is nonzero, the energy proof supplies a literal vector
of mass at most four and magnitude below two. When all differences are
zero, subtract the nearest even integer, 0 or 2, from the listed c.
There is an actual exponent-one edge in either prefix, so its identity
1=2x_{j+1}-3x_j implements the subtraction on the original list. The
resulting mass is at most ten (including cancellation), with even sum
and nonzero magnitude below two. The nonzero-edge case has support at
most four and height one; the zero correction has support at most three
and height at most six. Thus support four, mass ten and height six are
uniform bounds for the repaired grammar. The mixed 0,3 example retains
D_full=686321335 and N=-286906970.

All 5,460 label words of lengths 1..6 were tested: 5,430 had a nonzero
edge case and 30 were all-zero cases; all compiled literal vectors
passed, with maximum mass ten. The theorem for arbitrary lengths uses
the complete four-state zero graphs, not extrapolation from that census.

**Standing:** the mixed-label nonvanishing assertion is false with the
explicit 0,3 counterexample. Its repair is proved for this finite alphabet.
It supplies no arbitrary-alphabet zero-graph escape theorem.
