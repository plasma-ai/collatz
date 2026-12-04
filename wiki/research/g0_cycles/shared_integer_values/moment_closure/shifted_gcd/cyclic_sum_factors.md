---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/cyclic_sum_factors
desc: "Exact compressed cyclic sums, a primitive obstruction to uniform power saving, and the remaining full-divisor and switching gaps."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:48:47Z
---

# research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/cyclic_sum_factors

The [[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|exact cyclic normalization]] supplies the target interface. The global inequality remains open.

## Compression and necessary size


**Standing: exact identity at author standing, with a qualified size estimate.**

Let H=gcd_j(e_j-1)>=2, e_j=1+H*k_j, M=2^H-1,
E=sum e_j, K=length, E_j=sum_(l<j)e_l, and
s=sum k_j=(E-K)/H. Assume positive closure D>0 and put

    t_j=(2^(H*k_j)-1)/M,
    N=sum_j 3^(K-1-j)*2^E_j*t_j,
    D=2^E-3^K.

Composition of V -> (3V+t_j)/2^e_j gives V_0=N/D. Expanding each
t_j as a geometric sum gives exactly s terms of the form
3^(K-1-j)*2^(E_j+iH), with 0<=i<k_j.
For the literal affine numerator W,

    2M*N=W+D,      V=(x+1)/(2M).

The closure denominator d=D/gcd(D,N) is the common denominator of
the V_i. Since D is prime to six and every rotated numerator obeys
the exact row, a phase's common divisor is preserved around the
whole word. Thus d*V_i are ordinary integers at every phase. This
uses closure, not arbitrary forward integrality of one unrelated row.
L2731 then gives G/(2q)=M/d, including the possible gcd(M,d).

Failure is precisely

    gcd(D,N)>D/M,
    log2 gcd(D,N)>log2 D-log2 M>log2 D-H.

The inequality H/E<=0.37/s in a proposed bit-count bound is not supplied by
log2(3)<E/K<2. In fact

    (1-1/log2(3))/s < H/E < 1/(2s).

The lower endpoint is approximately 0.36907/s, not an upper bound.
The retained denominator-47 control (1,1,1,4) has H=3, E=7, s=1,
minimum 65/47>1, and H/E=3/7>0.37. The denominator-13 control has
H/E=3/8>0.37 as well. These refute the proposed numerical input;
they are not failure cycles, so they do not independently refute a
necessary condition whose domain is actual failures only.

With the explicitly qualified L328/Rhin lower bound on D, the supported
asymptotic necessity is

    log2 gcd(D,N) > E*(1-1/(2s))-14*log2 K-O(1).

This does not supply a uniform 62 percent bound at every s and size.
For s>=2 its leading coefficient is at least 3/4, but the error
and the L328 qualification remain. The exact D/M threshold above
is unconditional and is the preferred closing statement.

Exact controls in L10134 evidence:

| word | H | D | N | d | minimum | G |
| --- | --- | --- | --- | --- | --- | --- |
| (1,1,3) | 2 | 5 | 4 | 5 | 19/5 | 6 |
| (1,1,1,1,4) | 3 | 13 | 16 | 13 | 211/13 | 14 |
| (1,1,1,4) | 3 | 47 | 8 | 47 | 65/47 | 14 |

## Scope of the proposed S-unit input

**Standing: published connection identified; only an exceptional-set
reduction is justified. No fixed-s exclusion is proved here.**

