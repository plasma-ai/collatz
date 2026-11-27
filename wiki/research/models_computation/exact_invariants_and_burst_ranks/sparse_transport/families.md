---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/families
title: "Compatible exponential families and moving centers"
desc: "Exact sparse layers, countable valuation tails, fixed-center source decay, and the scope of the moving-center obstruction."
tags: []
sources: []
created: 2026-10-26T12:31:46Z
updated: 2026-10-26T12:31:46Z
---

# Compatible exponential families and moving centers

***

These author-recorded calculations supply the arithmetic representation in
the [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/_index|global source sketch]].
They do not prove its all-depth occupation estimate.

## The first complete bursts and the tail center

For odd r>=3 the source (r,1) has first endpoint n_1=(3^r-1)/2 and

\[
Q(r,1)=\left(1,\frac{3^r+1}{4}\right),\qquad
n_2=\frac{3^{r+1}-1}{2^{e+2}},\quad e=v_2(r+1)\ge1.
\tag{1}
\]

Indeed v_2(3^r-1)=1, v_2(3^r+1)=2, and
v_2(3^(r+1)-1)=2+v_2(r+1). Write r+1=2^e m, m odd, and
c_e=1-2^(e+2). There is a unique odd binary integer mu_e with
3^(2^e mu_e)=c_e, and

\[
v_2(n_2+1)=v_2(m-\mu_e).
\tag{2}
\]

Also v_3(n_2+1)=v_3(2^(e+2)-1) whenever r+1 exceeds that latter
valuation. Smaller exponents must be checked separately.

For completeness, the binary center rule follows by lifting one bit at
a time: v_2(9^(2^k)-1)=k+3, by induction from repeated squaring.
Thus y to 9^y maps the binary integers bijectively to 1+8Z_2 and
preserves valuations with a shift of three. On the parity class
x in epsilon+2Z_2, for c=3^epsilon mod 8 there is a unique x_* with
3^x_*=c and

\[
v_2(3^x-c)=2+v_2(x-x_*).
\tag{3}
\]

Applying the same lifting to 3^(2^e) gives (2). Its exponent mu_e is
odd because c_e-1 has exact valuation e+2.

Let rho_K be the least positive residue of mu_e modulo 2^K. It is
odd and nondecreasing as K increases. The exact source mass on the
class r=2^e(rho_K+2^K h)-1, h>=0, is

\[
\frac{2^{1-2^e\rho_K}}{1-2^{-2^{e+K}}}.
\tag{4}
\]

It is an upper bound if finitely many inadmissible small r are removed.
The residues rho_K tend to infinity. Otherwise they stabilize at an
ordinary positive integer m, forcing 3^(2^e m)=1-2^(e+2), which is
impossible by real positivity. Hence (4) tends to zero for this fixed
center. This is a source-specific tail estimate, not Haar averaging.

Uniformity over arbitrary moving centers is false. Fix odd r_0>0 and
take c_K=3^r_0-2^(K+2)<0 for sufficiently large K. Its binary logarithm
center x_K satisfies v_2(r_0-x_K)=K. Thus changing negative centers
can retain the same positive source modulo arbitrarily high powers of
two. This construction does not assert a legal sequence of consecutive
Collatz constants; actual path compatibility remains additional input.

## Symbolic closure and least atoms

A family (A 3^(r+P)+B)/2^d, restricted to its exact legal exponent
classes, transforms under the shortcut letters as

\[
\text{odd: }\frac{A3^{r+P+1}+3B+2^d}{2^{d+1}},\qquad
\text{even: }\frac{A3^{r+P}+B}{2^{d+1}}.
\tag{5}
\]

Taking A=v includes every primitive source unit. Finite word prefixes
are decided by finite residue refinements. A complete burst can have
countably many valuation classes, already because e=v_2(r+1) is
unbounded. A finite partition therefore has unresolved tail leaves;
these leaves are part of the source and cannot be discarded.

For an exponent class j=j_0 mod P with least positive allowed j_0,
its exact mass on the v ray is 2^-j_0 v^-2/(1-2^-P). The least atom
has fraction 1-2^-P of that mass. This is a burden on a bound, not a
proof that class-uniform estimates are impossible.

