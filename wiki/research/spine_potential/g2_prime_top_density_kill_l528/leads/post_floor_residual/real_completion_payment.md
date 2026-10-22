---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/real_completion_payment
desc: |
  A nonlocal payment attempt using the real affine completion of
  one fixed positive orbit. Exact rounding forces an integer defect
  in every sufficiently late fixed-horizon certificate, but its
  available logarithmic charge is summable. A quadratic H2 word
  rejects bounded-error storage; the full payment remains open.
tags: []
sources: []
created: 2026-10-21T10:08:55Z
updated: 2026-10-21T10:08:55Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/real_completion_payment

This is an unsuccessful attempt at the whole
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|PF-H2-minus
exclusion]], recorded at author standing. The construction keeps one fixed
positive integer and its full future. It supplies a rounding event in
each sufficiently late selected certificate, but no positive payment
per certificate. All identities and controls below are author-recorded;
none is an independent verification or a failure-mode resolution.

## Real completion on the actual orbit

Suppose `x_t=T^t(n)` satisfies Div and the odd reciprocal condition `(F)`.
Put `w_t=x_t mod 2`, `O_t=sum_(j<t) w_j`, and `A_t=3^(O_t)/2^t`.
Induction in the actual recurrence gives

\[
 \frac{x_t}{A_t}
 =n+\sum_{j<t}\frac{w_j}{3A_j}
 =n\prod_{\substack{j<t\\w_j=1}}
                   \left(1+\frac1{3x_j}\right).
\]

The product is at most `exp((1/3) sum_(odd j)1/x_j)` times `n`.
Hence it has a finite limit `L>0`, and

\[
 e_t=A_t\sum_{j\geq t}\frac{w_j}{3A_j},\qquad
 x_t+e_t=L A_t,\qquad e_t/x_t\longrightarrow0.                 \tag{1}
\]

This is the elementary renormalization behind
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325(c)]],
rederived here. The real number `L` is not identified with a 2-adic seed.
The [[research/spine_potential/g2_prime_top_density_kill_l528/routes/lopez_stoll_criticality_import/_index|real/2-adic
completion fence]] remains in force.

The positive remainder obeys

\[
 2e_{t+1}=3^{w_t}e_t-w_t.                                    \tag{2}
\]

There are infinitely many future odd symbols. If their offsets from `t`
are `k_0<k_1<...`, then
`e_t=sum_j 2^(k_j)/3^(j+1)>=sum_j 2^j/3^(j+1)=1`.
Equation (2) uses the original parity word; it does not assert that
`e_t` has that parity or is an integer twin orbit.

## Exact integer rounding and a forced event

Write `q_t=floor(e_t)`, `eta_t=e_t-q_t`, and

\[
 z_t=x_t+q_t=\lfloor L A_t\rfloor,\qquad
 c_t=2q_{t+1}-3^{w_t}q_t+w_t.
\]

Thus `z_t` is a positive integer and

\[
 2z_{t+1}=3^{w_t}z_t+c_t,\qquad
 c_t=3^{w_t}\eta_t-2\eta_{t+1}\in\{-1,0,1,2\}.               \tag{3}
\]

The complete rounding table is:

| Source symbol | Parity of `q_t` | Range of `eta_t` | `c_t` |
| --- | --- | --- | --- |
| 0 | even | all | 0 |
| 0 | odd | all | -1 |
| 1 | odd | `[0,2/3)` | 0 |
| 1 | odd | `[2/3,1)` | 2 |
| 1 | even | `[0,1/3)` | -1 |
| 1 | even | `[1/3,1)` | 1 |

If all defects vanish on `[t,t+M)`, then
`2^M z_(t+M)=3^(O_(t+M)-O_t)z_t`. Oddness of the power of three
forces `2^M | z_t`, so

\[
 M\leq v_2(z_t)\leq\log_2 z_t.                               \tag{4}
\]

In particular the defects cannot eventually vanish. This conclusion
uses positive integer `z_t`, not a counting statement about formal words.

There is also a genuine certificate-level consequence. At a qualifying
site `k`, let `x_k+1=2^(d_k)h_k`, `d_k<=V`, with odd `h_k`, and use
the original fixed horizon from
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/carry_balance|carry
balance]]:

\[
 K(h)=\min\{j\geq1:2\,32^j>27^j h^3\}.
\]

For all sufficiently late such sites, (1) gives `z_k<2x_k`, while
Div gives `h_k>=2^(V+1)`. Since `32^4<2*27^4`,
`log_2(32/27)<1/4`, and

\[
 K(h_k)>12\log_2 h_k-4
       >\log_2 h_k+V+1>\log_2 z_k.
\]

