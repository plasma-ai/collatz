---
name: theory/g0_cycles/L2319_wide_height_scaled_margin/_proof
desc: "Wide original coefficient forms have a real lower bound retaining their full coefficient scale."
tags: []
sources: []
created: 2026-10-27T16:52:22Z
updated: 2026-10-27T16:52:22Z
---

# theory/g0_cycles/L2319_wide_height_scaled_margin/_proof

This is the argument for [[theory/g0_cycles/L2319_wide_height_scaled_margin/_index|L2319]]. Standing is author-recorded only.

## Hypotheses and bound

Take a literal positive 3x+1 rational cycle, the original coefficient
families defined in the [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/_index|block-source formulation]],
and r>=1 such that distinct logarithmic state ratios have magnitude
greater than 2^-r. A sufficient condition is
delta_K-(E-K*log2(3))>2^-r, where delta_K=min_(0<q<K)||q*log2(3)||.
This follows from the positive correction identity L2316. No residue
tail or norm conclusion is assumed.


Let H be maximum ACTIVE height, B=max |c_i| for the actual vector, and
r>=1 with |log2(x_i/x_j)|>2^(-r) for all distinct labels. For an ordinary pair the phase bound gives the required raw
separation directly. For a canonical or bounded member with active
height spread greater than r+7, the following strengthened form of the
real-size inequality holds:

```text
|Z| >= B*2^(H-r-6).                                  (W)
```

For distinct triangle heights h1<h2<h3, put a=h2-h1,b=h3-h2,
g=2^gcd(a,b)-1, and C3=2^b(2^a-1)/g. Up to sign the triangle is

```text
[(2^b-1)x1-(2^(a+b)-1)x2+(2^(a+b)-2^b)x3]/g.
```

Its middle coefficient has magnitude less than 2C3. If b>=4,
T>=(3/4)C3*x3 and C3>=16. The attached pair has magnitude <x3,
so |qT+pP|>=(1/2)|q|C3*x3. The combined coefficient supremum is
at most 3|q|C3. If b<=3 then a>=r+5. Set beta=2^(-r-2).
The phase bound gives x3-x2>beta*x3 and

```text
T>(2^b/g)(2^a*beta-1)*x3 >= (7/8)C3*beta*x3.
```

Here C3*beta>7, so after paying |pP|<3*x3, the result is still
at least (3/7)|q|C3*beta*x3; the weaker constant 1/4 suffices.
Together with B<=3|q|C3 this gives (W), with room in its constant.
For distinct heights the attached new label is external. The two untouched
triangle coefficients are coprime; a common divisor of the combined
coefficients divides both p and q. Thus the actual combined gcd is one.

If the triangle degenerates, either the active heights all agree or the
form is a sum of two same-height pairs at different heights. In the latter
case the high pair has the phase separation 2^(H-r-1), the lower pair is
too small to cancel half of it when the height gap exceeds r+7, and B<=3.
All-equal fallback triangles and their corrections have one active height.
Zeros and inactive labels are not discarded in making this classification.


For an ordinary pair, if its heights differ by at least two, its absolute
value exceeds 2^(H-1). Otherwise use
|x-y|>=min(x,y)*ln(2)*|log2(x/y)| and min(x,y)>=2^(H-1),
which gives |x-y|>2^(H-r-2). Its coefficient supremum is one.

The coefficient factor is essential: it cancels the size of a cluster's
integer leading numerator when bounding whole-partition content. A raw
real bound without that factor does not justify the same conclusion.
Exact finite tests certify r=15 at (K,E)=(15601,24727), and r=18 at
(190537,301994), using directed logarithm intervals and integer checks.
On the first retained word all 23935 wide members of the declared 24000
canonical and attached bounded samples pass the stronger exponent H-r-5.
This does not specify the asymptotic constants in L2320.
