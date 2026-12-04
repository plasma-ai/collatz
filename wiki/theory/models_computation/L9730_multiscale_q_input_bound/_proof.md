---
name: theory/models_computation/L9730_multiscale_q_input_bound/_proof
title: "All-scale Q-input counting and the harmonic defect bound: proof"
desc: "Distinct ordinary normalized Q-inputs satisfy N_Q(t)<=t^(1/9), giving a maximum-free logarithm defect estimate."
tags: []
sources: []
created: 2026-10-29T17:51:17Z
updated: 2026-10-29T17:51:17Z
---

# All-scale Q-input counting and the harmonic defect bound: proof

***

Pass to a primitive P/Q cut cycle and let N_Q(t) count its Q-inputs at
most t. Apply L9727's stopping-prefix argument with s=1/9 and
K=floor(log2 t)+1. All such words begin with Q, of exponent length 11.
If K>11 their prefix-free weights sum to at most 2^(-11/9), while
each stopped word has exponent sum at most K+10. Therefore

    N_Q(t) <=2^((K-1)/9) <=t^(1/9).                (M1)

For K<=11 there is at most one such cut, because the initial Q fixes
the input modulo 2048. This proves (M1) for every t>=1. If q is the
number of Q letters and U their greatest input, q^9<=U<X, where X is
the greatest normalized P/Q cut. The checker directly verifies 400
stopping thresholds; the weight argument is the infinite proof.

Let t0 be the least normalized cut. It is a Q-input since P contracts.
The literal normalized product identity and the layer-cake sum give

    Delta = sum_Q log(1+1/(2187 z)),
    sum_Q 1/z = integral_(t0)^infinity N_Q(t)/t^2 dt
                 <=(9/8)t0^(-8/9),
    0<Delta<(1/1944)t0^(-8/9).                     (M2)

This is **unconditional at the ordinary P/Q scope**, independent of
the maximum and of flatness. It is the successful multiscale repair
of the original counting lemma. It does not by itself bound the period.
