---
name: research/g0_cycles/full_u_weighted_selection/source_conditioning
desc: "Why coprime conductors and negative marginal target lifts do not refute joint-source construction; exact small-box and shorter-period controls."
tags: []
sources: []
created: 2026-10-28T21:10:00Z
updated: 2026-10-28T21:10:00Z
---

# research/g0_cycles/full_u_weighted_selection/source_conditioning

***

The [main sketch](_index.md) requires the complete ordinary S and full-U
conditions on the same word. The identity $\gcd(D,M)=1$ separates
divisibility of arbitrary integers modulo D and M. It does not give
independence on the restricted set of word numerators, and does not make
the legal target box independent of either source condition.

For example, among the 6184 primitive changing-height rotation classes
with half totals $(6,10)$, precisely two have full U, or equivalently
$1753\mid\rho(e)$. Neither has S admission modulo 5 or 59, whereas
1288 and 103 classes respectively have those S admissions. These exact
counts refute the asserted independence on this finite word set. They are
not an ordinary-unit source census establishing the main target. In the
half cells $(8,14)$ and $(8,15)$, even the minimum bound excludes an
ordinary nonfixed source: $10^{16}<2^{28}3^{16}$ implies $m<3$.
Marginal statistics in those cells therefore omit a required hypothesis.

For a positive half word v, put $V_i=\sum_{j<i}v_j$ and
$A_i=\sum_{j<i}\alpha_j$. It supplies a legal boxed profile precisely
when the integer interval

$$
\max_i(A_i-V_i)\le q_0\le\min_i(A_i+H_i-V_i)
$$

is nonempty. Then $q_i=q_0+V_i-A_i$ and
$N(q)=2^{q_0}\rho(v)$. Divisibility by an odd divisor of D is
independent of the common shift, but the permissible interval depends on
the source. This is an exact way to decide finite boxes; it is not a
residue-distribution theorem.

The [monotone-chain lemma](target_admission.md) gives
$\#\mathcal Q\ge1+\sum H_i$, and full U forces
$\#\mathcal Q\ge4$. In the complete $(6,10)$ cell the boxes of size
at most three have 25 S-admitted classes modulo 5, of which 11 have a
target, and 87 non-S-admitted classes, of which 51 have a target. None
has full U. This negative marginal lift cannot test a construction using
the complete joint source.

## Exact endpoint effects from shorter periods

Of all 126 positive six-letter words with total ten, exactly six have
$59\mid\rho(v)$. They are precisely the doubles of the six positive
three-letter words with total five. This is a complete finite
classification, checked directly by the evidence.

Suppose the S conductor is satisfied modulo 59 and the endpoint $q=0$
is admitted. Then $q=H$ is also admitted because their numerators sum
to $DS_0$. The two endpoint words
$\alpha$ and $\beta_i=\alpha_i+H_{i+1}-H_i$ therefore both have
period three. Their difference makes $H_{i+3}-H_i$ constant in i;
six-periodicity makes this constant zero. Conversely, period three of
both alpha and H makes both endpoints repeated words and admits them
modulo 59. Exactly 18 of the 103 S-admitted source classes have this
structure. Thus the endpoint effect has an exact period explanation.

The corresponding complete finite classifications are:

| Half cell | Tested modulus | Admitted half words | Precisely the words of period dividing |
| --- | --- | --- | --- |
| $(6,10)$ | 59 | 6 | 3 |
| $(8,14)$ | 209 | 20 | 4 |
| $(9,15)$ | 2617 | 6 | 3 |

Their forward explanation is general. Repeating a word of length d and
total b exactly k times multiplies its closed numerator by

$$
\frac{2^{kb}-3^{kd}}{2^b-3^d}.
$$

A divisor of this cofactor automatically admits the repeated word modulo
that divisor. The converse classifications in the table are finite facts,
not a universal period theorem. Primewise target occupancy can measure
shorter rational period structure without supplying a unit target modulo
the full D.

No negative average, stratification or count deficit proves that a
pointwise supplier is impossible. No positive stratum proves a supplier
either. The missing implication is a legal zero-residue choice from the
complete same-source arithmetic. That implication remains open after
these exact corrections. The local [evidence](evidence/_index.md)
reconstructs every finite fact used here and the retained chain control;
all statements have author standing.
