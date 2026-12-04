---
name: theory/models_computation/pair_trace/L9186_matched_power_trace_limits/_proof
desc: "Complete argument and precise scope for L9186."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L9186_matched_power_trace_limits/_proof

***

Let S(y)=(3y+1)/2^v2(3y+1) on positive odd integers, let a_i be
the actual successive valuations, and put c_k(y)=3^k/2^(sum a_i)
and L_k(y)=S^k(y)/c_k(y). The unmatched-power obstruction applies to changing the clock power while leaving
the endpoint power at two. There is a different comparison which avoids
its unbounded factor. For 1<p<2 define, on the same odd original integers,

    H_(p,k) = sum_(y odd>0) L_k(y)^(-p),
    Z_p = 3^(p-1)/(2^p-1),
    b = 2^p,   p_a = (b-1)b^(-a).

Positive carry gives L_k(y)>=y>=1 and therefore, atom by atom,

    H_(2,k) <= H_(p,k),
    sum_(y>Y, y odd) L_k(y)^(-p) <= Y^(1-p)/(p-1).       (11.1)

This is domination by an auxiliary finite measure, not replacement of the
original measure or of its phase-zero atom. In particular it does not
compare c_k^2 with c_k^p while suppressing the endpoint factor.

Let nu_(p,k) be the same full-conductor affine law as in the squared-law argument L9184 with
the new exponent probabilities p_a. For q=3^k its exact density is

    D_(p,k)(x) = sum_(S^k(y)=x, y odd>0) c_k(y)^p
               = q Z_p^k nu_(p,k)(x mod q).             (11.2)

Indeed q Z_p^k prod_i[(b-1)b^(-a_i)] = 3^(pk)2^(-p sum a_i)
for every complete guarded word. All inverse states are positive odd
integers; no word is admitted merely from an averaged congruence.

Put K_(p,q)(a)=sum_(j>=0)(a+2qj)^(-p), for the unique positive odd
representatives a=1,3,...,2q-1. Then

    H_(p,k) = q Z_p^k sum_r nu_(p,k)(r) K_(p,q)(a_r).    (11.3)

For A_(p,k)=ceil((k q Z_p^k)^(1/p)), let J_(p,k) be the sum in
(11.2), divided by x^p, over all odd 1<=x<=A_(p,k). The same positive
period split as before proves

    0 <= H_(p,k)-J_(p,k)
       <= 1/k + zeta(p)/[2^p(2^p-1)^k].                (11.4)

If the cutoff exceeds the first period, that entire period is retained;
otherwise its omitted mass is at most q Z_p^k/A_(p,k)^p. In both
cases the omitted later periods are bounded by their whole sum, giving
(11.4). No assumption A_(p,k)<=q is needed.

The boundary grows at exponential base 3/(2^p-1)^(1/p)>3/2.
Since S^k(y)+1<=(3/2)^k(y+1), every fixed source eventually lies
in this head. With L6000 at its retained standing, dominated convergence
in (11.1) gives

    lim_k H_(p,k) = sum_(y odd divergent) L(y)^(-p).

Thus J_(p,k)->0 is another exact characterization of L529; a proof of
it controls the original trace by (11.1), without assuming a quantitative
excursion bound. Standing: **proved characterization;
vanishing remains open**.

For clarity, the original all-source squared boundary remains (4/3)
times the limiting odd squared trace, as in the positive-fold argument L9185. Thus (11.1)
controls that whole boundary, including every even original source;
there is no discarded dyadic source class.

## 11.2 A rational geometric base with strictly subcritical mean

The choice p_*=log_2(5/2) gives an exactly rational finite law. Here

    5/4 < p_* < 4/3,
    Z_* = (2/3)3^(p_*-1) < (2/3)3^(1/3) < 1.

The interval follows from (5/2)^4>32 and (5/2)^3<16; the last
inequality follows from 3<(3/2)^3. Its input entropy is

    h_* = (5/3)log(5/2)-log(3/2) > log 3,

since this is equivalent to 3125>2916. Both the critical entropy
obstruction and the unmatched-clock obstruction have now been avoided
without changing an original integer into a resampled source. These
facts do not supply a theorem about positive placement of the law.

The first test also evaluates p=5/4 and p=2 for comparison.
For p_*, the positive trace and G_k=H_(p_*,k)/Z_*^k gave:

| k | H_(p_*,k), numerical lower/upper tail evaluations | G_k, numerical upper evaluation |
| --- | --- | --- |
| 1 | 1.851948 to 1.853026 | 1.951525 |
| 3 | 1.302093 to 1.302573 | 1.521527 |
| 6 | 0.806560 to 0.806704 | 1.100700 |
| 10 | 0.470686 to 0.470715 | 0.790102 |
| 11 | 0.427584 to 0.427604 | 0.755891 |

H_(p_*,0) is numerically between 2.223853 and 2.223861. These are
binary64 diagnostics, not certified interval bounds. The displayed tail
formulas are rigorous in exact arithmetic: after j=0,...,J-1, a residue's
remaining sum lies between

    (a+2qJ)^(1-p)/[2q(p-1)]

and that quantity plus (a+2qJ)^(-p). The computation uses J=64;
its omitted exponent probability is b^(-120) per transfer. Roundoff is
not enclosed. No asymptotic rate follows from this table.

## 11.3 First attempted closure: a global norm — false supplier

