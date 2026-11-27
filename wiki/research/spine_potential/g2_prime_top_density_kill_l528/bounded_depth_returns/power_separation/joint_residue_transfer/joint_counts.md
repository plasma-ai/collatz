---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/joint_counts
title: Coupled interval and residue counts
desc: Exact P5 and shortcut transfers, precise failed density bounds, finite selected-band tests and the missing weighted correlation estimate.
tags: []
sources: []
created: 2026-10-27T09:08:46Z
updated: 2026-10-27T09:08:46Z
---

# Coupled interval and residue counts

***

The count consumer keeps the endpoint itself: a past word supplies a least
ternary residue in a real band, and its actual future consumes that same
integer's dyadic digits. A formal word count times a Haar probability is
only the proposed scale of an upper bound.

## P5 operator and threshold cover

For a word w with data (T,O,E), put r_w=E*2^-T modulo 3^O as the
least nonnegative residue. Appending depth d in {2,3} gives

```text
r_(wd)=(3^d*r_w+2^d)*2^(-d-1) modulo 3^(O+d).
```

There is a unique h in {0,...,2^(d+1)-1} making the numerator below
divisible by 2^(d+1), and

```text
r_(wd)=(3^d*r_w+2^d+h*3^(O+d))/2^(d+1),
x_(wd)=(x_w+h)/2^(d+1)+1/(2*3^(O+d)), x_w=r_w/3^O.  (1)
```

The numerator before adding h is smaller than 3^(O+d), so this is already
the least residue. The digit h uses the low bits of r_w and the phase of
3^(O+d). Actual future continuation has h=0, the prescribed departure
depth and an endpoint in D. Updating r modulo 2^M needs its old residue
modulo 2^(M+d+1); a fixed low-bit state alone is not closed.

At band b use the threshold words K<=O<=K+2, O-first_letter<K, with
K=K_b. Their moduli exceed 2^(b+1), so each contributes at most one
candidate. The canonical choice need not be greedy for this cover: every
actual past can be stopped at its first inverse crossing of K.
Retain positivity and D and replay the actual future. Word multiplicities
are retained in M_b(T), and distinct points give N_b at T=b+1.

**Multiplicity is at most two.** If inverse depth three is available,
inverse depth two is also available and g_2(z)=(3/2)g_3(z) is divisible
by three. Such a point has no P5 predecessor, since 3 does not divide
2z-1. Thus a branch taking two instead of the available three stops
immediately. Every inverse decision still needing more odd count is forced.
Only the oldest crossing step can have two choices, and the two words
then differ only in their oldest letter. Their common suffix may have
odd count K-1 or K-2. Restricting it to K-2 is false: K=12,z=515336
has words 32333 and 22333 with suffix odd count eleven. The evidence
compares the complete inverse tree through K=18 and tests multiplicity
through K=32.

## Exact marginals and the open estimate

If N(j) counts compositions into two and three,

```text
W(K)=N(K)+N(K+1)+N(K-1)=O(rho^K), rho^3=rho+1.
```

For Haar-uniform z conditional on D, the exact future tail is

```text
p_T=1 for T<=0,
p_T=p_(T-3)/8+p_(T-4)/16 for T>0.
```

Depth two and three have conditional weights 2/3 and 1/3. Their images
before the endpoint test are Haar uniform; multiplying by the mass 3/16
of D gives the recurrence. Hence p_T=O((theta/2)^T), where
theta^4=theta+1. None of this implies independence of the actual past.

