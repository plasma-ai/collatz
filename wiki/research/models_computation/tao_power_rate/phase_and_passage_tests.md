---
name: research/models_computation/tao_power_rate/phase_and_passage_tests
title: Actual phase mass and the passage test class
desc: Finite head-phase and integer-passage tests distinguish actual joint mixing from height-only countermodels and generic operator contraction.
tags: []
sources: []
created: 2026-10-24T17:53:25Z
updated: 2026-10-24T19:49:20Z
---

# Actual phase mass and the passage test class

***

The [[research/models_computation/tao_power_rate/_index|power-density route]]
still lacks a uniform estimate for the actual joint offset-size law.
Two possible simplifications have exact obstructions:
[[theory/models_computation/tao_power_rate/L1164_height_transfer_countermodel/_index|height transport plus Fourier energy]]
permits nonexponential peaks, and
[[theory/models_computation/tao_power_rate/L1165_passage_operator_obstruction/_index|growing passage tests]]
retain polynomial primitive responses and almost disjoint rows.
Neither statement refutes the actual mixing hypothesis.

## What must be estimated together

Use the joint Fourier coefficient Phi_n(xi,tau) and the rational head
Y_k from the [[theory/models_computation/tao_power_rate/L1166_multiplicative_character_bound/basis_comparison|exact additive transfer]].
For N=n-k>=1 and P_N=2*3^(N-1), put

    c_k(A)=E[e(-xi Y_k/3^n)exp(i tau A_k)1_(A_k=A)],
    C_r=sum_(A=r mod P_N)c_k(A),
    g_r=Phi_N(xi 2^(-r),tau),
    Phi_n=sum_r C_r g_r,
    B_k=sum_r |C_r||g_r|,
    U_k=sum_A P(A_k=A)|Phi_N(xi 2^(-A),tau)|,
    rho_k=|Phi_n|/B_k  when B_k>0.                    (1)

The B_k/U_k ratio measures cancellation already in the actual head
coefficients. The rho_k factor measures the remaining cancellation
between height residue classes. A separate exponential estimate for rho_k
is not necessary: sufficiently small B_k can pay for a large rho_k.
A useful theorem could bound B_k exponentially at a suitable split, or
give a uniform tradeoff between B_k and rho_k. Neither is proved.

The paired positive majorant is twist-free because pair sums fix the
total height. This does not prove that untwisted additive Fourier decay
alone implies joint decay. The positive majorant itself would have to
decay, or the actual complex coefficients in (1) must be controlled.

## Finite actual-law census

The [[research/models_computation/tao_power_rate/evidence/_index|rerunnable entry point]]
computes every primitive frequency for n=6,8,10, splits
floor(n/2) and floor(3n/4), and twists 0, pi/8, pi/4, pi/2.
This covers 353,808 frequency/split/twist instances.
At tau=0 and the halfway split:

| n | max abs(Phi_n) | max B_k | max U_k | centered abs(xi) at max B_k |
| --- | --- | --- | --- | --- |
| 6 | 0.0961064 | 0.1338472 | 0.1614234 | 128 |
| 8 | 0.0608907 | 0.0911239 | 0.1046352 | 512 |
| 10 | 0.0382783 | 0.0634649 | 0.0732212 | 4096 |

Every tested (n,k,tau) combination has a maximal B_k at a centered
dyadic power, with ordinary odd core one. At halfway, B_k/U_k at these
maximizers is roughly 0.86--0.90. Moving the split later reduces it
further while leaving a shorter tail with larger U_k.
This is finite floating evidence, not a theorem of global extremality.

Selected higher-depth tests take xi=2^K with
K=floor(n log_2 3)-6:

| n | abs(Phi_n) | rho_floor(n/2) | rho_floor(3n/4) |
| --- | --- | --- | --- |
| 40 | 1.3831987e-3 | 0.83452 | 0.71932 |
| 80 | 6.4533833e-5 | 0.80723 | 0.77472 |
| 120 | 4.1197418e-6 | 0.76385 | 0.71228 |
| 160 | 3.1801316e-7 | 0.75932 | 0.67651 |

For the [[theory/models_computation/tao_power_rate/L1155_two_crossing_resonance/_index|actual two-entry resonances]]
with epsilon=1/128 and (n,D)=(53,84),(106,168),(159,252), the halfway
ratios are approximately 0.78165, 0.75391 and 0.74305.
These are not a separate arithmetic frequency class: exactly

    (2^D-3^n)2^(l1-1)=2^(D+l1-1) mod 3^n.

The [[theory/models_computation/tao_power_rate/L1158_partial_conductor_countermodel/_index|partial-conductor model]]
has incompatible higher digits between its corners and provides no
single actual frequency to submit to this test.

Integer phase residues are exact before conversion to complex floats.
The small-conductor distribution recursion truncates each letter at 90,
omitting total probability at most n*2^(-90).
The head recursion truncates total height at H=5n+64, whose omitted
probability is exactly

    P(A_n>H)=2^(-H)sum_(j=0)^(n-1)binom(H,j).

