---
name: research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/convolutions
desc: "Joint source projection removes a coefficient obstruction at seven; a phase-label swap removes an invariant modular obstruction at 79, with literal rank checked separately."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T18:56:55Z
---

# research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/convolutions

Use the notation of
[[theory/g0_cycles/L2542_joint_source_projection_transport/_index|the joint projection theorem]].
A target word is a complete literal return before it is used in the
convolution search. This makes the remaining selection gap visible:
choosing a useful rational target does not supply one at an ordinary source.

The compact input `evidence/assets/convolutions.json` contains only
complete source and target words, integer carries, native map parameters
and asserted denominator scopes. The checker reconstructs every beta
by exact polynomial inversion. It then checks positivity, all convolution
rows, all literal valuations, every affine incidence and closed state,
the combined denominator test and original rank. The accepted certificates
have full positive support.

| Source G | Original primitive period | Target primitive period | Support | Carry span | gcd(beta denominator,D) | gcd(joint denominator,D) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2435041 | 58 | 29 | 58 | 1534 | 1 | 1 |
| 497, repaired labels | 102 | 17 | 102 | 1188 | 1 | 1 |
| 91 | 174 | 29 | 174 | 778 | 7 | 1 |
| native 5x+1, 115 | 3 | 3 | 3 | 45 | 1 | 1 |
| 497, obstructed labels | 102 | 17 | 102 | 1188 | 79 | 79 |
| 2435041, paired target | 58 | 58 | 58 | 2772 | 1 | 1 |

The period-29 word is
$v_i=\lfloor46(i+1)/29\rfloor-\lfloor46i/29\rfloor$.
Its conductor is 1738366812781 and its maximum is
$957367052583053/1738366812781$.
The period-17 target is the coprime word displayed in the
[[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/divisor_filters|cross-cell example]],
with conductor five and maximum $2773/5$.
These target words are repeated only to give their same-count
presentations; the source is never repeated for rank comparison.
The period-17 target has larger maximum than its primitive-102 source,
but its rank decreases because $17<102$.

For the same-period 58 target the exact maximum falls from
$141125919668033649868247/q$ to $138549327001798559366615/q$,
where $q=99230961571191723127$. The native 5x+1 example is the
legitimate ordinary descent from 115, maximum 83, to 133, maximum 43.

## Arithmetic after combining source rows

For G=91 the individual beta denominator has a factor seven, but
both alpha and gamma of L2542 have reduced denominators coprime to
the entire D. Every propagated state does too. Thus the combined
source equations cancel the apparent obstruction and the target has
primitive period 29 instead of 174. This disproves necessity of the
individual-coefficient test for this joint projection criterion.
It does not establish automatic integrality of a positive convolution.

The unrepaired G=497 row is the countertest: alpha is integral at D,
but gamma retains 79. To locate the obstruction define

$$
F_w(T)=\sum_j2^{S(j)}T^j,\qquad
B_c(T)=\sum_j3^{c_j}2^{H(j-c_j)}T^j.
$$

Modulo 79, both 8 and 26 satisfy $T^{102}=2^{-162}$ and
$F_w(T)=0$, while the obstructed target has
$B_c(8)=1,B_c(26)=0$. A 79-integral convolution solution would
therefore imply $0=1$ at 8. Adding 102 to any carry multiplies its
row by $3^{102}/2^{162}=1\pmod{79}$, so whole-lap changes to the
carries cannot yield coefficientwise 79-integrality for this permutation.

Swapping target labels at source rows 11 and 13 makes both evaluations
zero. A nearby whole-lap lift then gives the retained strictly positive
certificate with all coefficient denominators coprime to D. The full
replay verifies that these two labels are exactly the permutation change.
The obstruction is to coefficientwise 79-integrality, not to the already
closed rational target or every combined source projection. The
[[theory/g0_cycles/L2544_finite_lap_projection_repair/_index|finite-support projection repair]]
instead splits a coefficient across one source lap, leaves these labels
and windows fixed, and makes the joint projection dyadic. Its individual
coefficients retain determinant primes. A uniform target selector is
still unproved.

## Height guards and literal rounding

If r_i is the decreasing rank of the actual source phase, an ordinary
primitive source satisfies $x_i+2r_i\le M$. Hence the inequalities

$$
\sum_t\beta_t2^{S(j-t)}
\bigl(x_{j-t}+2r_{j-t}-y_{\sigma(j)}+2\bigr)>0          \tag{1}
$$

are sufficient, after integrality, for $y_{\sigma(j)}<M+2$.
Odd integer spacing yields $y\le M$. A changed closed deterministic
cycle cannot share M with the source, giving strict height descent.
This is an optional sufficient guard, not a necessary rank test.

Let M now denote the dyadically scaled convolution matrix, L the
matrix of (1), theta a strictly positive exact coefficient ray and
$z=M\theta$. Put

$$
e=|M^{-1}|z,\qquad
\tau=\min\left\{\frac{\theta_i}{e_i},
\frac{(L\theta)_j}{(|L|e)_j}\right\},
$$

omitting zero denominators. Relative row error less than tau preserves
both positivity conditions, since
$|\Delta\theta|\le\epsilon e$ and
$|L\Delta\theta|\le\epsilon|L|e$. This proves no uniform lower
bound on tau and does not replace the arithmetic check.

The exact retained dyadic rays have the following first-rounding results.
The decimal thresholds are displays of checked rational values.

| G | Period | tau, approximately | Negative rounded coefficients | Distinct common-scale states |
| --- | ---: | ---: | ---: | ---: |
| 91 | 174 | 3.07e-11 | 86 | 154 |
| 497 | 102 | 6.67e-9 | 55 | 86 |
| 2435041 | 58 | 4.32e-10 | 29 | 58 |

Each complete common-scale sweep has zero nonnegative vectors.
This excludes those three rays and their one-lap rounding families,
not other rays or phase permutations. In the native 115-to133 example,
all three scale states give positive full-D coefficients, but only two
satisfy (1). All represent the same actual height descent. Thus even
an ordinary source refutes treating the optional guard as necessary.

The useful repairs are the actual primitive rank, modular phase-label
selection and arithmetic on the combined source functional. The
hardest remaining link is a compatible nonempty selection on a least
ordinary unit-forcing source. The rational certificates, continuous
cone interiors and modular modes do not prove that statement.
