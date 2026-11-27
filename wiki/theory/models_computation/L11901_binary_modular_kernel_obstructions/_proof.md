---
name: theory/models_computation/L11901_binary_modular_kernel_obstructions/_proof
desc: "Weighted Boolean closure, cyclic autocorrelation and a strict-dual dilation certificate for joint binary restart obstructions."
tags: []
sources: []
created: 2026-10-30T04:59:36Z
updated: 2026-10-30T04:59:36Z
---

# theory/models_computation/L11901_binary_modular_kernel_obstructions/_proof

The argument proves the statement of
[[theory/models_computation/L11901_binary_modular_kernel_obstructions/_index|L11901, the symbolic obstruction]].
All arithmetic is over ordinary integers unless a modulus is displayed.

Let T be a linear binary shift-register transition on d bits whose orbit
from a nonzero state visits every nonzero state. Its output is the first
bit. Write e_t for any phase of that output, of period p=2^d-1, and
delta_t=e_(t+1)-e_t. A filter c has n coefficients and is identified with
c(x)=sum_(j=0)^(n-1)c_j x^j. Put Q_(i,j)=delta_(i+j) for m rows.

For a nonzero integer sublattice L of ker_Z Q, choose an integer basis
c^(1),...,c^(q) and put Phi_t=(c^(a)(E)delta_t)_a. A joint restart is a
binary continuation having Phi_m=...=Phi_(t-1)=0 and
Phi_t in 8Z^q minus {0}. This property does not depend on the chosen basis.
The continuation used below is the original periodic register word.

## Modular closure at polynomial dimension

For each nonempty subset S of the d coordinates, use the Boolean function

$$
v_S(x)=2^{|S|-1}\prod_{i\in S}x_i.
$$

Fix h>=1 and retain |S|<=min(3h,d), giving D_h functions. Each output
coordinate of T is a parity of input coordinates. On binary inputs,

$$
\bigoplus_{i\in I}x_i
=\sum_{\varnothing\ne J\subseteq I}(-2)^{|J|-1}
  \prod_{j\in J}x_j.
$$

In expanding v_S(Tx), a monomial with union U has coefficient divisible
by 2^(|U|-1): a product of selected parity monomials contributes a power
2^(sum |J|-1), and sum |J|>=|U|. Terms with |U|>3h vanish modulo8^h.
The retained terms are therefore integer linear combinations of the
retained v_U. There is an integer D_h-square matrix M with
v(Tx)=Mv(x) modulo8^h. No independence of the v_U as functions is needed.

Cayley-Hamilton for M gives a monic forward recurrence of order D_h for
each coordinate sequence, hence for e, delta, and every c(E)delta,
modulo8^h. If c is in ker_Z Q and m>=D_h, its first D_h pairings vanish
exactly, so all its pairings vanish modulo8^h. This proves the modular
assertion for every integer vector in the kernel, not only a chosen basis.

## No nonzero short rational annihilator

Set s_t=1-2e_t. For a nonzero shift a modulo p, the linear form producing
e_(t+a) differs from that producing e_t. Otherwise the output word would
have period a: its successive d-bit output windows are the register states,
so its least period is p. The sum of a nontrivial binary character over all
nonzero states is -1. Thus

$$
\sum_{t=0}^{p-1}s_t s_{t+a}=
\begin{cases}p,&a=0\pmod p,\\-1,&a\ne0\pmod p.\end{cases}
$$

The Gram matrix of the p cyclic translates of s is (p+1)I-J. Its
eigenvalues are 1 and p+1, so these translates are linearly independent
over the rationals. If c(E)delta vanishes identically, then b=(x-1)c
satisfies b(E)e=0 and b(1)=0, hence b(E)s=0. Since deg b<=n<p, its
coefficients occupy distinct cyclic positions. Independence forces b=0
and then c=0. Thus every nonzero kernel vector restarts somewhere.

The coefficients of b sum to zero. For a binary word,
|b(E)e_t|<=||b||_1/2=:M(c). A nonzero pairing divisible by8^h has absolute
value at least8^h, proving M(c)>=8^h.