[[theory/g2_divergence/L4754_p5_phase_joint_distortion/_index|The open bound (J)]]
asks for polynomial distortion M_b(T)<=Cb^A W(K_b)p_T on all sufficiently
large bands with 1<3^K_b/2^(b+1)<21/20. Its conditional exponent is
log_3(rho)+log_2(theta)-1, approximately -0.45628. Thus it would make
cofinally many full joint bands empty and
[[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|L1016 would exclude infinite positive P5 histories]].
The selected bands are cofinal by the irrational rotation argument in
[[theory/g2_divergence/L4751_shortcut_joint_count_consumer/_proof|the broader conditional consumer's proof]].

The smaller claim
#{z in P_b:fut(z)>=T}<=16|P_b|p_T is false: at b=30 there are nine
past candidates and two survive T=11, while p_11=43/16384. Their
ratio to |P_b|p_11 is 32768/387>84. The survivors include 1331477672
and 1415537384. An unconditional unit bound relative to W also fails;
its maximum ratio at b=30 is about 3.257.

All selected bands with 3<=b<=83 are listed below. Each row is a complete
exact enumeration, not a sample. The maximum ratios exclude T=0.

| b | K | W(K) | distinct pasts | word mass | largest future | max M/(Wp) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 18 | 12 | 37 | 2 | 3 | 0 | 0 |
| 37 | 24 | 1081 | 37 | 44 | 4 | 0.04306 |
| 56 | 36 | 31572 | 1191 | 1446 | 13 | 0.04144 |
| 83 | 53 | 3761840 | 143179 | 174588 | 23 | 0.07560 |

Every full count N_b in these rows is zero. These finite checks do not
prove polynomial distortion. They also do not show absence of tight
past-only guards: at b=83,

```text
z=10880616996904738200317816,
root=10603438020661407884008,
word=333332233323223222232,
(s,d,kappa,delta,e)=(0,2,0,0,3)
```

is an actual tight boundary with future zero. A phase-only absence of this
class is therefore false, but it is not a full joint counterexample.

## Fourier repair and its exact loss

Choose a dyadic modulus N large enough to determine the future up to the
required horizon and its terminal guard. N=2^(b+O(1)) suffices for P5.
Let mu count the actual past-word endpoints on this residue grid and F
be the future indicator, subdivided by terminal state where needed.
With the usual unnormalized discrete Fourier transform,

```text
M=(1/N) sum_h mu_hat(h)*conjugate(F_hat(h)).          (2)
```

Writing P=sum mu and B=sum F, Cauchy--Schwarz and Parseval give

```text
|M-PB/N| <= sqrt((sum mu^2-P^2/N)*(B-B^2/N)).         (3)
```

Since multiplicity is at most two, sum mu^2<=2P. Substituting P<=W(K)
and B=O(Np_T) into this bound gives scale sqrt(W(K)Np_T). At T=b+1
its exponent is about +0.2718b, far above the required -0.4563b.
This particular L2 estimate does not prove (J). Orthogonality alone,
expanded back into residue indicators, only returns the original matching.
A new weighted cancellation estimate is still open; this calculation does
not forbid stronger Fourier arguments.

## Broader canonical grammar

Let G forbid EE and EOE at shortcut level. Complete odd runs have length
at least two and no upper bound. Its affine and least-residue laws are

```text
2^T z_end=3^o z_start+A,
append O: A->3A, r->3r/2 modulo 3^(o+1),
append E: A->A+2^T, r->(r+1)/2 modulo 3^o.
```

The E update must be reduced modulo 3^o; it can wrap to zero.
[[theory/g2_divergence/L4751_shortcut_joint_count_consumer/_index|L4751 proves the unique past, Fibonacci count and conditional consumer]].
Its unproved input is
[[theory/g2_divergence/L4752_shortcut_joint_distortion/_index|(JG), retaining the three trailing-odd states]].
The complete finite census is:

| b | K | formal words | past candidates | full hits | largest future if no full hit |
| --- | ---: | ---: | ---: | ---: | ---: |
| 10 | 7 | 34 | 15 | 0 | 8 |
| 12 | 9 | 89 | 15 | 0 | 6 |
| 18 | 12 | 377 | 188 | 0 | 16 |
| 30 | 20 | 17711 | 5501 | 1 | — |
| 37 | 24 | 121393 | 58996 | 0 | 36 |
| 40 | 26 | 317811 | 137272 | 0 | 39 |

The selected-band unit estimate passes for b=18 and b=37. Their maximum
ratios are 16384/17123 and 12884901888/17284486163. The nonselected
bands b=30 and b=40 have ratios about 1.43946 and 1.44727, so the
unconditional unit statement is false.

The finite full hit has one root and one endpoint:

```text
root=8555498, z=1778076927, b=30, K=20, state=2,
past=OEOOOOEOOOOOEOOEOOOOOOOO,
future=EOOOOOOOEOOOEOOOOOEOOOOOEOOEOOE.
```

It has exactly 31 valid future shortcuts, then violates G. The oldest
odd run in this finite canonical past is partial; the cover permits this.
The witness refutes blanket finite-band emptiness, not eventual (JG).

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/evidence/_index|evidence]]
recomputes every table, the exact ratios and the literal witness. Direct
band scans independently compare the P5 cover at b=10,12,16 and the G
cover at b=10,12. These are alternative author checks, not independent
proof review.
