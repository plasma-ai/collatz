---
name: research/g0_cycles/trace_integrality/cofactor_slices/coupled_repair
desc: "One complete residue equation and an exact rational rank region test two-height repairs; actual ordinary hit existence remains open."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/trace_integrality/cofactor_slices/coupled_repair

***

The [[research/g0_cycles/trace_integrality/cofactor_slices/row_profiles|full row defect]]
and [[theory/g0_cycles/L2662_cyclic_cofactor_projection/_index|rational cyclic projection]]
give the following complete consumer. It does not assume the target is
integral and does not supply a successful ordinary source profile.
All results here are author-recorded.

## Simultaneous admission and original rank

Let h be a legal profile, v its positive word, K its length, A its
total, D=2^A-m^K, E=abs(D)/gcd(abs(D),abs(b)), and b/D>0.
Put c_i=m^(K-1-i)*2^h_i and R=sum_i c_i. Change two distinct native
heights i,j by z,w, and set lambda=2^z, mu=2^w. Full admission is
exactly

```text
R+c_i(lambda-1)+c_j(mu-1)=0 modulo E.
```

At ordinary positive forcing, the actual-cofactor defect identity turns
this into c_i(lambda-1)+c_j(mu-1)=2 sum_s c_s*d_s modulo D.
Every uncancelled prime power is retained in the same equation. A change
at phase zero followed by normalization multiplies the carry by a unit.

Let y be the base rational cycle and set t_i=lambda,t_j=mu,t_s=1
elsewhere. The full cyclic impulse coefficient is

```text
B_sj=(b/D)*2^(h_j-h_s)*m^(K-1-j+s),              s<=j,
B_sj=(b/D)*2^(h_j-h_s)*2^A*m^(s-j-1),           s>j.
y'_s=(y_s+B_si(lambda-1)+B_sj(mu-1))/t_s.
```

Each B_sj is positive. The exact positive-letter and strict maximum
conditions are

```text
t_s <= 2^(v_s-1)*t_(s+1),
y_s+B_si(lambda-1)+B_sj(mu-1)<M*t_s              for every s.
```

They describe a rational polygon in (lambda,mu). The required points
are pairs of powers of two satisfying the complete congruence, not
arbitrary real, integer or dyadic points of that polygon.

For noncoprime counts, smaller primitive-period targets can lower the
original rank even when maximum increases. For each proper divisor d
of K, equality of letters at s and s+d supplies linear equations in
z,w; these may define a line. The implementation retains these cases
by checking the actual primitive period and maximum of every candidate.

For K>=3, every legal pair lies in
-(A-K)<=z,w<=A-K: choose an unchanged phase, and bound each intervening
prefix sum between the number of letters and that number plus A-K.
K=2 reduces to one height after common normalization; K=1 has no
nontrivial repair. This proves completeness of the finite consumer for
each supplied profile. Rational support in the original source's
multiplication image is checked separately for every admitted descent.

## Why a real or dyadic rank margin does not supply a word

For a primitive positive ordinary source, perturb the forcing at its
unique maximum phase i by lambda=1+epsilon. The impulse coefficient
B_ii=m^(K-1)/D is strictly smaller than x_i, so the normalized state at
i decreases for sufficiently small epsilon>0; the other phases remain
below the old maximum. The maximum's outgoing exponent is at least two,
so the real letter inequalities also remain legal. Taking epsilon=D/2^N
makes the complete perturbed cofactor dyadic, but for large N the new
forcing multiplier lies strictly between 1 and 2. It is not a power.
For general forcing replace D by E; singular rational source support
still needs a separate check.

An exact nonsingular control retains that support. For the 3x-1 source
e=(1,1,1,2,1,1,4), x=(17,25,37,55,41,61,91), D=-139, perturb phase
six by lambda=395/256=1+139/256. The complete cofactor and forcing are

```text
H'=(35,103,305,907,2705,8051,24025)/2,
LH'=(-1,-2,-4,-8,-32,-64,-395/2).
```

Dividing by the proposed forcing magnitudes gives
(35/2,103/4,305/8,907/16,2705/64,8051/128,4805/79), whose maximum
is 8051/128<91. All source-cofactor and mass rows hold with signed
coefficients

```text
(93917/101120,7847/101120,21/50560,1029/202240,
 -1121/101120,-3/50560,-147/202240).
```

Nevertheless all cofactor valuations are -1, and the forcing is not a
power vector. This is a relaxed point, not a literal word. Complete
cofactor integrality, full rational support and a strict rank margin
therefore do not establish the missing discrete-power condition.

## Exact finite successes and their limits

The fixed thirteen source controls plus the ordinary fixed cycle give
2,593 arithmetic cofactors, 1,056 legal cofactors and 214 distinct
profiles counted by source, including three adjacent-row additions.
The complete consumer checks 3,769 one-height cases including zero and
9,605 legal two-height cases with both changes nonzero. It constructs
forty-nine descending source-target pairs; twenty-nine occur in no
one-height repair anywhere in this enlarged family. All forty-nine
pass every signed mass and actual source-state row. Four have singular
source matrices. Six have smaller primitive period, including a target
maximum 895 above its source maximum 811. Each target-period averaged
certificate checks every separate shift orbit.

These are control constructions, not independent samples or ordinary
positive countercycles. The source list includes the minus cycles
through 5 and 17, their negative ordinary mirrors, the five-map cycles
through 13 and 17 and their period-two target, and changed forcing.

A coprime-count simultaneous example has

```text
m=3,b=-485,e=(1,1,1,2,2,1,2,2,2,1,2), (K,A)=(11,17),
source rank (11,11771), D=-46075,E=95,
h=(0,1,2,5,6,7,9,11,12,14,15), R=487955=35 modulo 95.
```

The source-only difference envelope is reconstructed in the evidence.
At phases 1,2 the coefficients are 36,24 modulo 95. Taking z=w=1
gives 35+36+24=95 and the target

```text
v=(2,1,2,1,1,2,2,1,2,1,2),
y=(5827,4249,6131,4477,6473,9467,6979,5113,7427,5449,7931),
signed coefficients=(-4,-28,32,-4,1,14,-16,4,56,-14,16)/57.
```

The rank is (11,9467). The first increase alone is not legal. The
denominator 57 shares nineteen with E, but actual-cofactor cancellation
makes all rows valid. The target carry is 553565=665 modulo abs(D), so
this is not an ordinary b=1 admission.

For the positive b=2617 source e=(1,1,1,1,2,3,1,2,3), the profile
(0,2,4,5,7,9,10,12,14) with i=1,z=1,j=8,w=-1 gives
v=(3,1,1,2,2,1,2,1,2) and rank (9,25097), below (9,41609).
Its signed coefficients are
(688,5884,-3980,-2336,6388,5369,-580,-5902,34960)/40491, retaining
3^2 in the denominator at a period prime. The carry is 97385=5790
modulo D=13085. This extends the repair family but does not improve
the separately retained maximum-21209 control or establish ordinary
coverage.

The [[research/g0_cycles/trace_integrality/cofactor_slices/evidence/_index|evidence contract]]
regenerates these witnesses. The next implication remains open: the
same actual ordinary source must force a nonlinear profile whose full-D
defect, legal powers, original-rank region and singular support agree.
The [[theory/g0_cycles/L2664_binary_two_height_isolation/_index|binary sparse isolation theorem]]
closes one particular fifth-repair application, not this general route.
