---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/coupled_operator/integrality_tests
title: Shared-source integrality and contour endpoint tests
desc: A split-source Bernoulli model has precise limits; an integer-periodic contour identity and polynomial endpoint counterexamples isolate the missing localized estimate.
tags: []
sources: []
created: 2026-10-26T15:30:00Z
updated: 2026-10-26T15:30:00Z
---

# Shared-source integrality and contour endpoint tests

These are author-recorded arguments for the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/localized_transfer|fixed-source
L528 sketch]]. The
[[theory/g2_divergence/L4270_orbit_resolvent_arc_trace/_index|local L2
right-limit argument supplies the analytic consumer]]. The contour
uses the exact dilation identity derived in the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/dilation_multipliers|source-preserving
dilation calculation]]. Formal H2 and real-affine examples are comparisons,
not integer orbits or premises excluding such orbits.

## The bounded-energy consumer and the sublinear-energy failure

Let a_t be a fixed bounded finite-alphabet sequence. The following
dominated-regularization consumer applies to sum a_t*s^t. If
|w_t^(j)|<=1, each weight sequence is absolutely summable,
and w_t^(j)->1 for each t, the regularized series converges to the fixed
coefficient distribution F: test against a smooth function and use its
summable Fourier coefficients. A bounded L2 subsequence on an arc has a
weak limit there; testing identifies it with F on that arc. For every
right limit, multiplication by exp(-i N_j theta) and Riemann-Lebesgue
then make its two-sided coefficient distribution vanish on the arc.
Its inside and outside Cauchy transforms continue to one another there.

If a finite-alphabet sequence were not eventually periodic, for every p
two equal length-p blocks would eventually encounter a first mismatch.
Shift to that mismatch and pass to simultaneous right limits. Their
negative halves agree and their symbols at zero differ. The common
outside Cauchy transform cannot have two analytic continuations. This
contradiction proves the consumer, using the elementary ingredients
re-derived in L4270.

This is not a quantitative prediction theorem. Replacing
the bounded energy by merely sublinear energy would be false for the
finite-alphabet consumer. A precise first test also retains formal H2 and
positive real drift. Start with periodic parity 110 and, for j>=2, change
its zero at N_j=3*2^j+2 into a one. Its odd runs are at most five, and
the starts of the length-five runs are cofinal pd times of depth five.
Its odd density is 2/3, so its prescribed positive real-affine heights
grow exponentially. Its parity series is

```text
(-1-s+s^2)/(1-s^3) - 2 sum_(j>=2) s^(N_j).
```

It is nonperiodic. On any closed arc avoiding the cube roots of unity its
local quadratic energy is O(1+log(1/(1-rho))): the first term is bounded
there, and Parseval bounds the second by a constant times
sum_j rho^(2N_j). Replacing 2^j by 2^(2^j) makes the growth bound
O(1+log log(1/(1-rho))) for rho sufficiently near one. These are formal
tapes and real-affine controls, not integer Collatz orbits. They show
exactly why a subgeneric energy bound alone does not replace the consumer's
boundedness hypothesis. No generic linear energy lower bound is available
from finite alphabet, formal H2, and real-affine divergence.

## Exact scope of a split-source Bernoulli model

A Bernoulli construction gives separate dyadic and real-affine
objects. It does not give a common fixed integer source.

Let the parity bits be independent Bernoulli(p), with
log(2)/log(3)<p<1, and let y be their inverse parity-vector point in Z_2.
The existence and uniqueness follow by lifting the unique parity-prefix
residue one bit at a time. Almost surely the tape is nonperiodic and its
2-adic states y_t are distinct. On a separate real line start at h_0=n>0
and apply the affine branch chosen by those bits. With
P_t=3^(O_t)/2^t,

```text
h_t=P_t (n + sum_(odd i<t) 2^i / 3^(O_(i+1))).
```

The strong law gives log P_t/t -> p log 3-log 2>0. The sum converges, so
these real heights have that positive exponential growth rate.

**H2.** Conditional on d_0=V, the first V bits are one, the next is zero,
and the later bits are independent. For h<=V the pd inequality is
automatic. The union probability of a later violation is bounded by

```text
sum_(h>=V+1) p^(V+floor(2h/3)+1)
    <= 2p^(V+1)/(1-p).
```

For sufficiently large V this is less than one. The depth-V pd event
has positive measure. Ergodicity of the Bernoulli shift supplies
cofinally many such times, and hence H2(V).

**Agreement certificates.** For t<u, agreement of the next k parity
symbols has probability at most p^k even when the blocks overlap:
expose them successively, so the bit at u+i must copy an earlier exposed
bit. For a summable union bound, group pairs by
their exact larger start u. With k(u)=ceil(3 log_(1/p) u), the chance
that some t<u has such an agreement is at most u*p^k(u)<=u^-2.
Borel-Cantelli gives the eventual logarithmic bound. For each
deterministic m in Z_2, comparison with its fixed parity
tail similarly bounds the probability of k-symbol agreement by p^k.
With k=ceil(2*log_(1/p)(t)) the probabilities are summable in t.
It holds simultaneously for any prescribed countable set of m, not
for all m in Z_2 after the sample is chosen. The pair bound also handles
the random source y_0 itself.

