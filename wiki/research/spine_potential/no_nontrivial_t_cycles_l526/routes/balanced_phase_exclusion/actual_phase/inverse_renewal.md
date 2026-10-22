---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/inverse_renewal
desc: |
  Positive integer inverse branches give a critical Green potential
  and a finite ternary potential at every positive odd integer.
  Finite address corrections and a uniform gain from strict drift
  fail; the explicit exponent gap to the full-cycle consumer remains.
tags: []
sources: []
created: 2026-10-21T05:29:39Z
updated: 2026-10-21T05:29:39Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/inverse_renewal

***

This is an editable non-phase replacement for the supplier of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/coarse_bulk|coarse
kernel sketch]]. The real and ternary address identity there singles
out actual positive integer inverse trajectories. The construction
below retains their literal `+1` and every admissible exponent.
It proves a sign-sensitive growth bound and constructs a functional;
its exponent does not close the cycle consumer. The statements and
proofs are Plasma AI author work at tier 0.

## Exact operator and full-target consumer

Keep the probability parameter

\[
 p=(\log_2 3+1/(600000\ln2))^{-1},\quad b=1-p,
 \quad \sigma=-\log_2 b>1,
 \quad \alpha_*=1-\frac{h_2(p)}{p\log_2 3}.
\]

On positive odd integers let

\[
 R_a(n)=\frac{2^a n-1}{3},\qquad
 (P_pf)(n)=\sum_{\substack{a\ge1\\3\mid2^a n-1}}
                 3p b^{a-1}f(R_a(n)),\qquad f_m=P_p^m1.       \tag{38}
\]

Every retained `R_a(n)` is a positive odd integer and satisfies
`v_2(3R_a(n)+1)=a`. Thus this uses actual inverse branches,
with cofactor one. It is not an inverse of a formal map after
dropping its parity test.

One inverse path with `m` odd steps and total exponent `A` has
weight `3^m p^m b^(A-m)`. The operator sums over all lengths.
For fixed `(A,m)`, the Bernoulli factor is constant on words of
that length and weight; only after conditioning is the word law
uniform. No independence assertion about the balanced half-words
follows from (38). In particular, no implication from the estimate
below to a uniform bound for the full kernel `G_q(A,K)` is proved.

A sufficient replacement for the full L526 conclusion would be

\[
 f_m(n)\le C(n)3^{\epsilon m}\quad(m\ge0),\qquad
 C(n)<\infty\text{ for every positive odd }n,
 \quad 0\le\epsilon<\alpha_*.                              \tag{39}
\]

Here the exponent is common to all roots; its constant may depend
on the root. To see the consumer, take an odd point on a hypothetical
nontrivial cycle of shape `(A_0,K_0)`. The finite entry check in the
coarse sketch gives `kappa=K_0/A_0>=p`. Each repetition is one
admissible inverse path in `f_(rK_0)(n)`, with weight

\[
 3^{rK_0e(\kappa;p)},\qquad
 e(\kappa;p)=1+\log_3p+(1/\kappa-1)\log_3b
            \ge e(p;p)=\alpha_* .                         \tag{40}
\]

The inequality uses `log_3 b<0`. Taking arbitrarily many
repetitions contradicts (39). All periodic words are covered;
there is no primitive-only remainder. Alternatively, any finite
positive function satisfying `P_pV<=3^epsilon V` on this domain
would suffice: multiply the inequalities for the chosen branch
around the repeated cycle. Existence of an unspecified such
function is not itself an estimate or a new premise. The attempted
constructions below have explicit forms and decisive tests.

## Finite address corrections fail

The first candidate was a height power times finite residue data,
then a finite set of growing ternary pole corrections:

\[
 V(n)=(n+1)^s c_{n\bmod M}
       \left(1+\sum_{j=1}^J d_j3^{\tau_jv_3(n-\rho_j)}\right).
                                                               \tag{41}
\]

Here `M` is finite, all `c_r,d_j,tau_j` are positive, and the
distinct rational poles have denominator prime to three and are
not positive odd integers. The empty sum is allowed.
[[theory/g0_cycles/L901_inverse_transfer_potential_obstruction/_index|L901]]
proves that any finite factor in `P_pV<=lambda V` must satisfy

\[
 \lambda>\Lambda:=3p(2/3)^\sigma=3^{\beta(p)},\qquad
 \beta(p)-\alpha_*=
       -\frac{\ln b}{600000\ln2\ln3}>0.                 \tag{42}
\]

Large exponents at the positive root one force `s<sigma`.
If there is no pole at `-1`, the positive inputs
`n=2M3^ell-1` have exactly the same finite residue and pole
data as `R_1(n)` for large `ell`; their height ratio is `2/3`.
This forces `lambda>=3p(2/3)^s>Lambda`.

