---
name: theory/models_computation/tao_power_rate/L13808_losses_on_ternary_lifts
desc: |
  The largest drop in ternary density over higher lifts has
  a positive limiting second moment. Its reciprocal sum on
  positive odd targets tends to zero exactly in the absence
  of escape.
tags: []
sources: []
id: L13808
statement: |
  For independent gaps with P(g=a)=2^(-a), a>=1, put
  H_i=sum_(j<=i) g_j, Y_q=sum_(i=1)^q 3^(i-1) 2^(-H_i),
  P_q(v,h)=3^q P(Y_q=v mod 3^q,H_q=h), R_q=sum_h P_q,
  pi_n=law of H_n. For u=v mod 3^q take D_q to be
  R_q(v)-min_u R_(q+1)(u), sup_(n>=0)(R_q(v)-min_u R_(q+n)(u))
  or sup_(n>=0) sum_h ((P_q*pi_n)(v,h)-min_u P_(q+n)(u,h))
  with convolution in h. For Haar probability on Z_3 the
  L^p norm decays faster than any inverse power of q for
  1<=p<2. For finite p>=2 the p-th moment divided by
  (3^(p-1)/(2^p-1))^q has a positive finite limit. At p=2
  the limit is at least half the limiting second moment
  increment of R_q. Under normalized D_q^p the first k trits
  approach in total variation the law of Y_k mod 3^k with
  gap masses (2^p-1)2^(-pg) as q-k tends to infinity. Log D_q
  centered and scaled as for q independent log(3*2^(-g))
  under these masses has a standard normal limit independent
  of any fixed initial trits. On positive odd v<=3^q the sum
  and maximum of D_q(v)/v have finite limits, each zero iff
  no positive integer escapes.
  [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L13756, L13779, L13797]
created: 2026-12-12T21:26:53Z
updated: 2026-12-12T21:42:25Z
---

# theory/models_computation/tao_power_rate/L13808_losses_on_ternary_lifts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13808_losses_on_ternary_lifts/_proof|_proof]]: Sum the errors in the recursion for the powered losses.
Follow the resulting probability on trits and the mass
on ordinary positive integers separately.

[[theory/models_computation/tao_power_rate/L13808_losses_on_ternary_lifts/records|records]]: After each record, leave one block unrestricted.
Bound the error for each total at every later lift.

***

**On a ternary cylinder compare the density with the smallest
density at any higher precision. The loss tends to zero faster
than every inverse power in mean. Its second moment tends to a
positive constant. If any orbit escapes, the largest term
of the reciprocal sum on positive targets stays above a
fixed positive threshold at all sufficiently large depths.
The target can vary with the depth.**

## Statement

Take independent gaps $g_i$ with $\Pr(g_i=g)=2^{-g}$ for
$g=1,2,\ldots$. Write $H_i=\sum_{a=1}^i g_a$,
$w_i=3^i2^{-H_i}$ and $Y_q=\sum_{i=1}^q w_i/3$, so $H_0=Y_0=0$
and $w_0=1$. On the ternary integers with Haar probability $m$
put
$$
 P_q(v,h)=3^q\Pr(Y_q\equiv v\bmod3^q,\ H_q=h),\qquad
 R_q(v)=\sum_h P_q(v,h).
$$
Write $\pi_n$ for the law of $H_n$ and $*$ for convolution
in the integer index $h$. Use any one of the following three
losses $D_q(v)$, with all minima taken over $u\equiv v\bmod3^q$.
$$
 \begin{aligned}
 &R_q(v)-\min_u R_{q+1}(u),\\
 &\sup_{n\ge0}\big(R_q(v)-\min_u R_{q+n}(u)\big),\\
 &\sup_{n\ge0}\sum_h\big((P_q*\pi_n)(v,h)-
                                    \min_u P_{q+n}(u,h)\big).
 \end{aligned}                                                    \tag{1}
$$
The last choice permits a different lift for each total.
All three losses are functions of the first $q$ digits.

**Moments.** For $1\le p<2$ and every $A>0$,
$\|D_q\|_p\ll_{p,A}(1+q)^{-A}$. For each finite $p\ge2$ put
$a_p=3^{p-1}/(2^p-1)$. Then
$$
          a_p^{-q}\int D_q^p\,dm\longrightarrow d_p
                        \quad\text{with }0<d_p<\infty .          \tag{2}
$$
Here $a_2=1$ and $d_2\ge C/2$, where
$C=\lim_q\int (R_{q+1}^2-R_q^2)\,dm$.
The limits may depend on the choice in (1).

**Digits and size.** For $2\le p<\infty$ normalize $D_q^p\,dm$
to a probability for all sufficiently large $q$. On the first
$k$ trits, $0\le k\le q$, its distance in total variation from
the law of $Y_k\bmod3^k$ with independent gap probabilities
$(2^p-1)2^{-pg}$ tends to zero as $q-k\to\infty$.
With natural logarithms put
$$
 \mu_p=\log3-\frac{2^p}{2^p-1}\log2,\qquad
 \sigma_p^2=\frac{2^p}{(2^p-1)^2}(\log2)^2.
$$
Under the same probability
$$
          \frac{\log D_q-q\mu_p}{\sigma_p\sqrt q}
                       \ \Longrightarrow\ N(0,1),                \tag{3}
$$
jointly with any fixed number of initial trits, independent
of them in the limit.

**Positive targets.** Both
$$
       \sum_{\substack{1\le v\le3^q\\v\ {\rm odd}}}
                       \frac{D_q(v)}v,\qquad
       \max_{\substack{1\le v\le3^q\\v\ {\rm odd}}}
                       \frac{D_q(v)}v                           \tag{4}
$$
have finite limits. Each limit is zero if and only if there
is no positive orbit escaping to infinity under the odd map
$Sx=(3x+1)2^{-v_2(3x+1)}$. For the first choice in (1),
both tests use only the two arrays at depths $q$ and $q+1$.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (E2)]]
compares one additional trit with a uniform digit jointly
with the total.
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_proof|L13779 (1), (6)–(8)]]
gives moment bounds, the collision increment and an integrable
bound for products on different branches.
[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_proof|L13797 (5) and its proof]]
gives a positive limiting density divided by the target along
an escaping orbit.

**Scope.** The estimates under Haar measure do not bound
the largest term in (4) by a quantity tending to zero.
Even a vanishing limit in (4) would allow other cycles.

## How to verify

Check that the record choice leaves a free final block. Keep
the error at each total uniform over lifts before summing.
At exponent two check summability over the depth, including
both branches in each ordered pair. In (4) keep only positive
inverse inputs and bound the cost beyond the cutoff.

## Roadmap

- [x] Determine the moment threshold and the law under weighting.
- [x] Identify the obstruction on positive integer representatives.
- [ ] Independent adversarial verification for tier 1.
- [ ] Prove decay in (4) along some subsequence.