For a nonzero lattice, choose the first t>=m with Phi_t nonzero. Its
coordinates are all divisible by8^h; preceding Phi's vanish. This is a
reachable joint restart, even for a selected proper sublattice. For the
integer-state update 8X_(t+1)=9X_t+Phi_t starting at zero, the first h
updates beginning with this restart remain integral: after j<=h updates
the state remains divisible by8^(h-j).

For any fixed A>1 and h=1, D_1 is polynomial in d while p is exponential.
Taking m=D_1 and n=ceil(A m)<p for large d gives arbitrarily large
counterexamples to universal one-restart absorption. At A=2 one can also
take d=6h+1, m=2^(6h)-1 and n=2m=p-1, since D_h(d)=m. Thus no fixed
post-restart horizon repairs that universal word-only assertion.

## A strict dual to the nonnegative alternative

Use d=12 with
T(x_0,...,x_11)=(x_1,...,x_11,x_0 xor x_1 xor x_4 xor x_6), starting
at (1,0,...,0). The exact checker visits all4095 nonzero states and returns
to this state. Start the output at phase3480, and take m=298,n=596.
Here D_1(12)=12+66+220=298 and n<p.

The asset `register_certificate.json` in the linked evidence owner contains
the 894-bit word and a 298-coordinate integer vector y. Direct integer
matrix multiplication verifies

$$
\min_j (y^TQ)_j=7,\qquad
\max_j (y^TQ)_j=3066,\qquad \|y\|_\infty=17564.
$$

If c>=0, c!=0 and Qc=0, then y^TQc>0, a contradiction. There is no
nonzero nonnegative real kernel vector, irrespective of height. Meanwhile
the modular theorem gives a joint restart for every nonzero sublattice.
The two alternatives therefore fail simultaneously on this exact word.
The witness is a finite integer inequality; a numerical optimization
algorithm is not a premise of the proof.

## Dilation preserves both failures

For an integer L>=1, let e'_t=e_floor(t/L), periodically continued. First
take m'=Lm and n'=Ln. If i=La+b and j=Lu+v, with 0<=b,v<L, then

$$
Q'_{La+b,Lu+v}=
\begin{cases}Q_{a,u},&b+v=L-1,\\0,&b+v\ne L-1.\end{cases}
$$

Permuting rows and columns gives L diagonal copies of Q. In particular,
ker_Z Q' is the direct sum of the corresponding copies of ker_Z Q. The
dual y'_(La+b)=y_a is strictly positive against every column of Q'.

At any later time t=La+b, the pairing with a filter c' reads exactly the
base pairing with the coefficient subsequence c'_(Lu+L-1-b). Each such
subsequence is in the base kernel, so all later pairings are divisible by8.
A nonzero c' has a nonzero subsequence; that subsequence cannot annihilate
the entire base delta word, so c' also restarts. The same first-nonzero
argument applies to every nonzero sublattice.

For a fixed 1<A<=2, truncate Q' to n'=floor(A m') columns. The strict dual
persists. Each residue subsequence of a kernel vector, padded by zero to
596 coefficients, still belongs to the base kernel, so the modulo-eight
and non-annihilation arguments persist. For all sufficiently large L,
n'>m', ensuring a nonzero kernel. This supplies arbitrarily large
counterexamples at every stated aspect ratio. It does not address A>2.

## Scope and verification record

The proof is author-recorded. The evidence checks the exact finite dual,
all states in the weighted Boolean actions at d7,h1; d8,h1; d9,h2; and
d12,h1, and the matrix identity at L2 and L3. The parameterized dilation
and modular statements follow from the displayed identities.

There is no infinite ordinary-integer source in this construction. Each
finite binary word has a cylinder of ordinary realizers, but these may
vary with L. Neither a cofinal statement on one fixed infinite word nor a
source-qualified affordability theorem has been contradicted. In
particular, the complete-family branch of L11900 is not the absorption
branch refuted here. The exact same-source charges are retained in
[[theory/models_computation/L11902_register_source_charges/_index|L11902, which repairs the symbolic obstruction on explicit native families]].
