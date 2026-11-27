---
name: theory/spine_potential/L8965_section_source_intertwining/_proof
desc: "A leading-ternary section gives bounded return times, exact source intertwining, full birth support and a complete Green identity. Complete argument and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8965_section_source_intertwining/_proof

***

Use positive shortcut T, lambda_t(m)=3^o_t(m)/2^t, s=1/4,
alpha=5/4, a(m)=2^v_3(m+1), v(m)=a(m)/(m+1)^alpha,
h(m)=floor(log_2 m), and B_K=[2^K,2^(K+1)) intersect positive integers.
Write phi_p=(2^(-p)+(3/2)^p)/2 and A=(3/2)^s. All extended identities
are nonnegative sums. The source-transfer notation is defined below.

Let Gamma send the atom at m to z(m)=T^h(m)(m) with coefficient
lambda_h(m)(m)^s, and let nu=Gamma v. The early cost E is finite by
[[theory/spine_potential/L8964_transported_two_window_identity/_index|L8964]].
The source-grouped obstruction used at the end is the
[[theory/spine_potential/L8958_source_grouped_green_finiteness/_index|distinct-positive-integer argument of L8958]].

## The section and its guarded return

Write

    S = union_(q>=0) ([3^q,2*3^q) intersect positive integers),
    ell(x)=floor(log_3 x), x in S.

The endpoint bracket proved in L8963 gives supp(nu) contained in S.
In fact every birth endpoint is coprime to 3. If the original first h(m)
steps include an odd step, that step outputs a unit modulo 3, and all
subsequent steps preserve being a unit. If they have no odd step, m=2^h(m)
and the birth endpoint is 1.

Every positive x outside S enters S in ONE step. If
2*3^q <= x < 3^(q+1), an even x halves into [3^q,2*3^q); an odd x maps
into [3^(q+1),2*3^(q+1)). The integer endpoints, including the +1, obey
these half-open intervals. Therefore the first positive return time
tau(x) to S is always 1 or 2, for EVERY positive x in S, without any
termination hypothesis.

Define the deterministic return R(x)=T^tau(x)(x), its coefficient
q_S(x)=lambda_tau(x)(x)^s, and the nonnegative transfer

    (U a)(y)=sum_(x in S:R(x)=y) a(x) q_S(x).

Incoming rows are finite and exact. A one-step predecessor of y is 2y,
or (2y-1)/3 only when y==2 modulo 3. Keep a predecessor in S directly;
if it is outside S, take its guarded one-step predecessors instead.
Those second predecessors are all in S. Thus the row has only actual
first-return paths of length one or two, with coefficient
(3^o/2^d)^s. No odd guard or even factor is relaxed.

For q>=1, split S_q=[3^q,2*3^q) at 4*3^(q-1). Below the split tau=1:
an even input decreases ell by one, and an odd input keeps ell fixed.
Above the split tau=2: zero, one or two odd steps change ell by -1, 0 or
1 respectively. At x=1 the return is 1->2->1, with tau=2 and one odd.
These cases prove the exact level identity

    ell(R(x)) = ell(x) + o_tau(x)(x) - 1.                 (S-LEVEL)

Standing: proved at author scope, including the return-time bound and all guards.

## Finite-horizon accounting and the exact all-return gap

Let x_j=R^j(x), t_0=0 and t_(j+1)=t_j+tau(x_j). For a finite ordinary
horizon H put J_H=max{j:t_j<=H}. Then, before any infinite sum,

```text
sum_(0<=t<H) lambda_t(x)^s
  = sum_(0<=j<J_H) lambda_(t_j)(x)^s C(x_j)
    + lambda_(t_(J_H))(x)^s
      sum_(0<=r<H-t_(J_H)) lambda_r(x_(J_H))^s,
```

where C(x)=sum_(0<=r<tau(x))lambda_r(x)^s. The final sum is the
unfinished return, with zero or one term. It is retained, including
when x is on a cycle. Since tau<=2,

    1 <= C(x) <= 1+(3/2)^s.

The cut at the original h(m) also has the exact finite formula obtained
by stopping its early part at min(H,h(m)) and giving its actual remainder
the available horizon H-h(m), when positive. Different birth times are
not identified at a finite common original horizon. Taking nonnegative
limits after these identities yields

    M = E + sum_(y in S) C(y) sum_(j>=0)(U^j nu)(y),

and hence

    M<infinity iff sum_(j>=0)||U^j nu||_1<infinity.       (S-GREEN)

This is an EXACT REFORMULATION, not a proof of its finiteness. The known
1,2 cycle remains a self-return at 1 with coefficient (3/4)^s; no other
cycle has been deleted or classified. The current source prices nu still
contain every original m with its original v(m).

## The exact source transfer behind a section return

For m=2^e u with u odd, define J_0(m)=(3u+1)/2: follow all initial
halvings and then the first odd step. The weighted source transfer is

    (J a)(y)=(3/2)^s 1_(y==2 mod 3)
                 sum_(e>=0) 2^(-es) a(2^e(2y-1)/3).

In operator notation this is O_s (I-E_s)^(-1), with the ACTUAL odd
predecessor guard. It includes all even prefixes, not a cutoff.
Here E_s a(y)=2^(-s)a(2y) and
O_s a(y)=A 1_(y==2 mod 3)a((2y-1)/3).

Let Gamma be the source-dependent information-window transfer from
L8963, so nu=Gamma v. If w=J_0(m), then

    h(m)=e+h(u), h(w) in {h(u),h(u)+1},
    d=e+1+h(w)-h(m) in {1,2}.