The largest absolute discrepancy between independent full-coefficient
and head/tail calculations in the small census is about 1.71e-16.
The high-depth forward/backward calculations agree to less than 2e-13.
These are implementation checks, not certified rounding enclosures.
Very small coefficients are not used as proof of a rate.
The [[theory/models_computation/tao_power_rate/L1167_joint_fourier_rate_ceiling/_index|joint rate ceiling]]
also shows that every exponent in (H) is at most approximately
0.05497947. It does not establish an asymptotic rate of the actual maximum.

## What passage tests retain

For q=3^k, let C_f(r) be the harmonic passage operator in L1165.
Endpoint characters

    f(e)=e(v e/3^(k+m)),
    v=2^(K+2m),    K=floor(k log_2 3)-3

have Fourier response concentrated on the height line
xi=v2^(-A) modulo q. At x=10^6, k=6 and heights m<=A<=4m+12:

| m | line positions / primitive positions | share of primitive energy |
| --- | --- | --- |
| 1 | 16/486 | 0.998694 |
| 2 | 19/486 | 0.998712 |
| 3 | 22/486 | 0.998069 |

The fixed-m numerical observation is reinforced by L1165's actual
growing-m theorem. Its cyclic record identity gives response
(mu/2)p_m+O(exp(-c m)), p_m comparable to m^(-1/2), at input
frequency one and endpoint frequency 4^m.
For m=10, the sum over all 92,378 central-height words has real
response about 0.00779548, against the unclipped prediction 0.01267218.
Clipping is still substantial at this finite m. Its asymptotic error
is controlled in the proof, not fitted from these numbers.

The finite pushforward of the actual untwisted discrepancy
mu_6-P_(m,6)mu_6 at x=10^6 gives:

| m | full endpoint l1 ratio | ratio after endpoint projection modulo 3^(6+m) |
| --- | --- | --- |
| 1 | 1.00007 | 0.818 |
| 2 | 0.99985 | 0.851 |
| 3 | 1.00043 | 0.885 |

Ratios divide by input l1 norm and by the passage mass of uniform
input. Small values above one reflect finite counting and that
normalization. These small m do not test an asymptotic mixing regime.
The entry point also compares the best endpoint character with the
worst bounded endpoint function; the tests are distinct.

## One-step richness

For m=1, a=exp(3mu/4), b=exp(5mu/4), and any |h|<=1 on Z/q, define
on odd endpoints

    f_x(e)=h(((4e-1)/3) mod q)

if e=1 modulo 3 and (3ax-1)/4<e<=x, and zero otherwise.
A start M in [ax,bx] reaching such an endpoint has valuation exactly
two. Valuation one puts M below x; valuation at least three puts
M>=2ax-O(1)>bx. For valuation two, M=(4e-1)/3 and M=1 modulo 8.
Thus

    C_(f_x)(r)
      =h(r)q sum_(ax<M<=(4x-1)/3, M=1 mod 8, M=r mod q)1/M
      =(mu/32)h(r)+O(q/x).

The last equality uses CRT and log((4/3)/a)=mu/4.
For indicator h this is an actual endpoint-set indicator.
The finite x=10^6, q=729 isolation check finds only valuation two,
with multiplier error about 0.000494, below 3q/x.
L1165 supplies the growing-passage obstruction separately; this
one-step statement alone does not give it.

## Exact remaining input and next test

The generic passage norm cannot replace joint mixing. Its bounded
test class already contains the obstructing characters, and its rows
can remain almost disjoint even on fine signed inputs.
An estimate must use the particular correlated discrepancy
lambda_(k,t)-P_(m,k)lambda_(k,t), or a new property of the bad basin.
Neither the signed examples nor the characters above are asserted to
be that discrepancy.

For the phase route, the
[[theory/models_computation/tao_power_rate/L1168_reached_energy_observation/_index|exact reached-energy loss identity]]
charges phases away from zero to two-step contraction. A uniform lower
phase observation above an exponential energy threshold remains open.
The [[theory/models_computation/tao_power_rate/L1169_coherent_early_heads/_index|actual early-head family]]
rules out demanding exponential unweighted energy before the split
(log_2 3)n/2. The
[[research/models_computation/tao_power_rate/reached_energy|late-energy account]]
states the remaining estimate and tests compatible actual frequencies.
This retains information absent from L1164 and the scalar column model;
it is separate from finite-L2 stationary density closure. No uniform
contracting norm or ordinary-core upper estimate is proved.

The positive alternative remains a common-frequency estimate charging
prefix marks jointly with late traps. Expanding a float census without
one of these structural estimates would leave the same open link.
The generic passage obstruction does not force a logarithmic loss at
every mixing rate: under the joint hypothesis the actual discrepancy
is already exponentially small.
