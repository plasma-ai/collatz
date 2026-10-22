---
name: theory/g2_divergence/L962_positive_two_state_rank_obstruction/_proof
desc: |
  Odd-length carry permutations force periodic spectral equalities.
  A two-state characteristic-polynomial argument makes the word value
  uniformly comparable to one exponential in length, which actual
  repeated 110 segments contradict.
tags: []
sources: []
created: 2026-10-21T16:02:37Z
updated: 2026-10-21T16:02:37Z
---

# theory/g2_divergence/L962_positive_two_state_rank_obstruction/_proof

Assume the weak inequalities in the
[[theory/g2_divergence/L962_positive_two_state_rank_obstruction/_index|statement]].
Products in this proof use ordinary matrix arithmetic. All binary words
are read from low bit to high bit; leading zeroes in an internal block
are retained. The full integers always have canonical positive ends.

## Positive realization of every periodic multiplier loop

Fix `S>=max(s+3,8)`. An input `n=2^S A-5`, with `A>=1`, has the
actual three-step segment

\[
 n\longmapsto 3\,2^{S-1}A-7
  \longmapsto 9\,2^{S-2}A-10
  \longmapsto 9\,2^{S-3}A-5.                 \tag{1}
\]

Its input depths are two, one and zero; all inputs exceed one.
The low words of the endpoints represent `2^S-5` and
`2^(S-3)-5`. Writing `W=A-1` for the remaining input word, the
remaining output represents `9W+8`. Thus its initial carry is eight.
A digit `e` at carry `k` emits `(9e+k) mod 2` and changes the carry
to `floor((9e+k)/2)`.

Let `L>=1`, `D=2^L-1`, and let `0<=w<D`. Set

\[
 k=\left\lfloor\frac{9w}{D}\right\rfloor,
 \qquad z=9w-kD.
 \qquad 9w+k=z+2^L k.                       \tag{2}
\]

This is a length-L loop at carry `k`, reading the L-bit block for
w and emitting the L-bit block for z. Every such loop has an actual
positive realization in (1). Four zero input bits clear any carry
to zero. From zero, the four-bit word for `ceil(16k/9)` reaches k:
that integer is between zero and fifteen, and multiplying it by
nine then dividing by sixteen has floor k. After any number t of
loop repetitions, clear the carry again with four zeroes and read
`1111`. The last input bit is one and the final carry is eight.
Appending its complete output word `0001` gives the canonical output.

The fixed input prefix has S bits and the fixed output prefix has
S-3 bits. The middle transducer emits one bit per input bit, and the
final carry adds four bits. Consequently the output has exactly one
more bit than the input. Both endpoint residues are `-5 mod 2^s`.
The two contexts around the repeated block are fixed independently
of t and have strictly positive matrix products and boundary vectors.

For a strictly positive two-by-two matrix P, its eigenvalues satisfy
`rho>|mu|`, where rho is positive and simple. Indeed, for entries
a,b,c,d>0 they are

\[
 \frac{a+d\mathbin{\pm}\sqrt{(a-d)^2+4bc}}2.
\]

The larger root exceeds a and d and has positive left and right
eigenvectors; the positive trace makes its modulus strictly larger
than the other's. Hence `P^t/rho^t` tends to a positive rank-one
matrix. Fixed positive contexts therefore give a positive constant
times `rho^t`, up to a factor tending to one.

Write `rho(w)` for the spectral radius of the digit product of the
length-L block. If `rho(w)<=1`, the input H in this realization
stays bounded while the input length tends to infinity. Its rank is
eventually exactly its length. The output's extra bit contradicts
weak decrease. Thus `rho(w)>1`. Comparing the two exponential rates
now gives

\[
 \rho(z)\le\rho(w).                            \tag{3}
\]

If L is odd, D is coprime to nine. The map `w -> 9w mod D`
permutes `0,...,D-1`, so (3) is equality around every permutation
cycle. This argument does not identify endpoints of different
positive segments. Only their proposed rank inequalities are used.

In particular, for every odd `L>=5`, the products for w=1 and w=9
have equal spectral radii. So do their bitwise complements: because
their residues are nonzero, multiplication modulo D sends D-1 to
D-9. The all-zero block additionally gives `rho(A_0)>1`.

## The invertible digit case

Suppose first that A_0 is invertible. Let lambda be its positive
leading eigenvalue. After dividing both digit matrices by lambda
and changing to an eigenbasis of A_0, write

\[
 A=\begin{pmatrix}1&0\\0&t\end{pmatrix},
 \qquad B=\begin{pmatrix}p&q\\r&s\end{pmatrix},
 \qquad 0<|t|<1.                              \tag{4}
\]

Here p is positive: it is the positive left Perron vector of A_0
applied to A_1 times the positive right Perron vector, with positive
normalization. Other displayed entries need not be positive in this
basis. Positivity is retained in the original basis.

