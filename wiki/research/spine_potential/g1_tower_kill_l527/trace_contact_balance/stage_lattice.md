---
name: research/spine_potential/g1_tower_kill_l527/trace_contact_balance/stage_lattice
desc: "A real-bank cone criterion and exact stage-lattice identities give an alternative sufficient route, with compatibility and cofinal box exclusion still open."
tags: []
sources: []
created: 2026-10-29T09:45:00Z
updated: 2026-10-29T09:45:00Z
---

# research/spine_potential/g1_tower_kill_l527/trace_contact_balance/stage_lattice

***

This is an alternative sufficient route to prescribed-source irrationality.
It does not replace [[theory/g1_tower/L11749_cofinal_trace_root_separation/_index|the paid-separation target]].
The weighted shortest-vector estimate in [[theory/g1_tower/L11753_trace_weighted_image_height/_index|the open image-height claim]]
is a different sufficient condition. The deductions below are author-recorded;
no equivalence to the calibration target or to the Collatz conjecture is proved.

## Contact, real bank and cone

Use the same T,h,A,B,w,G, full K_h and S=(QG-R)/X^T as in
[[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/_index|the complete trace-contact sketch]]. Put d=k+8,
zeta=2^(d+4)/a^(d+1), Sigma=(2a+40)+(3a+52)zeta,
Xi=(4-a)zeta-16. Then w=2zeta^2. If (m,s,A_s) is the prefix before
stage k, the original-bank form from
[[theory/g1_tower/L10760_one_flip_paid_space/_index|the paid prefix construction]] is

    L_U(Y)=(a^m Y+A_s)(1-w)Q(w)
           +eta 2^s zeta[Sigma Q(w)+Xi(1-w)R(w)]/32.

A shortest nonzero complete pair cannot evaluate to zero: otherwise
U=D V with V in K_(h-1) and ||U||>=(B-A)||V||>||V||. This uses Gauss
division and D(0)!=0, not saturation under an arbitrary division.
There is also a vertical exclusion: Q(w)=0 and
|S(w)|<B^(T-h+1) imply R(w)=S(w)=0. Indeed

    B^T[B^(h-1)R(w)]=-A^T[B^(h-1)S(w)],

and coprimality makes B^T divide the second bracket, whose absolute value
is smaller than B^T. For a sign source, |S(w)|<=(8/7)||Q||_1, so this
applies to the O(T)-log-height shortest pair for large k.

The block map at d>=8, g in {2,3}, a in {3,5} is

    Y -> [a^(d+1)Y+eta 2^d(a+4(2^g-1))]/2^(d+g+2).

Its inverse maps [-1,1] into [-41/50,41/50], since the largest endpoint
bound is (8192+7936)/19683<41/50. Its Lipschitz constant is at most
8192/19683<21/50. Composing these inverses from any bounded terminal
value gives a unique real bank theta_R bounded at every block end.
A compatible rational bank theta=p/q has a fixed odd denominator dividing
q at each block end. If theta=theta_R, a bounded sequence in (1/q)Z
repeats; determinism makes its subsequent parity sequence eventually
periodic. The prescribed source has unbounded odd runs and infinitely
many even steps, so theta!=theta_R. Periodic control sources fail this
nonperiodicity premise.

The exact affine split and its bound are

    L_U(theta)=a^m(1-w)Q(w)(theta-theta_R)+L_U(theta_R),
    |L_U(theta_R)|<=2^s[(22/7)|Q(w)|+w^T|S(w)|].

To check the bound use |Y_s^R|<=1, zeta<1/4, |Sigma|<67,
|Xi|<17, |G(w)|<=8/7 and R=QG-w^T S at w. Thus a sufficient
condition for L_U(theta)!=0 is

    |Q(w)|[(7/8)(a^m/2^s)|theta-theta_R|-22/7]>w^T|S(w)|.

If (m',s') denotes the prefix through this stage, then
2^s'/a^m'=w^T 2^s/a^m. Consequently cheap nonzero pairs satisfying

    |Q(w)|>=2^delta_k (2^s'/a^m')|S(w)|,  delta_k -> infinity,

cofinally make the original form nonzero for each fixed rational compatible
bank. L10760's positive ternary margin then gives a contradiction. This
cone-avoidance input is open. Being another sufficient irrationality
criterion does not establish circularity, equivalence or relative hardness.

## Correct signed stage identity and compatibility

