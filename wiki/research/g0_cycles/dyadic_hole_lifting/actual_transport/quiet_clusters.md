---
name: research/g0_cycles/dyadic_hole_lifting/actual_transport/quiet_clusters
desc: "Quiet descent, actual pair projections and higher-coefficient reductions for separated canonical clusters."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-04T04:12:38Z
---

# research/g0_cycles/dyadic_hole_lifting/actual_transport/quiet_clusters

***

Standing: author deductions. Probability conclusions retain the exact
global carrier/type premises of the carrier/quietness interface. The LOW input remains
conditional on its stated S-unit hypotheses. No integer supplier or
independently reviewed theorem is asserted.

[[theory/g0_cycles/L10886_quiet_lowest_slope_descent/_index|L10886 records the deterministic descent]].
The [[research/g0_cycles/dyadic_hole_lifting/actual_transport/retained_interfaces|retained interfaces]] state the
separate H/H and probability inputs and give the repunit and synchronization
lemmas in full. Use [[research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions|the actual BOD conventions]].

Sections 1 and 2 are on [[theory/g0_cycles/L10886_quiet_lowest_slope_descent/_proof|the proof page of L10886]], with their numbers: section 1 sets the notation and states the quiet bound (Q) and the denominator bound (I). Section 2 proves that a bounded lowest slope (BL) forces every higher cluster slope to vanish (DESC), and then gives (BOTTOM) for an initial lowest cluster.

## 3. Every high ordinary-pair cancellation projects

For two ordinary pairs, (BL) is automatic: each actual |u|<=1/2, the
sum of absolute combined coefficients is at most two, and mu_i<=8mu_b
for i<=b. Thus B_0=16 suffices. Higher slopes vanish on the quiet event.

### 3.1 Two upper endpoints

Let T1=x_b-x_a, T2=x_d-x_c, a<b, c<d, orient b<=d, and suppose

    u1 mu_b=u2 mu_d.

Writing r=d-b, F=S_d-S_b, P_w=3^r/2^F gives

    u1=P_w u2,  s1=s2+F>=F+1.

The actual pair divisibility makes x_a and x_b congruent modulo
2^(F+1). A literal odd valuation word of total exponent F is one
residue class modulo that power, so the actual lower word from a to
a+r is precisely the word from b to d. Its full affine constant is
the same. Consequently

    Z=u2 (x_c-x_(a+r)).                                  (P2)

This is a unit multiple of an ORIGINAL ordinary pair. A nonzero actual
gap of modulus below two has N(Z)<1, so the pair is strict. Coincident
projected labels give zero. The extra binary digit s2>=1 is retained.

### 3.2 Three upper labels

There is one further configuration: T1=x_e-x_b lies wholly in a higher
cluster and T2=x_d-x_c crosses from the lowest cluster. Its zero slope is

    u1(mu_e-mu_b)=u2 mu_d.                               (P3s)

The integer 3^n-2^F, n=e-b, F=S_e-S_b, is prime to six. Therefore (P3s)
forces |3^n-2^F|=1. In the BOD alphabet F=n mod2, and the only solution
is n=F=1. Here is an elementary all-length proof:

* For odd n,F, F>=3 gives residue 3 modulo 8, not +/-1. F=1 forces n=1.
* For even n,F, F=2 gives no solution. For F>=4 the sign must be +1.
  Factoring (3^(n/2)-1)(3^(n/2)+1)=2^F forces the two factors to be
  2 and 4, whence n=2,F=3, contrary to parity.

Thus e=b+1, its exponent is one, and T1=(x_b+1)/2. Put P_w=mu_d/mu_b.
Equation (P3s) says u1/(2u2)=P_w.

If d>=b, the actual binary valuations give s1+1=s2+F. Since
v2(x_b+1)=s1+1, all steps from b to d are ones: the first F steps
are forced to be ones, and n<=F. The transport preserves the shift
x+1. Hence

    Z=u2(x_c+1).

Both x_d+1 and x_d-x_c have exact binary valuation s2. Their difference
x_c+1 has valuation at least s2+1>=2; hence the actual edge at c has
exponent one. Therefore Z=2u2(x_(c+1)-x_c), again an original-pair
projection with a unit scalar.

