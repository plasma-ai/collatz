---
name: theory/models_computation/non_well_founded_loop_exclusion/L5370_scalar_driven_output_obstruction/_proof
desc: "Alternating-digit comparisons, critical limits, and a scalar projection exclude all positive driven rates."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5370_scalar_driven_output_obstruction/_proof

This is an author proof of the statement on the claim card. All digit
words below omit the leading unit. Rescale Z to assume Z(1)=1, absorbing
its original positive value into k0,k1,c. The additive constant y1 has
no effect on comparisons. If k0=k1=c=0 the result is immediate, so in
the growth arguments suppose at least one of them is positive.

For a word w, Z(w)=f^z t^o, where z,o are its zero and one counts, and

    H(w)-y1 = sum_(positions j) k_(w_j) Z(w_1...w_(j-1)) + c Z(w).

All terms on the right are nonnegative.

## Two exact odd comparisons

For each integer k>=2 put m=(4^k-1)/3. The comparison 2m+1 -> 3m+2
has input word (01)^(k-1)1 and output word 0^(2k-1)1. Their respective
zero/one counts are (k-1,k) and (2k-1,1).

For m=4(4^k-1)/3, the comparison has input word (01)^(k-1)001 and
output word 1^(2k)0. The counts are (k+1,k) and (1,2k). Both are
actual odd shortcut steps at integers greater than one. Their input
values satisfy

    H(input)-y1 <= C k max(1,ft)^k,

for a fixed C depending only on the coefficients: the prefix products
in the alternating part are powers of ft times fixed factors, and the
last at most three digits contribute only fixed additional factors.

## 1. Unequal expanding rates are impossible

Suppose f>max(1,t). On the first family's output, a positive k0
contributes at least k0*f^(2k-2), a positive k1 contributes
k1*f^(2k-1), or a positive c contributes c*t*f^(2k-1).
Thus H(output)-y1 >= C' f^(2k) for some C'>0. Since
f^2>max(1,ft), this contradicts the input upper bound and weak odd
descent for large k.

Similarly, if t>max(1,f), the second output gives a lower bound
C' t^(2k): use its late one when k1>0, its final zero when k0>0,
or its final scalar product when c>0. Since t^2>max(1,ft), this is
again impossible. Hence an expanding pair must have f=t=lambda>1.

## 2. Equal expanding rates are impossible

For f=t=lambda>1, every word of length L has

    H(w)-y1 <= C lambda^L.

If c>0 there is also a uniform positive lower bound of that order.
Otherwise choose b with kb>0; every word ending in b has
H(w)-y1 >= kb lambda^(L-1).

Choose an integer m>=2 so that m-1 has final bit b when that bit is
needed. For arbitrarily large k the integers

    n_j=3^j 2^(k-j)m-1, 0<=j<=k,

form k consecutive odd shortcut steps, with all inputs greater than
one. The final integer has the required bit because 3^k is odd. Its
word length is k log2(3)+O(1), while the initial word length is k+O(1).
The preceding upper and lower bounds contradict H(n_k)<=H(n_0).

It follows that f,t<=1, unless all observable coefficients were zero.

## 3. Both rates strictly below one

When f,t<1, the accumulator increments along an infinite binary
extension are bounded by a constant times max(f,t)^j. Their sum
therefore defines a continuous boundary function phi on binary
sequence space, uniformly in the sequence. The scalar Z tends to zero
uniformly, so H has the same boundary function.

On real mantissas with unique binary coding, weak odd descent induces
phi(theta+log2(3/2))<=phi(theta), with theta=log2(mantissa). The
exceptional coding and cut points form a countable set. Integrating
with respect to rotation-invariant Lebesgue measure makes this an
equality almost everywhere. Irrationality of log2(3/2), followed by
Fourier coefficients, makes the boundary function constant almost
everywhere. Continuity on sequence space and density of unambiguous
mantissas in every binary cylinder make it a constant L everywhere.

Continue any finite word by zeros. Summing that geometric tail gives

    Y(n) + k0 Z(n)/(1-f) = L,
    H(n) = L + d Z(n), d=c-k0/(1-f).

The even inequality gives d<=0. The odd step 3->5 has scalar states
t and ft, so its inequality gives d*t*(f-1)<=0 and hence d>=0.
Thus d=0 and H is constant.

## 4. One critical rate

Suppose f=1 and t<1. The first family's input values H(input)-y1
are bounded uniformly in k: their alternating prefix products decay
geometrically. Its output contributes (2k-1)k0, so k0=0.
Consequently H depends only on the number o of one digits:

    H(n)=y1+k1/(1-t)+d t^o, d=c-k1/(1-t).

The first comparison, with one-counts k and 1, forces d<=0.
The second, with one-counts k and 2k, forces d>=0. Hence d=0.

If t=1 and f<1, the second family's bounded input and its long run
of output ones force k1=0. Then H(n)=y1+k0/(1-f)+d f^z.
The even inequality gives d<=0, and the step 3->5, with zero-counts
0 and 1, gives d>=0. Again H is constant.

## 5. Both rates equal one

Now H(n)=y1+c+k0*z+k1*o. The two integer families imply respectively
k0<=k1 and k1<=k0 by letting k tend to infinity. Thus k0=k1.
The step 3->5 adds one zero digit and leaves the one count unchanged,
so k0<=0. Nonnegativity gives k0=k1=0. This completes all positive
pairs f,t and proves the scalar statement.

## 6. The matrix projection

The coefficient conditions here are F,T,A,B,C>=0, a>0, r>=0 nonzero,
positive binary row sums, and the entrywise comparisons

    AF>=FA, BF>=TA, CF>=FB, AT>=TB, BT>=FC, CT>=TC;
    Aa>=Ta, Ba>=F^2a, Ca>=TFa;
    e=rF-r>=0, o=rT-rC>=0.

Suppose F=((P,u),(0,f)), T=((Q,v),(0,t)) and r=(ell,c), with
ell P=ell Q=ell. For the canonical state X(n), put

    Y(n)=ell X_top(n), Z(n)=X_bottom(n),
    k0=ell u, k1=ell v.

These satisfy exactly the scalar recurrences and nonnegativity
hypotheses above. The weak certificate gives the two integer
inequalities by canonical normalization, so H=rX is constant. If
either dynamic row were nonzero and nonnegative, its product with
every positive canonical state would be positive. That would give a
strict comparison on the corresponding parity, a contradiction.

For the stated permutation family, the even row restricts to
ell P-ell>=0 in the top coordinates. Its coordinate sum is zero,
because P is a permutation, so ell P=ell. When P is one cycle,
ell is constant on every top coordinate. Every permutation Q
therefore also fixes ell. No condition on the ternary matrices beyond
the certificate's original comparisons has been added.

The proof uses exact positive integers and the 3x+1 odd comparisons.
It is a certificate-class obstruction; it supplies no cycle exclusion
for 3x+1 or either native control map.