The proposed source is Aaron Levin, *Greatest common divisors
and Vojta's conjecture for blowups of algebraic tori*, Inventiones
Mathematicae 215 (2019), 493-533,
[publisher record](https://link.springer.com/article/10.1007/s00222-018-0831-z).
The proof is not reconstructed here; this is a conditional research
connection. The author's primary
[conference slides, page 45](https://www.math.columbia.edu/~goldfeld/JNT-ALevin.pdf#page=45)
state the result: coprime polynomials, not both zero at the
origin, evaluated in a fixed finitely generated torus subgroup have
generalized logarithmic gcd bounded by epsilon times maximum coordinate
height outside a finite union of proper subtorus translates. The slides'
page 32 defines the gcd with nonnegative local contributions, including
the archimedean place. The source statement was checked in the author
exposition on 2026-10-28; the published proof was not examined. No source
theorem is promoted or used as an unconditional premise for a new
exclusion here.

Here is the actual conditional application, with the height bookkeeping
included. Set

    u_0=2^E/3^K,
    u_(j,i)=2^(E_j+iH)/3^(j+1),    0<=i<k_j.

There are s+1 coordinates, all in the fixed group of positive {2,3}-units.
Take f=X_0-1 and g=sum_(l=1)^s X_l. They are coprime, f(0)=-1,
f(u)=D/3^K and g(u)=N/3^K. Each coordinate height is at most E*log 2:
its two-adic numerator exponent is below E, and its three-adic
denominator exponent is at most K, with K*log 3<E*log 2.
At primes other than 2 and 3 the generalized gcd contributes exactly
log gcd(D,N); all remaining contributions are nonnegative. Hence,
outside the proposed theorem's Z_s,

    log gcd(D,N) < epsilon*E*log 2.

For fixed s, epsilon=1/4 contradicts the repaired necessary estimate
for sufficiently large E, **with that estimate's L328 qualification**.
There are then at most finitely many failing words outside Z_s.
If that qualification is to be removed, a separate proved or explicitly
consumed lower bound log D=E log 2-o(E) is still needed. The gcd theorem
alone has not supplied it here.

Two further limits matter. The statement does not classify Z_s exactly
as the families where restricted f and g share a factor; an exact
classification is unproved here. Nor does it exclude
the actual words from Z_s. Even fixed-s finiteness outside that set
does not solve fixed s until the exceptional families are handled.
The constants and exceptional sets depend on s. No theorem uniform in
the growing number of coordinates has been imported.

## Structural cancellation and the exact residual divisor

[[theory/g0_cycles/shifted_gcd/L10134_primitive_cyclic_gcd_factors/_index|Primitive periodic-source sums]] refute every
uniform fixed power saving: with H=2 and minimum at least 49/20,
log gcd(D,N)/log D tends to one. The words are primitive even though
their coefficient sequences split into two shorter-period sources.
Their reduced denominator stays at least five, so they do not refute
G<=2q. Removing a genuine common geometric factor F leaves exactly
gcd(D,N)=F*gcd(D/F,N/F), retaining multiplicities. One unit defect
destroys the displayed factor; multiple defects form a sum of units,
whose coprimality is not established. The transported common-coast
controls lie below the ordinary height floor, so they do not rule out
a bound that uses the full ordinary domain.

The next exact gap is a decomposition or whole-divisor argument for
the residual coefficient sum of arbitrary allowed words, coupled to
their ordinary phase floors. The completed first test is the
single-defect calculation in L10134. No classification of arbitrary
coefficient decompositions or multiple-defect exclusion is claimed.

## Full-radius zero sources and switching

[[theory/g0_cycles/shifted_gcd/L10135_periodic_zero_source_extension/_index|The exact periodic-residue recursion]] gives
k_(r+1)=(PQ)^(-1)*k_r modulo q and an extra matching length determined
by v2(k_r). Constant contexts have no outgoing zero edge at any radius;
the same holds for positive-closing periodic references with
1<q<2^421. A nonordinary source cannot follow a second complete copy
after its prescribed repetitions. It can switch to another allowed
letter, so these results leave arbitrary same-radius switching open.
The q=1 case has k=0 and remains precisely the original D|K*S
closing obligation. Changed-constant controls retain an actual
zero-to-zero edge and positive next carries, so neither is excluded
by the slope identities alone.

For selected-root refinement, the
[[theory/g0_cycles/shifted_gcd/L10127_common_coast_discrepancy_norms/_index|pair counterexamples]]
at 00011 modulo seven and 0^21 11 modulo forty-nine already have
P_11=1 despite vanishing one-letter sums. Later seven-adic two-B
words with unequal positive zero gaps have no BB, but their shorter
B A^j B context occurs exactly once and has a unit weight. Repeated
context subdivision therefore supplies no general vanishing theorem.
The live missing input is joint control of the nonzero correlation
and the entire divisor, not its marginals alone.

## Standing and controls

The exact target D/gcd(D,N)>=2^H-1 remains open. The cyclic
normalization and the two local constructions are author-recorded;
the S-unit paragraph is a conditional connection with explicit
literature and logarithm qualifications. The finite compressed-word
census supplies no uniform gcd inequality; its proposed power-saving
repair is refuted by L10134. The literal denominator-5,13,47 and
59 controls remain compatible with the target. The nonclosed
169->32->48->72->108->162->243 prefix is not used as a cycle.
No sign-independent or multiplier-independent cycle exclusion is
claimed. Ordinary integrality requires all adjacent rows and the
full closing equation of one sequence, not just rational closure or
every condition from a fixed finite prime list.
