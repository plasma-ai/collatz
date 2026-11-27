---
name: theory/g0_cycles/shifted_gcd/L11912_native_coast_embedding/_proof
title: "Proof: Native odd-map embedding of the binary coasts"
desc: "An ordinary binary cycle at odd offset d gives an exact positive cycle of the native odd 3x+d map."
tags: []
sources: []
created: 2026-10-29T10:33:42Z
updated: 2026-10-29T10:33:42Z
---

# Proof: Native odd-map embedding of the binary coasts

***

Let d be any positive odd integer. Suppose the positive ordinary cyclic
phases z_i have exact valuations 422+x_i, x_i in {0,1}, and satisfy

\[
z_{i+1}=3^{266+x_i}z_i/2^{422+x_i}+d.
\]

Put H=156 and M=2^H-1, and define

\[
y_i=M z_i/2^H-d.
\]

These are integers and odd, since z_i/2^H is even. With
alpha=3^266/2^422>2/3, the minimum phase satisfies
z_min>=alpha*z_min+d, hence z_min>=d/(1-alpha)>3d.
Since H>=2, every y_i is positive.

For one letter let r=266+x_i and write z_i=2^(r+H)o with o odd.
Then y_i+d=M*2^r*o. Through r-1 successive odd steps with exponent one,

\[
y^{(j)}+d=M3^j2^{r-j}o,\qquad 0\le j\le r-1.
\]

For j<r-1 the numerator 3*y^(j)+d has valuation exactly one: its
first summand M*3^(j+1)*2^(r-j)*o is divisible by four, whereas 2d
has valuation one. The displayed expression also keeps every intermediate
odd value positive. At the last step,

\[
3y^{(r-1)}+d
 =2(M3^ro-d)
 =2^{H+1}\left(Mz_{i+1}/2^H-d\right)
 =2^{157}y_{i+1}.
\]

The last factor is odd, so the final exponent is exactly 157. Thus the
macro letter has exponent spelling 1^(r-1),157 and ends at precisely the
next boundary value. Cyclic closure of the z_i gives cyclic closure of
the native odd map y -> (3y+d)/2^v2(3y+d). Every boundary y_i is -d
modulo M. This proves the embedding, without a converse claim for arbitrary
cycles having the same coast lengths.

For d=1, all boundary values exceed one: z_i>=2^422 gives
y_i>=M*2^266-1>1. Therefore an ordinary cycle at offset one in this
binary slice would give a nontrivial positive ordinary Collatz cycle,
with blocks 1^265,157 or 1^266,157 and the stated boundary congruence.
The Collatz conjecture implies exclusion of this class. The embedding
itself does not exclude it, and does not prove the converse from this
offset-one exclusion to exclusion at K/5.

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/fixed_source_scope|fixed-source scope analysis distinguishes these implications and the stronger auxiliary floors]].
