---
name: theory/g2_divergence/pole_excursions/L4626_finite_center_rigidity/_proof
title: "Finite normalized poles and centers cannot carry unbounded slopes \u2014 argument"
desc: "Finite normalized poles and centers cannot carry unbounded slopes."
tags: []
sources: []
created: "2026-10-27T10:50:00Z"
updated: 2026-10-27T11:06:55Z
---

# Finite normalized poles and centers cannot carry unbounded slopes — argument

Use the notation and rational literal branches of
[[theory/g2_divergence/pole_excursions/L4625_exact_pole_shadows/_index|the shadow calculation]].
For a word $V$ of length $g$ and weight $A$, write
$T_V(x)=(3^A x+C(V))/2^g$, and put
$E(V)=C(V)+2^g-3^A$. The exact identity

$$
E(V)=\sum_{i:V_i=0}2^i3^{A-A_i},\qquad
A_i=\#\{j<i:V_j=1\}
$$

follows by iterating the fixed-point coordinate $x+1$. In particular
$E(V)>0$ exactly when the word contains a zero.

## Finite normalized poles

Take successive nonempty blocks of length at most $B$. If output odd
runs have length at most $R$, concatenating $R+1$ blocks guarantees an
output zero and keeps the combined length at most $B(R+1)$. For input
word $W$, output word $Z$ and endpoint slopes $a,a'$, direct substitution
in $y+1=a(x-c)$ gives

$$
c'=T_W(c)-\frac{E(Z)}{2^g a'}.
$$

There are finitely many possible $c,c',W,Z$. The numerator is positive,
so the denominator difference is nonzero and
$a'=E(Z)/(2^g(T_W(c)-c'))$ belongs to a finite set. Between these
boundaries, a bounded number of factors $3^{f-e}$ leaves only finitely
many slopes. Finitely many initial blocks cause no exception to finiteness.
This proves the first assertion without classifying the resulting bank.

## Two finite sets of centers

Now suppose
$y_t=a_0 3^{J_t}(x_t-b_i)+d_i$, with finitely many rational pairs.
Let $e,f$ be the actual input and output parities. The exponent update
and the affine equality at the next time give

$$
a_0 3^{J'}\bigl(T_e(b_i)-b_j\bigr)=T_f(d_i)-d_j.
$$

If both differences vanish, the centers follow the indicated branches
separately. Otherwise the equation is either impossible or determines
one value of $J'$. Hence all nonzero-difference transitions lie in a
finite exceptional exponent band.

Choose $D$ bounding the negative binary valuations of every center.
A branch at a rational whose denominator contains a factor two increases
that denominator exponent by one, irrespective of the branch bit. At
an odd-denominator center, a wrong parity branch introduces such a
factor. Therefore no such branch can be followed by more than $D+1$
center transitions from the finite list. Since $|J'-J|\le1$, sufficiently
far outside the exceptional band the next $D+2$ transitions remain
outside it. Both centers there must be odd-denominator rationals and
both branch bits must be their literal parities.

In this outer region the ordered center pair, and therefore the increment
of $J$, evolves deterministically. There are finitely many center pairs.
An excursion that climbs arbitrarily far above the band must repeat a
center pair with positive total exponent increment. Once a whole copy
of that cycle lies sufficiently above the band, every subsequent copy
stays outside and repeats forever. A cycle with zero or negative
increment cannot produce arbitrary additional height. The same argument
below the band uses a negative-increment cycle. Including the finite
initial exponent, both possible unbounded directions would force an
eventually periodic actual input parity sequence.

A periodic parity tail of length $g$, weight $A$ and carry $C$ has the
unique odd-denominator 2-adic source
$C/(2^g-3^A)$. Indeed every complete repetition fixes one more block
of binary digits. An ordinary integer with that tail equals this
rational and returns to itself after the block. It cannot diverge.
This proves boundedness of $J$ under the stated divergent-input hypothesis.

For bounded block spacing, adjoin the finitely many intermediate
center pairs obtained from all branch words of the bounded lengths.
The preceding proof then applies at every time. Unbounded block
lengths and infinitely many center values evade this reduction.

## Controls and ordinary use

The center calculation has analogues for $3x-1$ and $5x+1$; periodic
ordinary sources are explicitly excluded by the divergence assumption.
It proves a limitation of finite controllers, not absence of divergent
sources. The essential ordinary input is one infinite integer trajectory:
a sequence of different finite lifts need not equal a periodic rational
source. No claim that every finite bank is an inverse merge is made.
