---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/binary_relations
title: Binary block relations and their source-zero exceptions
desc: Half-degree relations give explicit high-precision integer forms; a pole counterexample separates finite binary data from sign control, while the square-band family already has a boundary nonvanishing proof.
tags: []
sources: []
created: 2026-10-28T13:51:21Z
updated: 2026-10-28T13:51:21Z
---

# Binary block relations and their source-zero exceptions

***

This is a conditional form construction and a comparison with
[[theory/g2_divergence/L4700_square_band_seed_irrationality/_index|L4700's existing arbitrary-swap proof]].
It is not a new exclusion of that family. The general variable-block
construction and exact source-zero module are already given in
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/variable_forms|variable forms]].
The calculations here expose one local obstruction to a proposed
nonvanishing shortcut and preserve its exact arithmetic repair.

## Relations with the full precision retained

At fixed depth D=m+8 let the two stage words have data
`p x+c=q x'` and `p x+c+d=q x'`. The first uses middle order
(D+1,D+2); the second uses (D+2,D+1). Thus

$$p=3^{6D+8},\quad q=2^\ell,\quad
d=-2^{2D+2}3^{4D+6}. \tag{1}$$

For odd multiplier a and offset b, the same composition gives
`p=a^(6D+8)` and `d=-b 2^(2D+2) a^(4D+6)`. One can verify this by
composing the deep block

$$F_h(X)=\frac{a^hX}{2^{h+1}}+
\frac{b(a^h-2^h)}{(a-2)2^{h+1}}$$

in the two middle orders and then applying the common suffix.

Let R=2m+1, k=m+1 and let epsilon_0,...,epsilon_(R-1) be the choices.
Form the m by (m+2) binary matrix `E_(j,i)=epsilon_(j+i)` for
`0<=j<R-k`, `0<=i<=k`. Cramer minors of an independent submatrix give
integer vectors f spanning its **rational** nullspace, with

$$\sum_{i=0}^k f_i\epsilon_{j+i}=0. \tag{2}$$

No claim that these vectors form a saturated integer-lattice basis is
needed. At rank r<=m, Hadamard's bound on the binary minors gives

$$\max_i|f_i|\le\max(1,m^{m/2}),\qquad
\sum_i|f_i|\le L_m=(m+2)\max(1,m^{m/2}). \tag{3}$$

For an actual integer history of these stages, put `v_j=(p-q)x_j+c`.
Then `qv_(j+1)=pv_j+(p-q)d epsilon_j`. Equation (2) makes
`w_j=sum_i f_i v_(j+i)` satisfy `qw_(j+1)=pw_j` for R-k steps.
All w_j are integers, and p,q are coprime, so `q^(R-k)` divides w_0.
Writing `q^i x_i=p^i x_0+C_i` gives

$$
\begin{aligned}
A_f&=(p-q)\sum_{i=0}^k f_i p^i q^{k-i},\\
B_f&=\sum_{i=0}^k f_i\bigl((p-q)C_i+cq^i\bigr)q^{k-i},\\
A_fx_0+B_f&=q^k w_0\in q^R\mathbb Z. \tag{4}
\end{aligned}
$$

At original prefix `2^t x_0=3^O n+B_0`, the pulled-back form is
`A_f3^O n+A_fB_0+2^tB_f`, divisible by `2^(t+R ell)`. The source n
is fixed. Alternatively one can retain it through
`x_0<=Lambda(n)P_t`, where finiteness follows here directly from the
prescribed expanding stages. Neither route discards the prefix price.

## Height and the precise conditional conclusion

For the positive ternary stages, `0<c+d<c`, `c/p<=o/3`, where
o=6D+8, and `0<=C_i/p^i<=c/(p-q)`. Applying these bounds termwise in
(4) gives the raw height

$$H_f=|A_f|+|B_f|\le(1+2o/3)L_m p^{m+2}. \tag{5}$$

If a form is nonzero at positive integer x_0, (4) yields
`q^R<=x_0 H_f`. With `log_2(p/q)<7` and `ell>=9m+78`, this implies

$$\log_2x_0-7m^2>
2m^2+62m-92-\log_2\bigl((1+2o/3)L_m\bigr)
\longrightarrow+\infty. \tag{6}$$

