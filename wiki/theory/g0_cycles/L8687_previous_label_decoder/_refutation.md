---
name: theory/g0_cycles/L8687_previous_label_decoder/_refutation
desc: "One increasing localized chart per preceding padding label cannot cover all 25 fixed-odd-length transitions."
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:30:00Z
---

# theory/g0_cycles/L8687_previous_label_decoder/_refutation

Put $P_a(X)=[3^{a+4}(X+1)+2^{a+1}]/2^{a+8}$ and
$T_e(x)=(3x+1)/2^e$, with all words read in temporal order.
The following complete finite reduction refutes the stated existence claim.
It fixes the odd length of each target block but places no artificial bound
on its exponent sum or on the charts' coefficients.

At state 3, the closed loops $(3)$ and $(2,3)$ must be conjugated by $h_3$
to literal words of lengths 7 and 13. Since the start and end charts agree,
their slopes force sums 11 and 21. If their source map numerators are
$C_1,C_2$, put $D_i=2^{B_i}-3^{l_i}$. Their target numerators $c_1,c_2$
range over all positive compositions of these length/sum pairs.
They solve

$$\lambda C_i+\mu D_i=c_i,\qquad
\Delta=C_2D_1-C_1D_2\ne0,$$

$$\lambda=(c_2D_1-c_1D_2)/\Delta,\quad
\mu=(c_1C_2-c_2C_1)/\Delta.$$

Hashing $c_2D_1$ modulo $\operatorname{core}_6(\Delta)$ only removes
pairs that cannot have localized $\lambda$; both coefficients are checked
exactly afterwards. Keep $\lambda>0$ and $5\lambda+\mu>0$.
There are exactly 579620 candidates.

For each candidate, the closed padding word $(a,3)$ must have a literal
target. Its numerator determines at most one positive word: subtract
$3^{l-1}$, take the exact binary valuation of the residual as the first
letter, divide, and recurse; the last numerator is one and the unused
exponent is positive. Cut that unique word after the prescribed $a+4$
odd steps. This forces $h_a=T_{\rm prefix}h_3P_a^{-1}$.
Testing $a=0,1,4$ and positivity leaves 669, 80 and 5 candidates;
$a=2$ was already imposed and determines the remaining chart.

Finally test every ordered transition of each of these five chart tuples.
Its slope forces $\lambda_a/\lambda_p=2^n$ and target sum $a+8-n$;
if the ratio is not a power of two it fails. The constant coefficient
then fixes the numerator, and the same exact decoder is necessary and
sufficient. The five tuples have missing-edge counts $2,2,8,4,6$.
The two best miss exactly $(0,4),(1,4)$. None covers all 25 transitions.

The [[research/g0_cycles/shared_integer_values/closed_padding_folds/evidence/_index|complete executable classification]]
reconstructs both finite numerator sets, all candidate charts, all forced
cuts, and every transition. No cached successful search or cutoff is a premise.
The result is computational and author-recorded, not independently reviewed.

Longer memory, grouped returns, variable target odd lengths, and identities
conditioned on ordinary integer closure lie outside the refuted statement.
In particular [[theory/g0_cycles/L8686_grouped_padding_fold/_index|grouping the two forbidden pairs repairs an infinite language]].
No obstruction to every finite-state shared-value construction follows.