Let f_k(r)=q nu_(p,k)(r) and use normalized counting measure for its
L^r norm, r>1. Holder applied to (11.3) gives the valid upper bound

    H_(p,k) <= H_(p,0) Z_p^k q^(1/r) ||f_k||_r.        (11.5)

Here ||K||_(ell^r')<=||K||_(ell^1)=H_(p,0) suffices; no regularity
claim is needed. But the all-a_i=1 word maps to residue -1 mod q, so

    f_k(-1) >= [3(1-2^(-p))]^k,
    Z_p^k q^(1/r) ||f_k||_r >= (3/2)^(pk).             (11.6)

Thus the right side of this particular bound cannot tend to zero for
any r. High input entropy does not fix it. This is an exact failure of
the sign-blind norm closure, not a failure of matched powers or of the
positive head. It is also the required negative-cycle control: -1 is
the fixed source of the signed 3x+1 extension, corresponding to the
positive fixed source 1 of 3x-1.

## 11.4 Repair: positive cumulative domination — false, exactly

The next attempt retained the positive order of representatives. If

    E_(k,m) := sum_(0<=j<=m) nu_(p,k)((2j+1) mod q) - (m+1)/q <= 0.   (11.7)

for every m, the decreasing positive kernel in (11.3) would give
G_k<=H_(p,0), hence H_(p,k)<=Z_p^k H_(p,0). The first test refutes
(11.7) even for the repaired rational geometric law:

    b=5/2, k=3, q=27, x<=17 (nine positive representatives):
    sum nu_(p_*,3)(x mod 27) = 142297925104/423855222609
                             > 1/3,
    excess = 337616967/141285074203 > 0.               (11.8)

This uses exact rational regrouping of every exponent, not a truncation.
The critical law also fails: at b=4, k=6, q=729, the positive
representatives through 161 have mass greater than 1/9 (numerical
excess 0.01533778; the exact fraction is saved with the evidence).
Standing: **false with exact reachable-law counterexamples**.

## 11.5 Repair after the counterexample: weighted excursions

Pointwise cumulative domination is unnecessary. Summation by parts is
exact, with K_m=K_(p,q)(2m+1):

    G_k-H_(p,0) = q sum_(m=0 to q-2) E_(k,m)(K_m-K_(m+1)).   (11.9)

The first test of this weaker, weighted condition is the positive-fold
test in 11.2. Its weighted sum is negative through depth 11 although
individual cumulative excesses are positive. This is a surviving
arithmetical question about the actual nu_(p,k); (11.8) does not refute it.

The scalar inequality G_k<=H_(p,0), however, is insufficient as an
inductive state. This was tested separately, not left as a possible
automatic closure. Any current periodic density obeys the exact forward
loss identity

    H_(p,k+1) = sum_(x odd>0) D_(p,k)(x)/(x+1/3)^p.    (11.10)

For p=p_*, choose q=2187 and a probability sigma on the two positive
representatives a_1=101 and a_2=4373=2q-1. Let

    F_i = q K_(p,q)(a_i),   H_0 = H_(p,0).

Then F_1>H_0>F_2. The decreasing-integrand comparison gives
H_0<=1+1/[2(p_*-1)]<3 because p_*>5/4.
Also F_1>2187/101^(4/3)>3 since 101^4<729^3. Finally a_2>q
gives F_2<q^(1-p)H_0<H_0. Choose

    sigma(a_1)=(H_0-F_2)/(F_1-F_2),
    sigma(a_2)=1-sigma(a_1).

This law satisfies q sum sigma K=H_0 exactly. Every physical endpoint
in its support is at least 101. Its ratio of next trace to current trace
in (11.10) is therefore at least (303/304)^p. Yet

    (303/304)^p > (303/304)^2 > 29/30 > Z_*.

The last inequality follows from (29/20)^3>3 and p_*<4/3.
After normalizing by Z_*, the next weighted kernel value is strictly
greater than H_0. All endpoint lattices in this construction consist of
positive integers; the failure is not a signed endpoint approximation.

**Scope:** sigma is not asserted to be a reachable law from nu_0. This
refutes induction on the single scalar sublevel set for arbitrary
periodic laws. It does not refute the inequality for the actual sequence,
and it does not replace that sequence in the proposed proof. A repair
must carry information about how its positive and negative cumulative
excursions are produced by the full affine recurrence.

For that next attack the exact increment is available:

    G_(k+1)-G_k
      = (q/Z_p) sum_r nu_(p,k)(r)
          [K_(p,q)(a_r+1/3)-Z_p K_(p,q)(a_r)].         (11.11)

The kernel in brackets has both signs; at large a it is positive.
Its expectation cannot be bounded using G_k alone, as the two-atom
construction proves. The missing input is a bound on these signed
weighted excursions for the reachable law, with the positive physical
lift retained. A time-uniform bound on G would be sufficient, but is
stronger than required and is not imposed as a premise. In particular it
would constrain possible weakly contracting positive cycles as well as
divergent orbits. The actual consumer only asks

    Z_p^k [H_(p,0)+q sum_m E_(k,m)(K_m-K_(m+1))] -> 0, (11.12)

equivalently H_(p,k)->0. No polynomial excursion assumption or uniform
operator contraction has been added. Standing: **open at (11.12);
the reachable-law bound is unproved here, not refuted**.

## Verification and scope

This argument is author-recorded. The [[research/spine_potential/reachable_pair_potential/trace_laws/evidence/_index|shared evidence recomputes the exact finite witnesses and labels floating diagnostics]]. Neither an asymptotic positive-head estimate nor independent verification is claimed.
