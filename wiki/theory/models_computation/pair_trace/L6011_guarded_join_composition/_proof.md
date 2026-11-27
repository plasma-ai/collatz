---
name: theory/models_computation/pair_trace/L6011_guarded_join_composition/_proof
desc: "Orbit alignment proves composition, and divisibility at the rational fixed point bounds repeated joins with bounded positive final source."
tags: []
sources: []
created: 2026-10-26T14:00:00Z
updated: 2026-10-26T14:00:00Z
---

# theory/models_computation/pair_trace/L6011_guarded_join_composition/_proof

***

Use \(T(x)=x/2\) at even integers and \((3x+1)/2\) at odd integers.
A literal word \(w\) with length \(N\), count \(O\), and carry
\(C_w\) has affine map \((3^O z+C_w)/2^N\). Suppose
\(T^N(z)=T^M(y)\) is an actual word pair \(w,v\). Its relative
clock is \(\theta=3^{P-O}2^{N-M}\), and its source map is

\[
 y=f(z)=\theta^{-1}z+
          \frac{2^M C_w-2^N C_v}{2^N3^P}.
\]

Write \(\theta=p/q>1\) in lowest terms. At any actual integral
instance, the intercept times \(p\) is \(py-qz\), an integer
\(d\). Thus \(f(z)=(qz+d)/p\). The same formula applies only
on the word pair's admissible source class; an affine identity does
not dispense with its branch conditions.

## Composition

Suppose \(T^{N_1}(z)=T^{M_1}(y)\) and
\(T^{N_2}(y)=T^{M_2}(u)\) are actual joins. On the orbit of
\(y\), compare times \(M_1,N_2\). If \(M_1\leq N_2\),
extend the first common point by the intervening actual suffix; if
\(N_2\leq M_1\), extend the second common point instead. Both
paths now end at the later point on this one orbit.

If \(a\) is the multiplier of the intervening suffix, it occurs
on both sides of the clock ratio. In either ordering it cancels,
leaving relative clock \(\theta_1\theta_2\). The resulting
source is \(f_2(f_1(z))\). All source and intermediate words
are actual by hypothesis, so this argument also proves full guarded
composition. It gives no admissibility claim for a source at which
either constituent guard fails.

## Repetition and integer height

Let the rational fixed point of \(f\) be \(z_*=a/b\), with
\(\gcd(a,b)=1\) and \(b>0\). For \(r\) admissible repetitions,

\[
 y-z_*=(q/p)^r(z-z_*),\qquad
 p^r(by-a)=q^r(bz-a).
\]

Since \(p,q\) are coprime and \(z,y\) are integers,
\(q^r\mid by-a\). If \(0<y\leq L\) and \(y\ne z_*\),
the nonzero integer on the left gives

\[
 q^r\leq |by-a|\leq bL+|a|.                            \tag{1}
\]

For \(q>1\), (1) bounds the number of repetitions. This argument
uses actual integer sources, not formal words or a measure on lifts.
When \(z_*<0\), it also gives \(y\geq q^r/b+z_*\).

If an integral fixed point admits the strict-clock pair, its orbit
has \(T^N(z_*)=T^M(z_*)\). The lengths must differ: equal lengths
from the same actual source have the same word and clock. The common
point is therefore periodic, and the source has a periodic tail.
It cannot be in a divergent tail class. The fixed-point exception
is real for signed controls: the \(3x-1\) inverse cycle
\(f(z)=(8z+5)/9\) fixes the positive integer 5 and has clock
\(9/8\) through every repetition.

## The numerator-one case

If \(q=1\), unique factorization in
\(\theta=3^{P-O}2^{N-M}\) gives \(P\geq O\) and \(N\geq M\).
Suppose two applications are admissible. The intermediate source
follows \(v\) in the first pair and \(w\) in the second. Uniqueness
of its parity sequence forces \(v\) to be the length-\(M\) prefix
of \(w\). Thus \(P\leq O\), hence \(P=O\). Strictness forces
\(N>M\), and the remaining \(N-M\) symbols of \(w\) are zero.

This exception allows bounded final sources under arbitrarily many
repetitions. For \(w=100,v=1\), the source map is \((z-1)/4\).
For every \(r\geq1\),

\[
 z=\frac{4^{r+1}-1}{3}
 \xrightarrow{\;1\,0^{2r}\;}2
 \xleftarrow{\;1\;}1,
 \qquad\theta=4^r.
\]

The competitor word stays fixed while the source word acquires a
longer halving tail. A numerator-one affine map without the prefix
condition cannot be applied twice merely by iterating its formula.

## Scope for a late supplier

For a fixed block of literal pairs, the composition proof supplies
one literal pair on its guarded source class. The preceding results
apply to repetitions of that block. They do not give a uniform bound
as the block changes or grows.

On a fixed divergent backbone with finite completion \(L\) and
incoming clocks tending to infinity, a global strict gain from a
repeated local pair has final source \(y\leq L\). For \(q>1\),
(1) bounds its repetition count, hence its local gain, while the
incoming backbone clock grows. For \(q=1\), repeated applications
have the prefix form above, so their final competitor uses the fixed
word \(v\), whose clock cannot exceed all late backbone clocks.
Thus a fixed periodic local rule cannot supply arbitrarily late gains
in this setting. An early application or a nonperiodic construction
is outside this conclusion. No all-start JOIN obstruction is proved.