Put `C=B A^2 B` and `d=det B`. The w=1 and w=9 equalities say that

\[
 P_L=B A^{L-1},\qquad Q_L=C A^{L-4}            \tag{5}
\]

have the same positive leading eigenvalue `h_L` for every odd L>=5.
As L tends to infinity, their limits have only their first column
nonzero. Their leading eigenvalues tend to p and `C_(11)`, both
positive by the same Perron-vector reasoning. Therefore

\[
 C_{11}=p^2+t^2qr=p.                           \tag{6}
\]

Subtracting the two characteristic equations in (5), and dividing
by the nonzero `t^(L-4)`, gives

\[
 (C_{22}-st^3)h_L+dt^3-d^2t^2=0.              \tag{7}
\]

Suppose `qr!=0`. The numbers h_L cannot be constant. If they were,
their limit would be p; substituting p in the characteristic
equation of P_L would give `d=ps`, contrary to `d=ps-qr`.
Equation (7) thus forces both coefficients to vanish:

\[
 C_{22}=st^3,\qquad d=0\ \hbox{or}\ d=t.       \tag{8}
\]

If d=0, then `qr=ps`, and (6) gives `p+t^2s=1`. Directly
`C_(22)=qr+t^2s^2=s`. Equation (8) implies `s=0`, since
`|t|<1`; hence qr=0, a contradiction.

If d=t, put `X=p+t^2s=tr(B A^2)`. Direct multiplication gives
`C_(12) C_(21)=qr X^2`, while `det C=t^4`. From (6) and (8),

\[
 t^4=ps\,t^3-qrX^2
     =t^4+qr(t^3-X^2).
\]

Thus `X^2=t^3`. It is impossible for t<0. For t>0, B A^2 is
similar to a strictly positive matrix of determinant `t^3`.
For any strictly positive two-by-two matrix, trace squared minus
four times determinant is `(a-d)^2+4bc>0`. Hence `X^2>4t^3`,
again a contradiction.

It follows that qr=0. Equation (6) and p>0 imply p=1. If r=0,
the two original matrices share the positive right Perron vector
of A_0 with eigenvalue lambda. If q=0, they share its positive
left Perron vector with that eigenvalue. This includes the case
q=r=0. If instead A_1 is invertible, the complemented equalities
give the same conclusion after interchanging the digits.

In either case there are constants c,C>0, independent of the word,
such that

\[
 c\lambda^\ell\le H(n)\le C\lambda^\ell.       \tag{9}
\]

For a common positive right vector, bound every terminal v_r above
and below by positive multiples of that vector, apply the word
product, and then the positive row u_r. A common positive left
vector gives the same argument starting with the rows. There are
only finitely many residue selectors, so the constants are uniform.
Also lambda>1, by the all-zero block already tested.

## Both digit matrices singular

A strictly positive singular two-by-two matrix has rank one. Write
`A_i=x_i y_i^T` with both vectors strictly positive, and put

\[
 a=y_0^T x_0,\quad b=y_1^T x_1,\quad
 c_*=y_0^T x_1,\quad d_*=y_1^T x_0.
\]

For the cyclic products in (5), the equal radii are
`a^(L-2)c_*d_*` and `a^(L-4)(c_*d_*)^2`. Thus `c_*d_*=a^2`.
The complemented words give `c_*d_*=b^2`, so a=b=lambda>1.
In an arbitrary linear word, each equal-digit transition contributes
lambda, while opposite transitions contribute c_* and d_*.
The numbers of the two opposite transitions differ by at most one.
Their paired factors are lambda squared. The initial and final
factors and the possible unmatched transition range over finitely
many positive values. This proves (9) in the singular case as well.

## One long actual segment contradicts the uniform rate

Choose any integer `S>=max(s+3,8)`. For each integer m>=1, set

\[
 n_j=9^j2^{S+3(m-j)}-5,\qquad 0\le j\le m.     \tag{10}
\]

These are the successive endpoints of m actual segments (1).
Every input has the stated guard and exceeds one; the endpoints
share residue `-5 mod 2^s`. Their ratio tends to infinity with m,
since it is asymptotic to `(9/8)^m`. Thus
`ell(n_m)-ell(n_0)` tends to infinity. Both lengths tend to infinity.
Because lambda>1, (9) makes H dominate the length baseline at
these inputs for all sufficiently large m. It also gives

\[
 \frac{H(n_m)}{H(n_0)}
 \ge\frac cC\lambda^{\ell(n_m)-\ell(n_0)}
 \longrightarrow\infty.
\]

Consequently `R(n_m)>R(n_0)` eventually. Weak decrease on every
guarded step of this one finite positive segment gives the opposite
inequality. This contradiction proves the statement. It supplies
neither a divergent positive orbit nor an exclusion of such orbits.
