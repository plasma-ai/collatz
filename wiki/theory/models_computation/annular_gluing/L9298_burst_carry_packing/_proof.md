---
name: theory/models_computation/annular_gluing/L9298_burst_carry_packing/_proof
title: "Proof of original-weighted carry packing"
desc: "A polynomial center bound and disjoint coefficient intervals yield a horizon-independent affine carry estimate."
tags: []
sources: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:40:00Z
---

# Proof of original-weighted carry packing

***

## Exact charges and the external input

For the actual orbit write x_t=2^A_t/3^t, E_t=C_t/3^t, so
x_t n_t=p+E_t. For a burst w=1^(ell-1),b put

    alpha=3^ell, B=2^(ell-1+b)<alpha,
    C=alpha-2^ell, c=C/(alpha-B), r=B/alpha.

The local affine formula gives Delta E=c(x_start-x_end), with
x_end=r x_start. Repetitions obey the same formula with r replaced
by its power. Two successive runs therefore contribute

    c_1(1-u_1)+u_1 c_2(1-u_2),

retaining the actual second scale u_1. For any finite list of runs,
E_body<=c_*(1-u), where c_* is the largest of their actual parameters
and u is the final coefficient. This is a bound on a single realized
word, not independent optimization of compatible centers.

The only external theorem used is
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's 1987 Proposition, p. 160, display (7)]]:
for integer u_0,u_1,u_2 and H=max(|u_1|,|u_2|)>=2,

    |u_0+u_1 ln2+u_2 ln3| >=H^(-133/10).

Its proof is not rederived here; the library's source rider remains
claims checked, proof not verified. The asymptotic 7.616 companion
with unspecified threshold is not used.

For fixed ell, the largest possible c is

    C_ell=(3^ell-2^ell)/(3^ell-2^floor(log2(3^ell))),

provided floor(log2(3^ell))>=ell+1; otherwise no expanding burst exists.
For A=floor(log2(3^ell)), apply the published theorem to
z=ell ln3-A ln2>0, with H=max(A,ell)<2ell. Since
1-exp(-z)>=z/2 for 0<=z<=1 and is greater than 1/2 for z>1,

    C_ell<=2(2ell)^(133/10)<=2^15 ell^14.

All powers in the finite evidence are compared as integers.
Direct comparison gives C_ell<74 through ell=52, with maximum
527345/7153 at (ell,A)=(12,19), and C_ell<480 through ell=256,
with maximum at (53,84).

## Interval packing

Successive expanding bursts strictly decrease the actual coefficient x.
Their intervals [x_end,x_start] have disjoint interiors inside (0,1].
A burst of length ell>=v has an actual integer source n with
v2(n+1)=ell, hence n>=2^v-1. Consequently

    x_start=(p+E_start)/n <= (p+E_final)/(2^v-1).

All intervals belonging to ell>=v lie in that one initial interval.
Their total width is at most (p+E_final)/(2^v-1), regardless of how
many such bursts occur. Charging that width separately to every burst
would be incorrect.

Majorize c_ell by 74 plus an increment 480 at each threshold
53<=v<=256 and an increment 2^15 v^14 at each v>=257 that ell
exceeds. The resulting sum is above the center bound at every length.
Multiplying by interval widths and summing gives

    E <=74+(p+E)[sum_(v=53)^256 480/(2^v-1)
                      +sum_(v>=257) 2^15 v^14/(2^v-1)]
      <=74+gamma(p+E).

Indeed 2^v-1>=2^(v-1), and the first sum is at most 480/2^51.
For the second, 2*258^14<3*257^14 makes successive terms in
v^14/2^v decrease by a factor below 3/4; this bounds the tail by
2^18*257^14/2^257. Exact comparison gives gamma<2^-40.
Solving proves the stated carry bound. For p<=2^31 the same exact
comparison yields (74+gamma*p)/(1-gamma)<75.

At complete boundaries x(n+1)=p+E+x<=p+E+1. An incomplete burst
contributes less than x_start<=1 to E and still has x<=1, giving the
stated additional unit for internal prefixes.

## Falling tail and its scope

For a valuation a>=2, Delta E=x/3<=Delta x. If a body ends at
coefficient u with E_body<=c_*(1-u), then on its falling tail

    E <=c_*+x-(c_*+1)u.

Immediately before descent, the state is at least p; if its coefficient
is v, solving v p<=p+E gives

    v<=1+(c_*+1)(1-u)/(p-1).

The final carry increment is v/3, so

    E_sigma<=c_*+4/3+4(c_*+1)/(3(p-1)).

Alternatively E_body<75 gives E_tail<75+x-u and
v<1+76/(p-1). Hence for 2^20<=p<=2^31,

    E_sigma<75+4/3+304/(3(p-1))<77.

These inequalities include the terminal endpoint q=1. For a finite body
followed by an indefinitely falling tail, contraction of n-1 by 3/4
forces a finite descent, so the endpoint used here exists.

The disjoint intervals are specific to the expanding body. On p=27 the
burst intervals through time 7 already cover the later interval from time
8 to time 10, because

    x_7=512/2187 < x_10=16384/59049 < x_8=2048/6561<1.

Thus the same one-cover credit cannot be reused after the intervening
fall. Multiplicity and unit-time payment are open obligations.

## Verification record and controls

Author-recorded proof consuming the published theorem at its stated source
standing. The finite constants and all 131071 odd sources below 2^18,
containing 52604 complete expanding bursts, are checked by the retained
entry point. The infinite tail is justified by the ratio inequality above,
not by truncation. No independent mathematical verification is claimed.

Positive integer source size n>=2^ell-1 is essential. On the native
3n-1 cycles the unsigned carry remains bounded through arbitrarily many
laps while unit cost grows without bound. Native 5n+1 has neither the
same tail contraction nor necessarily expanding lap coefficient in this
sense. A carry estimate alone is not a termination argument.
