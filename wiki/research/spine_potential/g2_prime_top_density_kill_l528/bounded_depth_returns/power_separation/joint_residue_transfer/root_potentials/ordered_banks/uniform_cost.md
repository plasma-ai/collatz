---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/uniform_cost
title: "Uniform run cost and its conditional HG consumer"
desc: "A five-bit charge per maximal three run would absorb the dimension cost; the actual defect bound remains open after exact first tests."
tags: []
sources: []
created: 2026-10-27T19:15:26Z
updated: 2026-10-27T19:15:26Z
---

# Uniform run cost and its conditional HG consumer

***

Use the word and source conventions of the
[[theory/g2_divergence/L4766_fixed_run_bank_height/_index|fixed-run full-bank theorem]].
Here X=11*h0*3^(m+O-ell-2), k counts maximal three runs,
and q=v_2(S)>=T is the complete bank's precision. The proposed input is
[[theory/g2_divergence/L4769_uniform_run_cost/_index|L4769]].

**Standing.** The implication to HG is proved at author level; the uniform input is open. [[theory/g2_divergence/L4766_fixed_run_bank_height/_index|The fixed-run induction]] identifies where
the dimension cost lives: heights of the exceptional hyperplanes, their
bounded merged segments, and the resulting coefficients c_i. The source
height itself is charged once. Neither ESS's number-of-solutions bound
nor the qualitative Subspace Theorem supplies a uniform bound on those
hyperplane heights. Replacing their constants by O(K) without a proof
would reopen the exact gap the induction closes at fixed K.

A concrete sufficient next input is one universal C such that all these
actual words, with unrestricted k, satisfy

    T <= log_2 h0+(1/10)log_2 X+5k+C.                      (19)

This is a bound on the actual defect; it does not require every choice
of exceptional-space presentation to have small coefficients. Because
T>=7k-3, (19) implies

    (29/175)T <= (11/10)log_2 h0+(4/25)m+C',
    T <= (385/58)log_2 h0+(28/29)m+C''.

Both coefficients, when divided by 36, are strictly smaller than the
available HG charges 7/10 and 13/120. Thus (19) would prove the full
HG bound through arbitrary switching. It would still not supply H2
extraction. The strength of (19) relative to L528 is unknown; no independent grading is asserted.

The first test checked all words starting with three of lengths one
through twelve, both terminal depths, and m in the localized range
of L4768: 138590 least-source cases. The trial (19) with C=0 passed every
case by the exact integer comparison

    2^(10T) <= h0^10 * X * 2^(50k).

Testing the stronger q version with C=0 found an actual counterexample:

    word=332223333, terminal depth 2,
    u=206886632, z=6802251548, m=4, h0=638539, k=2, T=33, q=36,
    X=17853885105709084641, S=17853884861392093184.

Here (q-log_2 h0-(1/10)log_2 X)/k is about 5.1601488. The extra
terminal precision makes the stronger zero-constant statement false;
it does not refute L4766, which has an additive constant, or (19).
The checker retains this counterexample instead of hiding it by using
a shorter endpoint. No constant estimated from this finite sample is
claimed to be universal.

That counterexample was separately expanded and replayed through every
literal block; its complete bank is
(-282429536481, 99179645184, -69657034752, 8589934592).

The test is a first test only. In particular q at different larger
sources is not monotone at fixed word and m, so least-source tests do
not establish the stronger q inequality on all sources. For (19), T
is fixed and the right side increases with h0, so the least source is
indeed the worst source at fixed w,e,m. The localization of L4768 is
needed only for the HG consumer; (19) outside that range has not been
checked exhaustively or proved.

## Remaining construction

 Bound the actual total defect in (19) by charging
each exceptional-relation merge against the runs it removes, retaining
X and the original h0. The gap is a uniform amortized bound on those
merges, including long bounded-by-a-hyperplane segments; the currently
imported theorem supplies no usable height for that hyperplane. A proof
must either build a direct merge certificate independent of those
unknown heights, or replace that exceptional-space step with a
quantitative height argument. The first test leaves this construction unrefuted. A qualitative finite constant cannot be identified with a linear one. The flat-core examples explain why a separate charge
for the original m is indispensable.
