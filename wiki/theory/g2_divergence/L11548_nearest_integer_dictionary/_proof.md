---
name: theory/g2_divergence/L11548_nearest_integer_dictionary/_proof
title: Nearest-integer dictionary for positive rational-base paths — proof
desc: Complete author argument, with its ordinary-integer scope and remaining limitations.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: 2026-10-31T21:28:12Z
---

# Nearest-integer dictionary for positive rational-base paths — proof

***

Write $R=p-q$, $r=p/q$. Distance to the nearest integer is denoted
$\|\cdot\|$. The proof uses one whole positive ordinary integer path;
a separately chosen finite realizer for every word is insufficient.

## From a real orbit to an integer path

Let $k_n$ be the nearest integer to $\theta r^n$, and put
$\epsilon_n=\theta r^n-k_n$. It is unique because $1/p<1/2$.
The integer

$$
b_n=qk_{n+1}-pk_n=p\epsilon_n-q\epsilon_{n+1}
$$

has absolute value at most $1+q/p<2$, hence is in $\{-1,0,1\}$.
An error cannot vanish: a zero error forces $b_n=0$ and the next
error to vanish, since $q/p<1$. Iterating would make $q^j$ divide
the fixed nonzero integer $k_n=\theta r^n$ for all $j$.
Nor can $|\epsilon_n|=1/p$: then $b_n$ is its sign and
$\epsilon_{n+1}=0$, giving the same contradiction.

If $b_n=1$, the error changes from positive to negative; if $b_n=-1$,
it changes from negative to positive; and if $b_n=0$ its sign stays.
Thus $s_n=\mathbf 1_{\epsilon_n<0}$ satisfies
$b_n=s_{n+1}-s_n$. Set

$$
h_n=qk_n-s_n.
$$

Direct substitution gives $qh_{n+1}=ph_n+Rs_n$.
The $h_n$ tend to infinity. After deleting a finite prefix they form
the required positive integer path. This is an existence statement;
the same-time coordinate is $qk_n-s_n$, not $pk_n-s_n$.

## From an integer path to a real orbit

The recurrence and coprimality give $h_n\equiv-s_n\pmod q$.
Define

$$
\phi_n=\frac Rp\sum_{j\ge0}s_{n+j}(q/p)^j\in[0,1],
\qquad
\theta=\frac{h_0+\phi_0}{q}>0.
$$

The identity $p\phi_n=Rs_n+q\phi_{n+1}$ implies
$\theta r^n=(h_n+\phi_n)/q$ by induction. Therefore the integer
$k_n=(h_n+s_n)/q$ satisfies

$$
\theta r^n-k_n=\frac{\phi_n-s_n}{q}
              =\frac{\phi_{n+1}-s_n}{p}\in[-1/p,1/p].
$$

These are indeed the unique nearest integers. The preceding argument
also shows the endpoints cannot occur. Nothing requires $\theta$ to be
algebraic or rational.

For $R=1$ the recurrences $qh_{n+1}=ph_n+s_n$ and
$p\phi_n=s_n+q\phi_{n+1}$ are the decoupled integer and fractional
recurrences (3.1) and (3.2) of
[[../library/dubickas_mossinghoff_2009_lower_bounds_z_numbers/_index|Dubickas
and Mossinghoff, Lower bounds for Z-numbers, Section 3, pp. 1840-1842]],
which they recall from Mahler and Flatto, and with $\lambda=q\theta$,
$\phi_0$ is their series for $\{\lambda\}$ after (3.7), with $s_n$ as
their binary digit. Here the decoupling is applied to every positive
integer path and to the symmetric window $\|\cdot\|\le1/p$; no source
result is a premise.

## Literal shortcut interpretation

For shifted native coordinate $z=x+1$, the odd and even branches are
$F_1(z)=3z/2$, $F_0(z)=(z+1)/2$. The words $110$ and $101$ give
$(9z+4)/8$ and $(9z+6)/8$. Substitution $h=(z+4)/2$ gives

$$
8h_{n+1}=9h_n+s_n.
$$

A positive native whole path has even $z$ and hence positive integer
$h$. Conversely a positive integer $h$ path grows at least as
$(9/8)^n h_0$. After finitely many blocks $z=2h-4>1$.
Integrality of the endpoint of either prescribed block forces its
three internal native parity guards, because its total multiplier is
odd and its denominator is $2^3$. Thus the two existences are equivalent.

Every such positive native whole path diverges. Its odd runs, including
seams, have length at most three, so complete depth
$D(x)=\sup_{t\ge0}(3v_2(T^t x+1)-2t)$ is uniformly bounded.
Consequently L528 would exclude it. The dictionary does not establish
that exclusion.

## Other alphabets and retained congruences

For the label order $(1110110,1101110)$, deposits are $(136,172)$
and $(p,q)=(243,128)$. The coordinate

$$
h=(115z+136)/36,\qquad h\equiv106\pmod{115}
$$

obeys the same recurrence. After one block, $z\equiv5\pmod9$;
each subsequent block entrance has $z\equiv0\pmod4$. Hence $h$
is an integer after that possible prefix. Conversely the displayed
coset makes $z=(36h-136)/115$ integral. Positivity follows after a
finite shift, and the whole recurrence supplies the complete native
guards. Since $p=q\pmod{115}$, the coset is preserved.

For $(11110111000,11110110100)$, the deposits are $(2224,2352)$
and $(p,q)=(2187,2048)$. Here

$$
h=139(z+16)/128,\qquad h\equiv0\pmod{139}.
$$

Both input guards imply $z\equiv-16\pmod{128}$. The converse and
preservation follow as above. An unrestricted nearest-integer
exclusion is sufficient for either native exclusion; dropping these
cosets in the reverse direction is unjustified.

The formulas by themselves exclude no control cycle. For $p/q=3/2$
every positive integer has an allowed digit, so the positive path from
$h_0=1$ exists forever. Any escape argument must use more than this
dictionary. The signed native $5,7$ cycle corresponds under the
usual sign reflection to $h=0,-1$, outside the positive growing
condition used here.