A pole at `-1` does not fix that failure. Each fixed `a>=2`
pulls it back to the distinct rational address `-2^(1-a)`.
Positive integers can approach an omitted address to arbitrary
ternary precision. At those integers the input pole factor stays
bounded, while the output `-1` factor is unbounded. For the
single-pole proposal an exact family is

\[
 n=(3^\ell-1)/2,\quad R_2(n)=2\cdot3^{\ell-1}-1
 \quad(\ell\ge3\text{ odd});\qquad
 v_3(n+1)=0,\quad v_3(R_2(n)+1)=\ell-1.                \tag{43}
\]

The broken implication was that one negative-cycle address could
be charged locally without charging its inverse images. Retrying
with finitely many more poles cannot work. The replacement must
retain an infinite address distribution or another source of
nonlocal information. This is an obstruction to (41), not to
`BULK` or to every positive functional.

## A constructed critical Green function

The next attempt sums all inverse addresses before taking a bound.
For `z>0` odd put

\[
 U(z)=\frac{3z+1}{2^{v_2(3z+1)}},\qquad
 q_\sigma(z)=\left(\frac{3z}{3z+1}\right)^\sigma,
 \qquad Z_\sigma=\sum_{z\ge1\ {\rm odd}}z^{-\sigma}.
\]

Every inverse path of length `m` from `n` has exactly one positive
starting integer `z` with `U^m(z)=n`. Its weight telescopes:

\[
 \frac{f_m(n)}{\Lambda^m n^\sigma}
 =\sum_{U^m(z)=n}z^{-\sigma}
           \prod_{i=0}^{m-1}q_\sigma(U^i(z)).          \tag{44}
\]

Repeated visits remain in this identity. At fixed length a starting
integer has a unique forward path, so it is never counted twice.
The positive sign makes every displayed `q_sigma` strictly below
one. Consequently

\[
 f_m(n)\le\Lambda^m n^\sigma Z_\sigma,\qquad
 Z_\sigma\le1+\frac1{2(\sigma-1)}.                    \tag{45}
\]

More is true. On successive visits of a fixed forward orbit to `n`,
the product in (44) acquires a new factor `q_sigma(n)`. Summing
these visits geometrically, then summing over the starting integer,
proves

\[
 V(n):=\sum_{m\ge0}\Lambda^{-m}f_m(n)
 \le\frac{n^\sigma Z_\sigma}{1-q_\sigma(n)}
 \le(3n+1)n^\sigma Z_\sigma<\infty.                  \tag{46}
\]

No assertion that an orbit enters one or avoids a cycle is used.
Tonelli's theorem applied to nonnegative series now gives

\[
 P_pV=\Lambda(V-1)<\Lambda V.                        \tag{47}
\]

These statements, including convergence and their constants, are
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902]].
The unrestricted row bound is `(3/(2-p))^m`, since the largest
row sum is `3p/(1-b^2)=3/(2-p)>3p>Lambda`. Thus (45)
gives a smaller exponential factor at each fixed positive root,
with an explicit height cost. Equation (46) constructs the
functional and (47) proves its drift.

Its limitation is exact. For `n_t=2*3^t-1`, the first `t`
inverse exponents can all be one:

\[
 R_1^j(n_t)=2^{j+1}3^{t-j}-1\quad(0\le j\le t).
\]

Their contribution gives `V(n_t)>=(3/2)^(sigma t)`. Hence

\[
 \sup_{n>0\ {\rm odd}}\frac{(P_pV)(n)}{V(n)}=\Lambda. \tag{48}
\]

Pointwise strictness in (47) cannot be turned into a smaller
uniform contraction factor. The failed repair was precisely that
inference. The positive family in (48) refutes it without assuming
a negative cycle lies in the domain. It does not rule out a
different functional or a smaller growth exponent at each fixed
positive root. In particular, (45) falls short of (39) by the
strict exponent gap in (42).

Changing the geometric tilt does not remove this gap. Keep the
cycle density fence `p` fixed, but put any `u` with `1/2<u<1`
in the operator. Its critical exponent is `beta(u)` and the
cycle contribution at the fence is `e(p;u)`. Direct subtraction
gives

\[
 \beta(u)-e(p;u)
 =\bigl(\log_2 3-1/p\bigr)\log_3(1-u)
 =\frac{-\log_2(1-u)}{600000\ln3}>0.
\]

Thus optimizing this whole one-parameter family still leaves a
strict exponent to earn from the actual ancestor incidence. The
critical estimate alone cannot supply the required consumer for
any such tilt. This decides that parameter repair, without ruling
out a sharper estimate for an individual operator.

## Infinite ternary address form and the remaining test