**Which identities hold.** On dyadic roots the model has the character
resolvent of y_t with source zeta^y. The separate real-affine series
B_rel=sum s^t exp(-z h_t) and its branch-signed series A_rel satisfy the
raw dilation and shifted-log identities, coefficient by coefficient.
They also have the formal pd restrictions and the displayed agreement
upper bounds. Their nonperiodic parity series fails every dominated
regularization with a bounded local L2 subsequence.
Thus those separately stated inputs cannot imply the desired conclusion.

**Which shared hypothesis fails.** The dyadic source is zeta^y, whereas
the radial source is exp(-n z). They are not the restrictions of one
monomial u^n. A concrete prefix starts from h_0=3 with prescribed bits
111. Its real heights are 3,5,8,25/2. Those three bits have dyadic source
residue 7 modulo 8, while the claimed ordinary source is 3 modulo 8.
Already at a primitive eighth root their forcing monomials differ by
absolute value two. Literal parity fails at h_2=8, and integer frequency
fails at h_3=25/2. These facts are checked exactly by the evidence entry point.

More generally, if zeta^y=zeta^n at every dyadic root, then y=n in Z_2.
Its entire parity tape and 2-adic orbit are the genuine orbit of that
integer n. There is no independent Bernoulli continuation left. Thus
the relaxed construction does not satisfy a common original
source, the exact spatial transfer operator, or literal holomorphic
projectors. The model is a barrier only after that
coupling has been discarded. It is not a counterexample to the
exact-source H2 trace implication.

One way to retain coupling is to keep
B(s,z+2pi*i)=B(s,z) and A(s,z)=B(s,z+pi*i), together with the one source
and analytic time coefficients. These identities do not prove that continuity
from non-dyadic angles is the only way to use integrality. The equality
of the dyadic source at all levels already pins the integer seed. No
classification of all analytic mechanisms is available here.

## A source-preserving contour in a period strip

This contour operation acts on the actual two-variable resolvent.
It retains the source, uses non-dyadic angles, and has an exact
phase identity that fails on the split-source model.

For odd a>=3, c=+1 or -1, put gamma=c/(a-1),

```text
H(s,z)=sum_t (-1)^(x_t) s^t exp(-(x_t+gamma)z),
D(s,z)=H(s,z)-H(s,a z),
tau=exp(-2pi*i*gamma),    L=2pi.
```

The exact original-source transfer identity gives

```text
D(s,z)=exp(-gamma z) *
  [ (2/s)(B(s,2z)-exp(-2nz)) - B(s,z)-exp(-c z)B(s,a z) ],
```

where B=F_n(s,exp(-z)). For a finite sum the parenthesized B(s,2z)
also retains the terminal monomial s^N exp(-2x_N z). No endpoint is
discarded.

Integer frequencies imply H(z+iL)=tau H(z). Since
(a-1)gamma=c is an integer, tau^a=tau and also D(z+iL)=tau D(z).
Integrating D(z)/z around a right-half-plane rectangle, then taking
its endpoints to zero and infinity, gives

```text
V(s) = log(a) A_n(s) - tau K(s),                         (C)
V(s) = integral_0^L D(s,i y) dy/y,
K(s) = integral_0^infinity D(s,x) dx/(x+iL).
```

Here A_n(s)=F_n(s,-1). For a=3, tau=-1, so V=log(3)A_n+K.

**Proof and bounds.** It suffices first to use one exponent X=x+gamma>0.
For D_X(z)=exp(-Xz)-exp(-aXz), the top horizontal side equals
tau D_X(x), and the two horizontal sides are
integral D_X(x)/x - tau integral D_X(x)/(x+iL). The left vertical side
is minus integral D_X(i y)/y. Frullani gives the first integral log a.
The right side vanishes. This proves (C) for each positive integer x.
Moreover

```text
kappa_X=integral_0^infinity D_X(x) dx/(x+iL),
|kappa_X| <= (1-1/a)/(L X).                             (K)
```

The bound follows from D_X(x)>=0 on the real ray and |x+iL|>=L.
For an actual orbit log(x_t+gamma)=O(t+1). The absolute vertical
integral of an individual atom is O(1+log(x_t+gamma)); its time-weighted
sum converges for |s|<1. Thus termwise integration extends (C) to the
resolvent. The radial exchanges also follow from the Frullani absolute
integral log a. These arguments handle the possible lack of a derivative
at z=0; no differentiability there is assumed.

For a divergent integer orbit, distinctness and (K) give

```text
sup_(rho<1) integral_circle |K(rho exp(i theta))|^2
   <= ((1-1/a)/L)^2 sum_(m>=1) (m+gamma)^(-2) < infinity. (H)
```

For 3x+1 the crude bound 1/54 suffices. For periodic signed or ternary
controls one instead uses their finite set of exponents and rational time
formula on an arc away from period roots; the distinctness estimate is
not applied to cycles.

