---
name: research/spine_potential/paid_excursion/paid_ancestry/integer_tail
desc: "A conditional stopping consequence, failed first-hit compression, and the exact ordinary-integer tail still needed."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:37:16Z
---

# research/spine_potential/paid_excursion/paid_ancestry/integer_tail

***

The uniform mixed supplier is

    (8/5)^N <= C max(A(z),R_W,O_W)

for every positive realization of a finite live word W ending at z.
Here A counts distinct positive live ancestors including z itself;
R_W and O_W are the complete original-source payments of
[[theory/spine_potential/paid_excursion/L9019_complete_repetition_and_source_payments/_index|L9019]].
The supplier remains open. Its version with only R_W and O_W is
false for every C by
[[theory/spine_potential/paid_excursion/L9025_complete_payment_avoidance/_index|L9025]],
not merely for a small tested constant. Its conditional Haar mean is
paid by
[[theory/spine_potential/paid_excursion/L9024_conditional_live_ancestry_mean/_index|L9024]].
Neither result bounds full ancestry at the selected ordinary integers.

For a fixed weak-payment word with o odd letters, take the least
positive endpoint c and S_K={c+3^o t:0<=t<3^K}. Incoming words with at
most o+K odd letters have an exactly averaged conditional Haar count.
Longer words are the unpaid term. The seven finite exact blocks in
[[theory/spine_potential/paid_excursion/L9026_mixed_supplier_stopping_consequence/evidence/_index|the native evidence]]
have nonzero deep counts in six cases. For W=1110110 and K=2, shallow
distinct ancestry including the endpoints has mean 46/9, deep ancestry
has mean 19/9, and an incoming word has 23 odd steps despite the
seven-digit averaging precision. Thus discarding that term is false.

There is a stronger obstruction than the need to average tails. Write
q=8/5 and kappa=2 log(q)/(3 log(3)). At the least positive endpoint
c_r<27^r of a weak-payment prefix with 2r primitive factors, the
supplier requires A(c_r)>=q^(2r)/C. But H_J(c_r)<=F(J)<=(J+1)^3.
Taking J of order q^(2r/3) forces at least q^(2r)/(2C) distinct
positive ancestors below 27^r to arrive by words with more than J odd
letters. Thus, at X=27^r, there are at least X^kappa/(2C) different
originals with sigma(n)>d X^(kappa/3). The eighth ordinary-integer
moment, even capped at that polynomial cutoff, is bounded below by a
positive multiple of X^(11 kappa/3-1). Its exponent is positive by
the exact inequality (8/5)^22>3^9. No upper moment theorem contradicting
this conclusion is available here. In particular the first-test
finite Haar moments do not establish ordinary-integer integrability.

Assuming the GLOBAL mixed supplier, the actual long pairs also force an
unchanged positive original n<X to visit at least c_*X^gamma distinct
endpoints below X=3^(o+K) before its first coefficient dip, where
gamma=log(500/483)/log(3)>0. This is the exact conditional consequence
[[theory/spine_potential/paid_excursion/L9026_mixed_supplier_stopping_consequence/_index|L9026]].
It is not a refutation: a contrary uniform stopping-time theorem is
unproved here. The assumption quantified over every original is
essential. A supplier only along one specified original cannot be
applied to the whole endpoint block.

## First selected endpoints do not give a native cover

Charging all visits from an original to its first selected endpoint
would require the subpath from that endpoint to each later one to be
live. This is false. The original 11 follows

    11 -> 17 -> 26 -> 13 -> 20.

Its four coefficient values are 3/2,9/4,9/8,27/16, all above one.
For W=1 and K=3, both 17 and 20 belong to S_K={2+3t:0<=t<27}.
But the subword 101 from 17 to 20 has coefficients 3/2,3/4,9/8:
it dips below one. Even an increase of selected endpoint height does
not make that subpath live. The original ancestor cannot be removed
by simply relabeling it as the first selected endpoint.

A valid repair keeps only pairs i<j for which every intervening
coefficient is greater than lambda_i. These pairs form a transitive
relation and do give native live subpaths. A lower bound on the number
of selected visits retained by such a cover is unknown. A large
previous coefficient peak can prevent later bounded-height visits
from continuing the same chain. No estimate on this lost mass is
supplied by the ordering of the selected endpoints alone.

## What the rank price itself can bound

The [[theory/spine_potential/paid_excursion/L9032_source_paid_live_chain_cuts/_index|complete chain-cut charge]]
does pay every failed selected link. If B links fail, their reciprocal
coefficients sum to less than twice the original Gamma increment;
cutting at exactly those links covers all visits with B+1 live chains.
Its unweighted bound is only linear in endpoint height. The
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/common_endpoint|primitive-return and cover analysis]]
keeps that limitation and the native return-length estimate still
needed for the common-endpoint tail.

There is a conditional arithmetic return bound, but its strength is
insufficient for a contradiction. Suppose for every prefix j of an
actual live path ending at z one has q^N_j<=C(x_j+1), with q>3/2 and
C>=1. Let Gamma_j=x_j/lambda_j and
r=log(3/2)/log(q/(3/2)). The primitive coefficient bound gives

    lambda_j <= (3/2)^N_j <= (C(x_j+1))^(log(3/2)/log(q)),
    lambda_j <= (C(Gamma_j+1))^r.