There is an explicit way to keep the entire pole pullback structure.
On `Z_3`, let `F_a(x)=(3x+1)/2^a` and assign it probability
`nu_a=p b^(a-1)`, for every `a>=1`. These probabilities sum
to one. For independent choices `a_1,a_2,...`, the residues of

\[
 F_{a_1}\circ\cdots\circ F_{a_m}(0)\pmod{3^m}
\]

are consistent: every `F_a` contracts ternary distance by `1/3`.
They therefore define a probability measure `mu_p` on `Z_3`.
At an actual positive odd integer `n`, consuming a cylinder's
outer inverse maps is exactly the integrality test in (38), so

\[
 \mu_p(n+3^m\mathbb Z_3)=3^{-m}f_m(n).                \tag{49}
\]

This uses all exponents and full precision, not a truncation to
small orders. To verify it directly, a length-`m` exponent sequence
puts its cylinder at `n` exactly when all `m` successive `R_a`
values are integral; their positivity and oddness follow from the
starting domain. Sum its probability `p^m b^(A-m)`.

For `tau>0`, the ternary potential has the exact expansion

\[
 I_\tau(n):=\int|n-x|_3^{-\tau}\,d\mu_p(x)
 =1+(1-3^{-\tau})
       \sum_{m\ge1}3^{(\tau-1)m}f_m(n),               \tag{50}
\]

allowing infinity on both sides. The identity follows by telescoping
`3^(tau v)` over integer valuations `v>=0` and using nonnegative
sums. In particular `tau_0=1-beta(p)>0` gives the quantitative
sign-sensitive conclusion

\[
 I_{\tau_0}(n)=1+(1-3^{-\tau_0})(V(n)-1)<\infty
 \quad(n>0\text{ odd}).                              \tag{51}
\]

At `n=-1` the cylinder probability is at least `p^m` from the
constant choice `a_i=1`. Since
`3^(tau_0)p=3p/Lambda=(3/2)^sigma>1`, the series for
`I_(tau_0)(-1)` diverges. The result does distinguish positive
integer addresses from that negative fixed point.

An improvement to some fixed
`tau>1-alpha_*`, with `tau<1`, at every positive odd integer
would imply (39) with `epsilon=1-tau`: each cylinder contribution
is at least `3^(tau m)` times its mass. The constants may depend
on the integer. Thus the exact missing improvement in this
construction is

\[
 \tau-\tau_0>\beta(p)-\alpha_* .                     \tag{52}
\]

The summable critical series in (51) does not imply convergence
after the extra exponential factor `3^((tau-tau_0)m)` is inserted.
The attempted estimate (44)-(46) gives geometric loss at returns
to a fixed root, but bounds all other factors merely by one. It
does not control the long first-arrival tails from large positive
integers. Nor does the mere existence of a geometric loss at a
periodic root give the improved return exponent. Both are required
by (52); the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/inverse_branching|full
renewal identity]] separates these obligations explicitly. A first-return
argument restricted to a finite verified interval would leave all
trajectories avoiding that interval uncovered. Assuming they enter
it would introduce a stronger orbit assertion, not prove the tail
bound. This is where that repair stops.

The repaired research lead's flattening source controls norm
concentration under specified hypotheses. It supplies neither
pointwise potentials at these particular integer addresses nor
the extra decay in (52). No statement of the other conditional
flattening contribution is consumed here. An average regularity
bound would need an additional address-incidence argument to rule
out exceptions at positive integers; (51) is an explicit starting
bound for such an argument, not its completion.

## Supported choice and open obligation

The finite-pole route (41) and uniform-slack repair of (47) fail
with the exact positive families above. The infinite-address
construction survives as the quantitative bound (45), finite
critical potential (51), and an explicit additional exponent that
a replacement must earn. Neither `BULK`, (39), nor (52) is
established. No converse equating the latter two sufficient inputs
to L526 is claimed.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/inverse_branching|powered
Green sketch]] retains the complete function and proves an exact
local branching credit. It also proves that any verified finite
set of transient exceptions costs only a starting constant. Its
next discriminating question is a uniform upper bound on the
largest incoming Green branch fraction outside that set, strong
enough to give the strict exponent in (52). This remains open.

Complete ternary addresses and positivity give the critical
summation; replacing the actual ancestor set and its intermediate
height factors by all positive integers loses the desired exponent.
A replacement must recover that incidence and keep every return.
Substituting an absolute Fourier norm, finite residue list, or an
assertion that the closing count is zero does not answer the question.

The local evidence checks literal branches, telescoping weights,
the cylinder identity, positive and negative controls, and the
families (43) and (48). Its rational specialization `p=3/4`
has `sigma=2` and `Lambda=1`, so those checks use exact rational
arithmetic. They check algebra and finite controls, not the
unbounded conclusions, which rest on the displayed proofs.
