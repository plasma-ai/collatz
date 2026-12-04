---
name: research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/spectral_limits
desc: |
  Exact native isotropy and admission failures delimit spectral shortcuts while leaving the actual signed weighted norm open.
tags: []
sources: []
created: 2026-10-29T13:10:00Z
updated: 2026-12-04T04:12:38Z
---

# research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/spectral_limits

***

## Native fourth-moment isotropy is false

Use the full-slice kernel and zero-extended terminal fields of
[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/_index|the exact center construction]].
On J(n,k'), n=h-1, let d=k'(n-k'), N=binom(n,k'), and f=g-mean(g).
For d>0 the isotropic mean-zero benchmark is

    ||K^2 f||_2^2 <= tau||f||_2^2,
    tau=[N r4-1]/(N-1),
    r4=[d+(n-2)^2+4(k'-1)(n-k'-1)]/d^3.             (ISO)

It is not a theorem for every field. If D is unnormalized adjacency
and D_2 is distance-two adjacency, counting common neighbors gives
D^2=dI+(n-2)D+4D_2. There are binom(k',2)binom(n-k',2)
vertices at distance two. The squared row norm therefore gives
r4=(K^4)_(u,u); removing the constant eigenvalue gives tau as the
average of fourth powers on the mean-zero space.

At h16,k'=12,N=455, with the actual terminal fields, exact bounds give

    tau=86659/21181824,
    ||K^2 f_p||^2/[tau||f_p||^2]>1.31958,
    ||K^2 f_Y||^2/[tau||f_Y||^2]>1.33514.

Every original admission, weight and freeze is retained, with zero on
other words. This refutes universal native isotropy. It does not refute
the actual paid norm, a larger variance coefficient, or an assertion
restricted to h>=71.

[[theory/models_computation/moving_height_blocks/L12661_native_isotropic_fourth_moment/_refutation|The refutation page of L12661]] holds the outward norm argument for these two bounds. From upper capacities with an L1 error E it derives an exact lower bound for each ratio, and the resulting fractions exceed the displayed numbers.

## What low-degree diagnostics omit

For an undirected regular unit-capacity graph with normalized adjacency K and
f taking values +/-1, the supplier-sharing residual R satisfies

    R<=3sqrt(|V|)||Kf||_2.

Indeed a negative supplier v has load d(1+Kf(v))/2. Every supplier
adjacent to a positive demand has positive load. Applying
1/(1+a)>=1-a on those edges gives, at each positive u,

    1-rho_u<=Kf(u)+K^2f(u)-K(f Kf)(u).

Positive parts, Cauchy-Schwarz, L2 contraction of K and |f|=1 prove
the bound. A supplier with Kf=-1 has no positive neighbor and introduces
no used zero denominator. This model lemma is sound; native unequal
capacities and admission do not make the admitted graph regular.
The center construction handles those features directly.

Let U_l span indicators that the word contains a specified l-subset.
Counting exchanges shows that D acts on U_l modulo U_(l-1) by
d-l(n+1-l). Self-adjointness and these nested spaces give

    theta_l=1-l(n+1-l)/d, 0<=l<=min(k',n-k').

They span the slice. The exact needed norm is
sum_l theta_l^4||f_l||^2, not just low-degree position correlations.
For uniform distance-one-or-two averaging, the same D^2 identity gives
eigenvalues

    psi_l=[d theta_l^2-(n-6)theta_l-1]/(d-n+5).

Coordinate columns restricted to admitted sources are not an
orthonormal Johnson basis. Small mass only below one fixed fractional
cutoff also leaves other nonzero limiting eigenvalues.

For a concrete artificial test on J(n,n/2), take f(w)=(-1)^a,
where a counts ones in a fixed m-coordinate subset and m is even.
The uniform slice character means are

    c_l=0 for odd l,
    c_(2j)=(-1)^j binom(n/2,j)/binom(n,2j).

Degree-one correlations vanish; centered degree-two correlations are
c_(m-2)-c_m c_2, c_m-c_m c_2, or c_(m+2)-c_m c_2.
The exchange chain on a moves up with probability
(m-a)(n/2-a)/d and down with probability a(n/2-m+a)/d.
Exact rational calculation gives:

|n,m|max absolute centered degree-two correlation|mean square of K^2 f|
|---|---|---|
|100,24|<5.080e-12|>0.0048365|
|200,48|<5.353e-24|>0.0050739|

Thus the first two position-correlation tests alone do not force the
needed norm to vanish. These fields are artificial, not Collatz
counterexamples, and do not also reproduce a zero first influence moment.

Since theta>=-a0 for a0=1/max(k',n-k'),

    ||Kf||^2 <= (1-a0)<f,Kf>+a0||f||^2.

A zero first moment does yield an O(1/n) second-moment bound, but not
the random-size O(1/n^2) bound or the required fourth moment. The native
induced graph is not automatically a full regular slice.

## Exact exchange phase retains the source wrap

For a first word w with k ones and carry C, put
x=2^h+[-3^-k C mod2^h] and N=(3^k x+C)/2^h.
For an exchanged word with carry C+Delta C and its own height-h original x',

    2^h(N'-N)=3^k(x'-x)+Delta C,
    x'-x=-3^-k Delta C mod2^h,
    v2(x'-x)=min(i,j).

These follow from
[[theory/models_computation/moving_height_blocks/L12603_native_exchange_transport/_index|the exact exchange carry formula]].
For adjacent10->01 at positions i,i+1, with ell equal to one plus the
number of prior ones,

    Delta C=3^(k-ell)2^i, x'-x=2^i a,
    3^ell a+1=2^(h-i)b, N'-N=3^(k-ell)b.

The source interval chooses a and b; they are not random residues.

For x=1865171594038469733462965815,h90,k58, the1824 exchanges have
endpoint-difference residues modulo8 with counts

    237,240,221,217,246,193,236,234.

After the actual admission guards the1250 exchanges have counts

    237,240,221,0,123,193,236,0.

Uniform residues among admitted neighbors are false. These endpoint
differences are not the same function as proper second bits after tail
division. Freezes matter too: at x=83*2^72-5,h78, exactly one admitted
neighbor remains active at reveal84. Neither local observation disproves
a global weighted allowance. The center construction retains the actual
guard mask and freeze before smoothing.

## Standing

The spectral identities and scoped counterexamples are author-recorded.
The [[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/evidence/_index|exact evidence]]
reconstructs the finite native counterexample, source exchanges, and
artificial rational tests. The remaining arithmetic task is the signed
weighted native norm, including every slice mean. Neither a diagnostic
correlation nor an unguarded residue law supplies it.