If d<b, put r=b-d,F=S_b-S_d. Now s2=s1+F+1. The pair x_d-x_c
forces the actual word from c to c+r to equal that from d to b. The
full affine identity gives

    Z=(u1/2)(x_(c+r)+1).

Both x_b+1 and x_b-x_(c+r) have valuation s1+1, so the edge at c+r
has exponent one. Thus Z=u1(x_(c+r+1)-x_(c+r)). No intercept is dropped.

### 3.3 Coverage of pairs

A cluster containing only one active endpoint cannot have zero slope.
A cluster containing both endpoints of just one pair cannot either,
since a nonempty multiplier 3^n/2^F is not one. With at most four
active labels and at least one in the lowest cluster, the only remaining
higher configurations are precisely 3.1 and 3.2. A canceled combined
coefficient can be removed: if the entire vector cancels it is an alias;
otherwise the same support count or the shared-label projection applies.

Pairs are not backward-aligned: the backward constants a_i of
the conventions have exact ternary valuation -(K-i) for every i,
including i=0. Thus two different a_i cannot coincide. Thus the
retained nonaligned global binary-content truncation applies to pairs.

On the global good events, nonquiet pair recipes are paid by L8599;
quiet bottom-separated recipes are paid by the assumed bottom-separated estimate; a one-cluster
bottom-anchored recipe is LOW; every remaining quiet pair recipe is paid
by (P2) or (P3). Thus the pair/pair part of the strict-free close-gap
intersection is covered, conditionally on those stated inputs. It is
not a new proof of the global good events, LOW, or absence of strict
members. Two-active canonical presentations are covered as the actual
ordinary pairs they are, independently of their inactive presentation labels.

## 4. Two H triangles, away from the closing edge

Restrict to genuine three-height triangles, each with one label in the
same initial cluster and two in the same separated upper cluster. This
is a long-arc subfamily, not all canonical comparisons. Their actual
bottom coefficients have modulus at most 2^(C Theta), since the
height difference of the two upper labels is O(Theta). Hence (BL)
holds, and the entire upper cluster has slope zero.

Choose common height bases H_low and H_high above the labels in the
respective clusters, put q=2^(H_high-H_low), and write the weights of
one form (a,b,c) as (q L,H_b,H_c). Its actual common-height raw gcd is
G, including any local common power of two; write U=u/G with its ACTUAL
signed unit. Set x_i=v_i Y+a_i on the upper cluster, referenced at its
first state Y. The local multipliers and affine constants have O(Theta)
height. With temporal orientation the full identity is

    N(T)=(q A2+A1)Y+q B1+B0,
    A2=U L(v_c-v_b),
    A1=U(H_c v_b-H_b v_c),
    B1=U L(a_c-a_b),
    B0=U[(H_b-H_c)x_a+H_c a_b-H_b a_c].                  (HP)

Every G has only O(Theta) bits: its odd repunit exponent divides the
local upper height difference, and its common binary factor is also
local. Consequently all coefficients other than the displayed x_a in
B0 have rational numerator/denominator bounds 2^(C Theta). This is
an actual G bound for this H subfamily, not for arbitrary triangles.

Let Delta denote the difference of the two forms. Zero upper slope says

    q Delta A2+Delta A1=0.