The length bound follows from `log_2 3>3/2` and `ell>3o/2-7`.
If one ordinary source realized the whole square-band schedule, its
state at the mth band would be at most `Lambda(n)2^(7m^2)`.
Consequently it would eventually be a common positive-integer root of
every form in this bank. This is a conditional reduction, not a proof
that every isolated choice word lacks such roots.

For a fixed word the exceptional case is exact linear algebra. Two
independent coefficient pairs have no common root. If all nonzero pairs
span one line, their common root must be a positive integer to obstruct
the integer bound. An identically zero bank is another exception.

The missing all-word assertion **without a preceding-stage condition**
is not required for L4700. That proof uses polynomially bounded
coefficients at degree about 3R/5, and the preceding depth D-1 stage
gives `v_3((p-q)x+B)=2` or `2D+2`. The resulting ternary separation
proves nonvanishing and already excludes every infinite choice sequence.
The Cramer bound (3), of size `exp(O(m log m))`, does not automatically
give that proof's coefficient valuation bound; its bank must not be
silently substituted for L4700's smaller vector.

## A false sign shortcut and one arithmetic repair

The seven binary digits `0100111` satisfy f=(1,0,1,-1) over the four
available shifts. The corresponding rational continuation is

$$F(z)=\frac{z(1-z)}{1-z-z^3}.$$

Its next coefficient is 2. Its denominator changes sign between 17/25
and 69/100, inside (0,3/4), where its numerator is positive. Thus a
finite binary prefix does not ensure bounded real continuation or the
sign needed for a positive-source selector.

An abstract affine example makes the integer exception explicit. For
`p=3,q=2,c=3,d=-2`, the same digits give the ordinary positive history
`1,3,5,9,15,23,35,53`. Every form in the bank (4) vanishes at source 1.
This is not a shortcut orbit or the actual square-band deposits; it
refutes only an argument using the unrestricted two-digit recurrence.

For the actual stage parameters put `K=p^3-p^2q-q^3`. This recurrence
would give the possible common root

$$x=-\frac{c}{p-q}-\frac{dq(p-q)}{K}. \tag{7}$$

If x were integral, K would divide `dq(p-q)^2`. But K is coprime to q,
p-q and a; (1) makes it coprime to that entire numerator. Hence K would
equal 1 or -1. For a=3 or 5 and even o=6D+8,

$$v_2(p^3-1)=2+v_2(o),\qquad v_2(p^3+1)=1,$$

both smaller than ell for D>=8. Either unit equality would require q
to divide one of these two numbers, a contradiction. This excludes
the displayed cubic root for both ternary signs and for multiplier five.
It does not classify arbitrary recurrence polynomials, and no such
classification is needed to reprove the already excluded grammar.

## Finite tests and their limit

The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/evidence/_index|exact evidence]]
exhausts all 10,920 choice words for m=1,...,6, checks 52 declared larger
samples through m=64, and tests 24 signed/quinary samples. It verifies
relations, full binary divisibility, the squared integer versions of
(3) and (5), full gcd removal and the positive-integer root criterion.
The exhaustive domains have no common positive-integer exception; this
does not prove the all-length local assertion.

A separate split enumeration minimizes

$$r_m(\epsilon)=-\sum_{i<R}(c+\epsilon_i d)q^i p^{-i-1}\pmod{q^R}$$

over all choice words at m=1,2,3,4,6,8,12. The largest domain contains
33,554,432 words. Each selected positive minimum is replayed through the
prescribed stages and then to 1. At m=12 its base-two logarithm is about
4900.469, compared with the prefix bound 7m^2=1008. These different
finite sources do not establish one infinite source or an all-length
minimum estimate. Such an estimate is another unnecessary sufficient
condition for the existing grammar exclusion.

Signed cycles survive because their own closure form is zero. On the
five-map these same words incur the full original prefix price, not
the ternary bound 7m^2. At m=8 and 12 the tested quinary patterns have
negative surplus after that price. No general quinary exclusion follows.
The relevant open target remains the actual-source supplier in the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/source_supply|complete H2 sketch]].
