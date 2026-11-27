---
name: theory/g2_divergence/pole_excursions/L4644_normalized_root_ledger/_proof
title: "Normalized zero-root ledger and original inverse guards: proof"
desc: "Exact argument, ordinary guards, controls and scope."
tags: []
sources: []
created: "2026-10-27T18:57:00Z"
updated: 2026-10-31T21:28:12Z
---

# Normalized zero-root ledger and original inverse guards: proof

***

## Original pair and exact identities

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/complete_excursions/notation|the original 206-class conventions]]. The fixed positive sources satisfy

    n = 6 mod 103,
    m = -17 + 9(T^36(n)+17)/206,
    t = s+36,  J = 25+O_m(s)-O_n(t),
    gamma = 3^25/(206*2^36),  u = 206/3^J,
    y+1 = (x-c)/u,  beta = c+u = x-u*y.

[[theory/g2_divergence/pole_excursions/L4617_fixed_source_residual_guard/_index|L4617 supplies the complete original residual and its guards]]. The identities here also apply at negative J. Let e and f be the actual input and output parity bits. Direct substitution in the two shortcut equations gives

    J' = J+f-e,             u' = u*3^(e-f),
    beta' = (3^e*beta+e)/2 - f*u'/2,
    c'    = (3^e*c+e)/2 - (1-f)*u'/2.                 (1)

Put X=x/P_n(t), Y=y/P_m(s), and Lambda=beta/P_n(t). Since
P_m=3^J*P_n/(206*gamma), one has

    Lambda = X-Y/gamma,
    Delta X = e/(2P_n(t+1)),
    Delta Y = f/(2P_m(s+1)),
    Delta Lambda = Delta X-Delta Y/gamma.             (2)

All divisions use actual positive integer histories. No recurrence or sign assumption is needed. Since u has 2-adic valuation one and c has odd denominator,

    v2(y+1) = v2(x-c)-1,
    D_m(s) = max_(v>=0) [3v2(x_(t+v)-c_(t+v))-3-2v]. (3)

These depth identities retain the full future; local valuations alone do not bound that maximum.

## Completion limits and one-sided conclusions

[[theory/g2_divergence/L4676_completed_carry_excess/_index|L4676 gives P tending to infinity and a finite completion on an ordinary divergent orbit]]. Thus, when both original orbits diverge,

    Lambda -> ell = kappa(n)-kappa(m)/gamma.           (4)

Cofinal absolute boundedness of beta makes this limit zero. Conversely, ell=0 gives only beta=o(P_n). It supplies no bound on beta itself. Cofinal beta<=M gives ell<=0 and hence kappa(m)>=gamma*kappa(n). Cofinal beta>=-M gives ell>=0 and the reversed inequality. A bound on the positive root in a particular positive-pole window is absolute only while that positivity hypothesis is retained.

The lower-bound conclusion can start with divergence of n alone. A positive ordinary orbit that does not tend to infinity repeats a value and is eventually periodic. Every positive cycle has affine return z->A*z+b with b>0, so its fixed-point equation forces A<1. Consequently P_m tends to zero and Y tends to infinity on such a cycle. Then Lambda tends to minus infinity, contradicting cofinal beta>=-M because P_n tends to infinity. Therefore that cofinal lower bound forces m to diverge and proves the stated completion inequality. This does not assume that the 1,2 cycle is the only positive cycle.

The distinction between matching and bounded roots is also visible in [[theory/g2_divergence/pole_excursions/L4643_bounded_stagger_completion_matching/_index|L4643's formal matched-completion control]]. With prescribed input period `110`, output period U, a_0=3^12/206 and y_0=a_0(x_0+5)-17, at clocks 33k one has

    a_k = a_0*3^(-k),   beta_k = -5+17/a_k -> infinity,

while the real completions match. These are positive real prescribed branch histories, not a divergent ordinary counterexample. The ordinary divergent converse is unproved here.

## Finite variation and its exact scope

X and Y increase to their respective completions, so (2) implies

    sum |Delta Lambda| <= kappa(n)-X_start+(kappa(m)-Y_start)/gamma.   (5)

The price K is not pointwise dominated by Delta X+Delta Y: on an even/even step those two increments vanish, while Delta K_n=1/P_n and Delta K_m=1/P_m are positive. A valid common finite measure on a divergent pair is

    Delta X+Delta K_n+(Delta Y+Delta K_m)/gamma.

For example, (c+1)/P_n=K_n-K_m/gamma, and 1/P_n=K_n-X, so their variations are controlled by the corresponding sums of monotone increments.

Finite variation does not exclude a contradiction obtained by proving a divergent total lower charge on a hypothetical exit-free tail. Such a lower charge would contradict (5), which is the intended conclusion of a budget argument. A universal charge obstruction needs additional hypotheses or an actual counterexample. Nor is every expression in the same variables of bounded variation: H_lambda=log2(P_n)-lambda*J has

    Delta H_lambda = e*(log2(3)+lambda)-1-lambda*f.

It changes by -1 on the same even/even step. For lambda>=0 the absolute increment is at least log2(3)-1 in each of the four parity cases. On a divergent pair the price increments tend to zero, so no fixed multiple of that measure controls these increments. Future-depth terms are also outside this proposed domination.

## Pulling the local zero root back to the original clock

Let C_t denote the input word's affine carry, distinct from the pole residual. Pulling beta back through that exact input word gives

    z = (2^t*beta-C_t)/3^O_n(t)
      = n - 206*2^(s+36)*y_s / 3^(O_m(s)+25).         (6)

After the companion's first odd step, 3 does not divide y_s: an odd step gives 1/2 modulo 3, and an even step preserves being a ternary unit. The numerator of the fractional term in (6) is therefore prime to 3. Subtracting the integer n leaves exact reduced denominator 3^(O_m(s)+25). Even an integral positive terminal beta does not supply an integral original z.

A shifted root cannot yield a distinct positive smaller source realizing arbitrarily long copies of the same input word either. The input word of length t has one residue modulo 2^t. Two ordinary realizers differ by a multiple of 2^t; once 2^t>n, none other lies between 0 and n. Different inverse words are outside this obstruction and require their own guards and original payment.

## Controls and limits

The zero-root recurrence in (1) has cousins: for odd branch (q*x+sigma)/2, put u'=u*q^(e-f), obtaining beta'=(q^e*beta+sigma*e-sigma*f*u')/2. The shifted-pole recurrence and fixed-point depth require their corresponding changed coordinates. Hence transport alone excludes neither 3x-1 cycles nor 5x+1 behavior. The signed map changes monotonicity of the carry; the original 206-class acquisition is not an unchanged cousin identity. The specific return-word controls are retained in the accompanying evidence. No supplier follows from a rational root, formal word, one-sided limit or finite-variation identity.