**First tests.** Eighteen atom checks cover a,c=(3,1),(3,-1),(5,1) and
x=1,2,3,5,8,12 by independent radial and vertical quadrature. Both the
identity and bound pass. The coefficient proof applies to all complete
n_j=(4^j-1)/3 examples, and to the 110 prefixes x=8^k b-5, keeping their
source and endpoint. In the split-source sample h_3=25/2, X=13, so
D_X(z+2pi*i)=D_X(z), whereas the ternary integer formula needs its
negative. The exact period reduction fails there, as required.

The retained L4902 real-affine control from height 3 has this same initial
111 prefix, so this is also its literal coupling failure. The formal
L4901/L4902 objects satisfy the finite pair identity on their 2-adic
states, but their half-step right-limit obstruction prevents any bounded
local L2 regularization. They supply no shared positive monomial source for
the contour and dyadic objects. No passage to a finite positive completion
is used in these tests.

**Exact failure point after taking norms.** A bounded localized norm
of V would now suffice by (C)-(H). But that norm has not been bounded.
In fact the only gain established so far, an O(1/X) top-side correction,
does not distinguish integer heights. For arbitrary real X>0 the same
rectangle gives

```text
V_X=log a - C_X,
C_X=integral_0^infinity
   [ exp(-iLX)exp(-Xx) - exp(-iLaX)exp(-aXx) ] dx/(x+iL),
|C_X| <= (1+1/a)/(L X).                                (R)
```

Thus a branch-driven trajectory with exponential real growth has a
globally H2 correction as well. This relaxed identity is separately
checked at h=25/2. The exact common phase in (C) uses integrality;
replacing it by the modulus estimate (K) loses the distinction needed
for a proof. The still-missing term is the localized singular integral
V itself, including its correlations with the full dyadic projectors.
It is not controlled by an error of size 1/x_t.

**Post-mortem.** Rotating the contour is a valid fixed-source operation,
but the tested closure is false in the relaxed class. Keeping the exact
phase, instead of its absolute value, is outside that failed closure.
No sign or coercive estimate for those retained correlations is proved.
This does not justify a blanket rejection of non-dyadic analytic methods.

## Endpoint repairs and explicit polynomial counterexamples

### Periodicity and fixed total mass do not give an unweighted endpoint inequality

A natural repair is to supplement the scale energy by the genuine
periodicity and the known value F_n(s,1)=1/(1-s), bounded on the chosen
time arc. The corresponding source-independent functional inequality is
false even with zero total mass. Define integer-frequency polynomials

```text
f_L(u)=(1/L) sum_(j=1)^L (u^(2^j)-u^(2^j+1)).
```

They satisfy f_L(1)=0 and f_L(-1)=2. Their ternary gauged parity
transforms are

```text
H_L(z)=(1/L) sum_(j=1)^L
   [exp(-(2^j+1/2)z)+exp(-(2^j+3/2)z)].
```

They have the exact anti-periodicity H_L(z+2pi*i)=-H_L(z), and they
come from the same positive-integer polynomial f_L on both rays. For
every fixed dilation b>1, the Frullani Gram kernel is

```text
J_b(X,Y)=log(1+(b-1)^2 X Y/[b(X+Y)^2]).
```

For X=2^j+1/2 or 2^j+3/2 and analogous Y at level k, it is at most
C_b*2^(-|j-k|). Therefore

```text
integral_0^infinity |H_L(z)-H_L(bz)|^2 dz/z <= C_b/L.
```

The endpoint remains H_L(0)=2. This disproves an inequality bounding
that endpoint by a universal multiple of the scale energy and |f_L(1)|^2,
even with integer frequencies, exact periodicity, and zero total mass.

### Adding two multiplicatively independent scales still fails

The same example makes the sum of the b=2 and b=3 energies O(1/L).
Thus irrationality of log 2/log 3 does not remove the zero scale mode
needed here. The argument covers any fixed finite collection of scales.
The evidence entry point recomputes both energies at L=4,8,16,32,64 as a
first test; the kernel bound proves the limit.

These are not orbit resolvents and have no monomial forcing equation.
Consequently they refute these functional inequalities only. They do
not refute an estimate restricted to the exact source and all H2
constraints. Their purpose is to test the proposed repair before trying
to use it on the orbit.

### A logarithmic weight repairs the inequality but leaves an unproved input

The weighted Cauchy-Schwarz estimate already retained in
the parent dilation-multiplier page is valid for w(z)=(1+|log z|)^2 and, more
generally, when integral w^(-1) dz/z is finite. It can pay the endpoint.
What is unknown is the uniform upper bound of its right side for one
exact H2 orbit. The polynomial obstruction does not refute that
source-dependent upper bound; the branch-driven model does not satisfy
its common-source hypothesis. The displayed identities do not supply the
missing bound or a valid way to discard the logarithmic weight.

**Post-mortem of the repairs.** Integer periodicity plus the mass at 1
does not provide a source-free trace norm, and adding finitely many
scales still leaves the endpoint capacity defect. A successful repair
must use the exact forcing equation and the projectors inside the
quadratic estimate, rather than apply one of these unrestricted endpoint
inequalities after discarding them. This narrows the tested methods only.