The long height gap makes q exceed 2^(C' Theta), for any fixed C' needed
here, by choosing Gamma sufficiently large. The rational lower bound
for a nonzero Delta A2 therefore forces Delta A2=Delta A1=0.

If the remaining lowest slope is zero, alias spacing applies. Otherwise
(BOTTOM) bounds x0 and every low state by 2^(C Theta). Thus Delta B0
is bounded by 2^(C Theta), whereas a nonzero Delta B1 has reciprocal
lower bound 2^(-C Theta). Closeness in

    Z=q Delta B1+Delta B0

therefore forces Delta B1=0. All THREE higher coefficients match.
In particular the affine constant was not inferred from equal slopes.

These identities meet L8602's genuine H/H hypotheses. To see that changing
the reference from the closing variable causes no gap, write
Y=Q_close v_* x0+a_* and q=eta Q_close. Its three higher coefficients
become eta v_* A2, v_* A1, eta(B1+a_* A2). Equality of A2,A1,B1 is
preserved. Neither v_* nor a_* is discarded or bounded locally here.
The focused H/H author classification and L8601 synchronization then
give zero or an original strict pair, with the full nonunit scalar.
No mixed H/L extension of L8602 is used.

This is deterministic exclusion of the stated quiet H/H class on the
global good events and no-strict event. Upper positions may be far from
the closing edge. It does not require a position-by-position binomial
union bound or a rational height bound for a complete long coefficient.

Section 5 is section 8 of [[theory/g0_cycles/L10887_strongly_separated_three_cluster_projection/_proof|the proof page of L10887]]. For two genuine triangles with one label in each of the same three clusters, it proves that zero middle and upper whole slopes give the original-pair projection (3P), whose retained scalar u2 c_a need not be a 2,3-unit.

## 6. Exact boundary, failed shortcut, and next hard input

The packet attempt does not prove that every quiet long canonical recipe
has zero middle and upper slopes. A whole-cluster coefficient has a local
rational height AFTER quietness bounds its size and the integer grid is
used; no such bound for the lowest cluster has been obtained in general.
Nor may a small difference of large repunit coefficients be declared zero.

A concrete canonical-coefficient counterexample is available for every
odd N>=3. Take (m,d,g)=(N,N+1,1) and (N,N+2,1). Both are primitive integer
coefficient patterns allowed by the three-height formula. Their middle entries obey

    2[-(2^(2N+1)-1)]-[-(2^(2N+2)-1)]=1,

although both widths and both bottom coefficients 2^N-1 grow. The top
entries have residual -2^N and the bottom entries 2^N-1. Thus this is
NOT a full quiet-gap counterexample: another cluster retains a large
response. It refutes only eliminating a cluster's small residual by its
individual coefficient sizes. Literal BOD realization and actual unit
matching are not claimed for this algebraic family.

The tested repair is therefore a simultaneous three-cluster statement,
not a return to a false local-height claim:

    For actual quiet nonaligned three-cluster canonical comparisons,
    either the nonzero high packet at another cluster supplies enough
    usable blocks, or both higher whole slopes vanish, or an actual
    unit/height synchronization projects directly to an original member.

The first alternative occurs in the coefficient counterexample; the
second has the exact projection proof above and the retained long test.
[[research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/constant_transport|The full residual argument]]
pays the specified three-genuine-cluster subfamily at constant-ratio
separation and with every primitive divisor retained. Its terminal slope
bound needs only internal quiet gaps. The classification for arbitrary
support distributions remains open, including grouped mixed identities
with their full remaining amplitudes.

The [[research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/terminal_slopes|pattern deductions]]
exclude a pair against a genuine triangle spanning separated clusters,
(2,1,0)/(1,1,1), and (0,2,1)/(1,1,1), under their stated content and
quiet hypotheses. A genuine triangle wholly inside a high cluster against
a crossing pair is outside those deductions. The
[[research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/one_edge_exclusions|mixed one-edge exclusions]]
leave longer H words and other terminal orders unpaid. Unmatched aligned
forms, remaining fallback configurations and one-law assembly are separate
obligations. Reduced presentations stay in their actual pair classes.
No recognized published open-problem equivalence for these residual
classifications is known, and no K standing is asserted.
The integral full-return supplier remains equivalent to L526.

## 7. Controls and reproducibility

The two-upper pair word forcing works for a generic literal odd affine
map when the actual unit ratio matches its word multiplier. The special
three-upper reduction uses 3^n-2^F and the BOD odd-exponent parity. For
3x-1 its shifted constant is x-1; for 5x+1 it is x+1/3. No BOD global
growth, carrier, or independent-block hypothesis is available for a fixed
native control cycle. Those probability assumptions, and literal integer
norm spacing, stay separate.

The exact tests are pair_projections.py and upper_cluster_matches.py, with exact results in
their corresponding JSON files. They test identities and actual branch
synchronization on declared finite windows. They do not prove the
asymptotic good events or provide an effective onset for Gamma or K.
