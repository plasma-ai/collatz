---
name: theory/models_computation/ordered_phase_cover/L11003_sparse_endpoint_exclusion/_proof
desc: "Proof with full original conductor, exact hypotheses and control scope."
tags: []
sources: []
created: 2026-10-29T01:37:55Z
updated: 2026-10-29T01:37:55Z
---

# theory/models_computation/ordered_phase_cover/L11003_sparse_endpoint_exclusion/_proof

***

## Exact endpoint representative

Use [[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|L10996]] for the complete word, whose native letters are in
{1,2,3}, and its original cyclic numerators C_i. Write the maximal
intervals of J as [l_i,d_i), with d_i<l_(i+1). In the full modulus D,
choose the unit Y with Y^r=1/2 and Y^A=1/3. The Abel multiplier Y-1 is
a unit, and the weighted identity gives

\[
F_J=1+\sum_{i=1}^m(Y^{d_i}-Y^{l_i}),
\qquad \gcd(D,F_J(Y))=\gcd(D,C_0).
\]

The n=2m+1 endpoint residues are distinct. Move them to times
j(q)=A^(-1)q mod r, choose a largest cyclic gap G, and begin at the
next occupied time s. Put ell=r-G; thus G>=ceil(r/n). For the unique
lifts j_ext in [s,s+ell], with signed coefficients epsilon_q in {-1,1},
set

\[
N=\sum_q\epsilon_q 3^{\ell-(j_{ext}-s)}
 2^{\lfloor j_{ext}A/r\rfloor-\lfloor sA/r\rfloor}.
\]

All exponents are nonnegative. Modulo D this is F_J(Y) times a unit,
so gcd(D,N)=gcd(D,C_0). The unique last term is a signed power of two;
all other terms are divisible by three. Therefore N is nonzero modulo
three. With delta=A-r log_2(3)>0, the floor difference bound gives

\[
0<|N|<2n\,3^{r-G}2^\delta.
\]

This argument uses the entire original conductor, including every prime
power. It does not create a new phase vector.

## Qualified infinite bound

[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] gives delta>1/(360r^(133/10)). Its published input is Rhin,
*Approximants de Pade et mesures effectives d'irrationalite* (1987),
unnumbered Proposition, display (7), p. 160,
[DOI](https://doi.org/10.1007/978-1-4757-4267-1_11).
The [[../library/rhin_1987_pade_effective_measures/proposition|source
statement]] is claims checked, proof not verified. The underlying analytic
proof is not reproduced here; no asymptotic exponent without an effective
threshold is substituted.

For u>0, 1-exp(-u)>u/(1+u). Together with ln(2)>69/100 this yields
1-2^(-delta)>1/(523r^(133/10)), as the exact comparison
69+36000<523*69 confirms. Hence

\[
D>\frac{3^r2^\delta}{523r^{133/10}},\qquad
\frac{|N|}{D}<\frac{1046n r^{133/10}}{3^G}.
\]

The stated criterion makes 0<|N|<D and excludes D|C_0.

## All two-run sets

For m=2, use G>=ceil(r/5). The criterion holds for r>=402 because

\[
3^{4020}>5230^{50}402^{665},\qquad
403^{665}<3^{10}402^{665}.
\]

The second inequality and the decreasing ratio (r+1)/r prove the needed
monotonicity of 3^(10r)/r^665. For r<402 the exact comparison

\[
10\,3^{r-\lceil r/5\rceil}2^A\le(2^A-3^r)3^r
\]

settles 20355 eligible cells with A-r>=4. The remaining cells are
(5,9), (6,11), (7,12), (7,13), (8,13), (8,15), (9,16),
(9,17), (10,17), (10,19), (11,18), (13,21), (17,27).
The exact replay enumerates all 647 choices l<d<e<f in {1,...,A-r},
reconstructs every native C_i, checks the compression gcd identity and
finds gcd(D,C_0)<D in every case. The largest gcd is 71.
These are all two-run sets, not a sample.

## Scope and controls

The source-specific criterion allows m to vary; it imposes no universal
bound on m. Positive 3x+1 enters the weighted +1 input, D>0 and the
2-versus-3 bound. The native 3x-1 and 5x+1 controls lie outside this
positive-source exclusion. Their complete equations are replayed with
their actual multipliers and offsets. No ordinary arbitrary-height
exclusion or smaller unit cycle follows.