Every contact evaluation E_h(U) lies in
Omega={(x,y,z) in Z^3:xN_G=A^T y+B^T z}, N_G=B^(T-1)G(w).
The exact stage relation is

    Y_s(1-w)+eta zeta[Sigma(1-w^T)+Xi(1-w)G(w)]/32
       =w^T(1-w)Y_s'.

For a compatible rational stage with common odd orbit denominator q this
gives an integer point

    X0=q B^2 eta zeta Xi(1-w),
    Y0=q[32(B-A)Y_s'+eta B zeta Sigma],
    Z0=-q[32(B-A)Y_s+eta B zeta Sigma],
    X0 N_G=A^T Y0+B^T Z0.

The minus sign on Z0 is essential. The evidence starts from an integer
terminal bank, inverts the whole stage, checks each intervening odd
denominator and checks this integer identity at k=3,4 for both ternary
offsets and multiplier five. An arbitrary rational stage start is not a
certificate of compatibility.

The unqualified converse from Omega membership is false. Its primitive
point (A^T,N_G,0) gives reconstructed terminal value

    Y_s'=[B eta zeta Xi y/x-eta zeta Sigma/(1-w)]/32,

of 2-adic valuation -1939 at k=3 and -8400 at k=4 for the tested
multipliers. It is not compatible. This point lies outside the small box
below, so the converse restricted to that box is unproved here, not
refuted by this example. No virtual-bank equivalence or rational height
exponent follows from the unrestricted identity.

## Exact enlarged-box test

Set mu=N_G A^(-T) modulo B^T. Let Lambda bound the shortest complete
pair norm using the full covolume, and choose an integer
C>=(8/7)sqrt(h+1)Lambda. Use the OUTWARD box parameters

    Y=C B^(h-1),  M0=C B^h 2^s'/a^m'.

For a nonzero shortest pair with |Q(w)|<epsilon|S(w)|, vertical
exclusion and the evaluation bounds put its (x,y) projection in
0<|x|<epsilon C B^h, |y|<=Y. Thus absence of points y=mu x modulo
B^T with 0<|x|<=2^delta M0, |y|<=Y supplies the cone inequality.
Replacing Y by a smaller rounded value cannot certify that implication.

The exact evidence bounds Lambda by a power of two using

    (sqrt(R_k) covol_bound^(1/R_k))^(2R_k)
      =R_k^R_k *4*(2^(k-1)+1)^(2(T-h))*(1+(h+1)^2)^R_k.

It rounds C upward and uses Euclid on (B^T,mu) to find the first
denominator whose centered residue is at most Y. The consecutive-convergent
unimodular basis and opposite-sign errors show that no smaller denominator
can have a smaller residue. The certificate is the exact integer inequality
2^delta M0<that denominator. The small-modulus checker exhausts moduli
below 120. The counts used are

    m=[(6k+46)4^k+197]/9-k^2-17k,
    s=m+(7*4^k+26)/3-7k,
    m'=m+2(k+9)T,  s'=s+[2(k+9)+7]T.

| k | ternary outward delta | multiplier-five outward delta |
|---|---|---|
|3|-1455|-955|
|4|295|5530|
|5|9477|35657|
|6|52042|168579|

The negative k=3 values are diagnostics, not box-emptiness certificates.
There is no retained exact k=7 certificate. Cofinal box emptiness is open.
A hypothetical fixed rational ternary bank's actual stage point eventually
fits these boxes: both coordinate comparisons have leading slack
((8-5log2(3))/3)kT+O(T)>0. The leading slack for multiplier five is
negative, so that containment is not asserted there. This explains a
separate stage-arithmetic sufficient route without a converse claim.

## What three coprime residuals actually give

The finite evidence at T=255,1023 has common residual gcd one on three
short retained vectors. Hence some pair separates at every nonzero clock.
It does not follow that the first pair does: for a polynomial contact-module
basis P,Q the
three vectors P,P+DQ,Q have residual crosses proportional to D,1,1,
while the first cross vanishes at w. Any statement about a specified pair
requires its separate evaluated-cross check. Cofinal cheap triples with
residual gcd one remain unproved.

These alternatives retain both offset signs and the negative multiplier-five
consumer margin. They do not exclude the actual root
Delta(s)=9(s-7)/4096 at s=7. All integrality is on the same prescribed
source; arbitrary ordinary positive-integer H1 acquisition remains separate.