By (4), every such fixed-`K` window contains a nonzero `c_t`.
Disjoint selected windows therefore supply distinct defect times.
No early dynamic-expiry convention is used. This is the event that
the attempted renewal account sought to price.

## The exact account has no fixed positive price

All ordinary-time reciprocals are summable under `(F)`. Between successive
odd values `u,u'`, the even values are `2u',...,2^(a-1)u'`, and their
reciprocals sum to less than `1/u'`. The finite initial even segment
adds only a finite term. Therefore (3) gives

\[
 \sum_t\frac{|c_t|}{z_t}\leq2\sum_t\frac1{x_t}<\infty.         \tag{5}
\]

The natural nonnegative potential `E_t=log(z_t/x_t)` tends to zero.
Its exact change is

\[
 E_{t+1}-E_t
 =\log\left(1+\frac{c_t}{3^{w_t}z_t}\right)
  -\log\left(1+\frac{w_t}{3^{w_t}x_t}\right).                 \tag{6}
\]

Both series on the right are absolutely summable on a sufficiently
late tail: use `|c_t|<=2`, `z_t>=x_t->infinity`, (5), and
`|log(1+u)|<=2|u|` for `|u|<=1/2`. Thus the attained integer event
does not supply a fixed debit in this account. Its nonzero magnitude
is at least one before normalization, but its available charge is
of order `1/z_t`, and its sign can change.

This is the precise missing step: prove a uniform positive payment per
selected certificate, with one finite initial reserve and all intervening
idle gaps included. Equations (3)--(6) do not prove it. Nor does their
failure refute all history-dependent payment laws or the orbit-only
renewal law on the carry-balance page.

## Why bounded rounding storage is not a word-level repair

The existing quadratic greedy word on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|the
FLOOR word law]] takes blocks `1^(d_j)0`, `d_j in {1,2}`, and has, at
anchor times `r_j`,

\[
 (j+2)^2/2<A_{r_j}<2(j+2)^2\qquad(j\geq74).
\]

Its exact band proof uses the first 74 depth-two blocks and then the
greedy comparison `A_(r_j)<(j+2)^2`. Every block has a depth-one pd
point, so this formal word has H2 at `V=1`, NT, and summable reciprocal
clock. It assigns no positive integer realizer.

For this word the contribution of a block to the normalized real tail is
`b(d_j)/A_(r_j)`, where
`b(d)=sum_(s<d)(2/3)^s/3=1-(2/3)^d` lies in `[1/3,5/9]`.
Consequently its remainder is

\[
 e_{r_j}=A_{r_j}\sum_{i\geq j}\frac{b(d_i)}{A_{r_i}},\qquad
 \frac{j+2}{12}\leq e_{r_j}
 \leq\frac{20(j+2)^2}{9(j+1)}\leq\frac{40(j+2)}9.             \tag{7}
\]

For the lower bound, compare the tail of `sum_(i>=j)1/(i+2)^2`
with its integral `1/(j+2)`; for the upper bound use `1/(j+1)`.
Equation (2) does not decrease `e>=1` during the odd run. Hence the
depth-one pd remainders, and their integer parts, also tend to infinity.
The full formal H2 condition, NT and summable clock therefore do not
give bounded rounding storage at cofinally many qualifying sites.
This rejects that proposed word-level supplier, not PF-H2-minus.

## Exact controls and post-mortem

For the periodic word `(1110)^infinity`, the real remainder cycle is
`19/11,23/11,29/11,38/11`. Its rounding defects are
`2,-1,1,-1`. Thus even a bounded remainder does not force defects of
one sign. For `(110)^infinity`, the remainder cycle is `5,7,10` and
all defects vanish. It is a positive minus-map cycle, corresponding
to the negative plus-map cycle `-5,-7,-10`; it is not a positive
plus-map orbit. A positive integer can match arbitrarily long finite
prefixes of that word only with the large divisibility reserve in
(4). These controls keep the sign and positive-integer hypotheses
visible rather than identifying the two maps.

The attempt first sought a bounded companion on the H2 subsequence.
The quadratic band disproves that word-level step. Retaining the
unbounded companion repairs the algebra and forces a nonzero integer
defect inside each late certificate, but the exact telescope prices
it by a summable quantity. The hardest link, a positive renewal
payment on the original integer, remains unchanged.

The rounding construction is not renewed by a larger finite census
or by treating defect count as paid mass. Reopening it requires an
actual-orbit argument that converts these events to fixed positive
debits with the same initialization, or a different integer operation
that gives a smaller original seed. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/rotated_prefix_join|rotated-prefix
attempt]] tests one such operation and states its separate limitation.
No viable supplier for the full renewal law is established by either
attempt. The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/evidence/_index|evidence]]
checks the exact finite identities, periodic controls and band bounds;
it does not test a hypothetical divergent orbit or certify the missing law.
