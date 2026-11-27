---
name: theory/models_computation/unit_return_trace/L8124_even_threshold_halving/_refutation
title: "The even-threshold immediate halving assertion is false — refutation"
desc: "A 26-site positive integral return gives a stable state different from half its even thresholds."
created: 2026-10-27T16:48:27Z
updated: 2026-10-27T16:48:27Z
---

# The even-threshold immediate halving assertion is false — refutation

***

Premises: [[theory/models_computation/unit_return_trace/L8120_native_height_complex/_index|L8120]]. The uses are identified below.

The proposed statement is: for every even threshold profile \(Q\) with \(D>0\) and positive integral \(x=L^{-1}\mathbf1\), the stabilization of \(2\mathbf1\) equals \(Q/2\).

The following exact profile refutes it:

\[
 Q=(74,2,2,2,8,2,2,2,4,8,4,4,2,2,2,16,2,2,2,2,2,2,2,2,2,2),
\]

\[
 x=(19151,28727,43091,64637,24239,36359,54539,81809,61357,
 23009,17257,12943,19415,29123,43685,8191,12287,18431,
 27647,41471,62207,93311,139967,209951,314927,472391).
\]

Direct integer multiplication gives \(Lx=\mathbf1\) and
\(D=754810903>0\). Every coordinate of \(x\) is positive and odd. Legal stabilization gives

\[
 \operatorname{stab}(2\mathbf1)=
 (49,1,1,0,6,1,0,1,0,7,2,2,1,1,1,15,1,1,1,1,1,0,0,1,1,1).
\]

Its first coordinate is 49, whereas \(Q_0/2=37\). The retained witness includes the whole legal odometer and the difference from the proposed script \((x-\mathbf1)/2\). The verifier replays all firings, verifies balance and the stable bounds, and compares those exact vectors. Least action gives uniqueness as in [[theory/models_computation/unit_return_trace/L8120_native_height_complex/_index|L8120]].

Exactly one threshold is not dyadic: \(74=2\cdot37\). Thus this refutes the even-threshold statement, including any proof using only evenness, but does not refute its dyadic specialization. It is a positive integral unit return of a different threshold system, not a counterexample to the Collatz conjecture.

A separate descent difficulty remains even if a dyadic halving lemma could be proved. In a nonterminal positive odd unit cycle every \(x_i\ge3\), and
\(Q_i=3x_{i-1}/x_i+1/x_i\) gives
\(\prod_i Q_i/3^r=\prod_i(1+1/(3x_i))\le(10/9)^r\).
Consequently \(\prod_i(Q_i/2)/3^r\le(5/9)^r<1\). Halving the thresholds leaves the positive-conductor region, so the original stabilization theorem cannot simply be iterated there.


## Verification standing

Author-recorded mathematics. All exact finite checks are rerunnable from the retained evidence. They are not independent review; no unexamined paper is used as a premise.