Distinct positive integers have the same first L shortcut parities
exactly when they agree modulo 2^L; this follows inductively because
the odd slope numerator is invertible modulo every power of two.
For f(r)=(3^r-1)/2 and distinct odd exponents, the common-prefix
length is 1+v_2(r-r'). A smaller exponent shares at most
1+floor(log_2(r-1)) letters with r. There is no such bound for larger
exponents: f(3) and f(3+2^K) share K+1 letters for every K>=2.
Thus a claim that an arbitrary class's available precision ends at the
least exponent's bitlength would be false. Nor does this calculation
terminate the symbolic hierarchy after any fixed number of layers.

The canonical integer representatives 2^j v-1 grow by a factor greater
than 2^P when j increases by P. They need not grow by 3^P: at
j=3,v=1,P=2 the ratio is 31/7<9. The endpoint family f(r), in
contrast, has ratio greater than 3^P. Source mass and endpoint size
are different quantities.

## Three compatible induced core layers

With R_* as in
[[theory/models_computation/sparse_transport/L5151_core_return_clock/_index|L5151]],
the following formulas hold on nested, actual exponent classes:

| Layer | Parameter condition | Core state |
|---|---|---|
| 1 | r=5 mod 32 | (2,(3^(r+1)+7)/32) |
| 2 | r=5 mod 512 | (3,(3^(r+3)+95)/512) |
| 3 | r=5 mod 16384 | (4,(3^(r+6)+3077)/16384) |

All have r>=5. L5151 proves layer 1, whose Q time lag is two.
For layer 2, put V=(3^(r+1)+7)/32. Since (2,V) is in D, its next
odd endpoint is (9V-1)/2=(3^(r+3)+31)/64. Its value plus one is
(3^(r+3)+95)/64. On r=5 mod 512, the numerator divided by 512
is 1 mod 4: this holds at r=5, giving 13, and is preserved because
3^512=1 mod 2048. It is prime to 3. Its address is therefore the
stated D state, with no further reassignment and with lag one.

For layer 3 the next odd endpoint is
(3^(r+6)+2053)/1024, whose value plus one has numerator
3^(r+6)+3077. Dividing that numerator by 16384 gives 3 mod 4 on
r=5 mod 16384: it is 11 at r=5, and
3^16384=1 mod 65536 preserves the residue. It is prime to 3, so its
address is the stated D state, again with lag one. Each stated modular
power identity follows from the same repeated-squaring valuation rule.

The least exponent r=5 remains in all three classes; its initial mass
2^-5 is never replaced by the reciprocal class modulus. The formulas
are not extrapolated to a fourth or arbitrary layer. The missing
estimate must retain the actual parameter conditions beyond these
tested layers and include every primitive v.

## Actual orbit centers and the failed height supplier

For a literal shortcut prefix of length t, odd count q_t and integer
carry B_t>=0,

\[
2^t n_t=3^{q_t}n_0+B_t,\qquad
\theta_t=-B_t/3^{q_t},\qquad
n_0-\theta_t=2^t n_t/3^{q_t}.
\tag{6}
\]

An even letter leaves theta unchanged; an odd letter changes it to
theta_t-2^t/3^(q_t+1). The centers are real nonpositive and
nonincreasing, while v_2(n_0-theta_t)=t+v_2(n_t) tends to infinity.
For q_t>0, B_t is prime to 3, so the displayed denominator is reduced.

This compatibility alone does not give escape of a positive atom. On
the actual 1,2 cycle, theta_(2k)=1-(4/3)^k. On the 5x+1 shortcut
cycle through 13, theta_(7k)=13(1-(128/125)^k). Both satisfy the
corresponding literal center recurrence. The first source is killed
in the intended problem; the second is a genuine control cycle.

If B_t<=H and n_0<=M, positivity implies 2^t<=3^q_t M+H.
Taking H equal to the actual carry gives no improvement over n_t>=1.
A smaller uniform carry supplier for nonabsorbed 3x+1 paths is open.
Monotonic real centers, negative constants, or denominator normalization
alone do not supply it.