Native positive carry makes Gamma nondecreasing; it increases by
1/(3lambda_j) at an odd step and stays fixed at an even step. Since
Gamma_u=z/lambda_u<=z, every intermediate state satisfies

    x_j <= C^r z(z+1)^r.

If h is the total odd count, summing the odd increments and using the
increasing function (v+1)^r gives the sharper bound

    h <= (3 C^r/(r+1)) ((Gamma_u+1)^(r+1)-(m+1)^(r+1)).

For a nonempty path, u<h log_2(3), by terminal liveness. These inequalities keep the
original m and full normalized carry; the endpoint is not a new
source. At q=8/5, r<7 follows exactly from (16/15)^7>3/2, so replacing
r by 7 in the preceding coefficient step gives a rational, degree-eight
majorant. The eleven retained finite optima satisfy that majorant when
C is calibrated at every actual prefix, not just the terminal one.

Under the global mixed supplier the required prefix price follows
from A,R,O<=x_j+1. Thus the supplier itself bounds paths returning
below X by a polynomial of degree r+1, which is between seven and
eight for q=8/5. L9026 forces only a positive exponent less than one.
The lower and upper estimates are compatible. This repair therefore
does not prove the missing integer-tail selection. In native minus
the normalized carry decreases; the monotonicity step does not
transport, as its positive fixed point already demonstrates.

## Remaining arithmetic input

There is a genuine ordinary-integer starting estimate for a truncated
moment repair. Put a=483/500 and epsilon=log(500/483)/log(2). For
every real p>=1 and 0<delta<=epsilon/p,

    sup_(integer X>=2) X^(-1)
      sum_(1<=n<X) min(sigma(n),X^delta)^p < infinity.                 (1)

Here infinity is allowed for sigma before truncation. To prove (1),
put T=floor(log_2(X)). The parity-residue bijection and the live-word
count used in L9026 give, for 0<=t<=T,

    X^(-1) #{1<=n<X:sigma(n)>t}
      <= (1+2^t/X) a^t <= 2a^t.

Summing the moment increments through T and paying all remaining mass
at the cap Y=X^delta gives an upper bound

    2 sum_(t>=0) ((t+1)^p-t^p) a^t + (2/a) X^(p delta-epsilon).

It is finite uniformly in X at the stated exponent. This is a bound
on actual ordinary integers, not a substitution of their mean by a
Haar integral. For p=8 it covers delta<=epsilon/8, approximately
0.00624; the rational subrange delta=1/168 follows from
2*(483/500)^21<1. The mixed supplier forces growth at
delta=kappa/3, approximately 0.0951. Thus (1) does not contradict it.
Exact finite interval tails through their available binary precision
are checked by the native evidence; they do not certify a larger
cutoff exponent.

The same small-cutoff proof holds for positive native 3x-1 because
its finite parity residue coding and coefficients are the same. Its
fixed point with sigma=infinity is consistent with (1): a single
point contributes only X^(p delta-1), which is bounded here. Native
five does not give a<1 by this word count. These controls prevent
reading (1) as a pointwise stopping theorem.

An ordinary-integer uniform-integrability estimate on these complete
blocks would allow the full average to approach the conditional Haar
mean and would refute the mixed supplier. Alternatively one may bound
the actual long selected-endpoint visits sharply enough to contradict
L9026, extend the capped eighth moment from (1) to delta=kappa/3,
or replace the global supplier by a paid bound along each unchanged
original. The cutoff extension is the next native arithmetic test:
the elementary proof loses control once t exceeds floor(log_2(X)),
where at most one original lies in each parity residue. Its additional
input must bound those actual continuations beyond that precision,
not reuse the geometric Haar tail. These are open obligations, not
consequences of the all-finite-moment estimate: the explicit function
in the [[research/spine_potential/paid_excursion/paid_ancestry/shadow_limits|Haar selection obstruction]]
defeats even its polynomial conditional means as a generic inference.

The required GE language {1101110,1110110} remains an unpaid positive
integer admission problem. The paired 27/16 code above does not
exclude it. The recognized published-conjecture implication for that
separate instance is retained in
[[theory/spine_potential/paid_excursion/L9020_ge_carry_and_complexity_dictionary/_index|L9020]].
The [[research/spine_potential/paid_excursion/paid_ancestry/block_obligations|two further block dictionaries]]
give a recognized implication of the global mixed supplier to
nonexistence of Z_(9/8)- and Z_(2187/2048)-numbers. No additional
recognized implication for the larger-cutoff moment target is known
here, and no strict-weaker-than-L529 classification is made.

The [[theory/spine_potential/paid_excursion/L9030_source_price_finite_stopping_bound/_index|finite-source consumer]]
also pays a possible positive cycle and gives, conditionally on a
uniform8/5 price, sigma(m)<=B_C m^8 log(m+1) and a bounded ordinary
moment of order1/169. These consequences are compatible with L9026.
[[theory/spine_potential/paid_excursion/L9031_ordinary_density_moment_countermodel/_index|An explicit non-native profile]]
has all fixed stopping densities and the same finite-precision tails,
even with a linear pointwise bound, but has a divergent capped eighth
mean. It has no actual paths to a common endpoint and fails native
parity at8. The
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/ordinary_tail|remaining native repair]]
must use continuation or common-endpoint information absent from those
numerical properties. Neither the genuine moment nor the mixed
supplier is refuted by this profile.