Following z(m) for d additional actual steps ends at z(w).
The total odd counts obey o_(h(m))(m)+o_d(z(m))=1+o_(h(w))(w).
The two Gamma endpoints have levels equal to their birth odd counts.
Consequently the path between them increments odds minus level by one.
By (S-LEVEL) it contains exactly one section return. In particular, if
d=2 its intermediate state cannot lie in S: that would make two returns
and increment odds minus level by two. The path lengths and coefficients
on the two sides are identical. For each source atom, and then for every
nonnegative measure by summation,

    U Gamma = Gamma J,
    U^j nu = Gamma J^j v.                                (INTERTWINE)

Standing: proved at author scope. This is stronger bookkeeping than a generic
renormalization analogy: it identifies the actual source transfer whose
arbitrary iterates have to be paid. It does not make J^j v into fresh v.
The weighted product theorem in L8963 applies to original v; applying it
again to J^j v would require a new, UNPROVED arithmetic estimate.
The full-even-resolvent failures are not a refutation of summability after Gamma.

## A sign-sensitive clock identity, and its limit

For an S orbit put u_j=x_j/3^ell(x_j), so 1<=u_j<2. Summing (S-LEVEL)
and multiplying the actual positive odd carries gives

    o_(t_j)(x_0)=j+ell(x_j)-ell(x_0),
    u_j/u_0 = (3^j/2^(t_j)) E_(t_j),
    E_t=product_(odd states z before t)(1+1/(3z)).        (S-CLOCK)

Thus 3^j<2^(t_j+1), or t_j>j log_2(3)-1. This uses positive carry,
not an assumed random parity law. It constrains ordinary time per return.
It does NOT bound the upward drift of ell(x_j), which appears separately
in lambda_(t_j). The missing level/carry correlation is still OPEN.

The native minus cycle 5->7->10->5 has section returns 5->10->5:
two returns in three ordinary steps. At twelve returns and eighteen
ordinary steps, 3^12>2^19 contradicts the positive-map clock inequality.
The minus carry has the opposite sign, and its expanding 9/8 cycle is
not paid by this argument. Native five loses the earlier quarter-moment
and large-source contraction; the base-three section identities are not
silently assigned to that different map.

## Complete support by positive original sources

The support restriction does not remove difficult future words. In fact

    supp(nu) = {y in S : 3 does not divide y}.             (SUPPORT)

The inclusion from left to right was proved above. For the
converse y=1 is its own birth at h=0. Otherwise let q=ell(y)>=1.
Since y is a unit, 1<y/3^q<2. Starting from y, perform q guarded inverse
odd steps, allowing even inverse steps before each. From any unit z,
among the six choices 2^e z, 0<=e<6, some have residue 2 modulo 3 and
their odd predecessors (2^(e+1)z-1)/3 are still units. Modulo 9 the
admissible pre-odd residues are 2,5,8; the first and third give unit
odd predecessors. Thus at every stage before the last one a unit
predecessor can be retained. The last odd predecessor need not be a unit.

Before the first inverse odd step add 6L extra inverse halvings,
choosing L so that 2^(-6L)<y/3^q-1. This preserves the six-choice guard
argument modulo 9. Let d_i be the total backward length through the
i-th odd inverse, K=d_q, and m the final original source. Exact affine
unwinding gives

    m/2^K = y/3^q - Delta,
    Delta = sum_(i=1..q) 1/(3^(q-i+1) 2^(d_i)),
    0<Delta<=2^(-6L)(2^(-q)-3^(-q))<2^(-6L).

Here d_i>=6L+i. Hence 1<m/2^K<2, so h(m)=K, and the actual guarded
path has T^K(m)=y with q odd steps. Its original v(m) is strictly
positive. This proves (SUPPORT) by finite positive integer paths.

For an explicit moving all-odd family, let r>=2, b=2^r and

    y_0=3^r+((-1-3^r) mod b),
    y=y_0 if 3 does not divide y_0, and y=y_0+b otherwise.

Then 3^r<=y<3^r+2b<=2*3^r, y is a unit, and y==-1 modulo 2^r.
The support construction gives a genuine original birth for this y,
whose NEXT r steps are all odd, with coefficient (3/2)^r. For r=1
use y=5. Thus no fixed positive ordinary-time block contracts at every
birth state. This is not an aggregate counterexample: each path retains
its original source price, which may pay the finite expanding stretch.

The earlier small exact witnesses are also retained:

    original m   birth h   birth odds   endpoint   next odd run
    145          7         3            31         5
    1601         10        4            127        7
    436395       18        9            32767      15

Their next endpoints are 242, 2186 and 14348906. These witnesses and
the moving family show that the section is a bookkeeping device, not
a source exclusion hypothesis. No rational or 2-adic representative is
substituted for a positive original source.

## Conditional excessive-profile consumer

There is a valid alternative conditional consumer, weaker in output
than the quantitative finite-M target. Suppose w is a summable
nonnegative measure on S, positive at every birth atom, and Uw<=w.
If an actual positive source had a divergent orbit, its S-return
states after birth would be distinct. Along that one path,

    w(x_j) >= lambda_(t_j)(x_0)^s w(x_0).

Summing over distinct integers would make the return Green sum finite,
and tau<=2 would make its complete ordinary Green sum finite. The
positive-carry, distinct-integer argument in L8958 excludes that for a
divergent orbit. Therefore such a w would imply L529. The positivity
condition is needed only to put positive weight on the actual birth;
no uniform ratio w/nu is asserted.

This does NOT establish M<infinity, a uniform return rate, or the
polynomial stopping bound. For example, mere excessivity need not pay
the sum over all iterates of an injected measure. The tested exterior
profiles fail as stated, so the consumer's antecedent remains OPEN.
