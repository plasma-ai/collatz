---
name: theory/g0_cycles/L720_finite_depth_three_corner_band/_proof
desc: |
  Proof of L720 by invariant residue cylinders, exact finite exhaustion,
  a band-wide threshold bound and the necessary cycle equation.
tags: []
sources: []
created: 2026-09-13T06:20:00Z
updated: 2026-09-13T12:23:03Z
---

# theory/g0_cycles/L720_finite_depth_three_corner_band/_proof

***

This is an author-recorded proof of [L720](_index.md). Detailed invariant
residue formulas, a complete finite construction and its exact witness are
retained with the
[[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3/_index|depth-three research argument]]. The code rederives the
depth-one and depth-two pieces; no L718 count or L620 certificate implication
is taken as a premise. F here denotes the rational N/Delta, not floor(F).

## Geometry and the actual crossings

The band edges and first-order congruence supplied by L369 give exactly

    v_min=5358340334460319, v_max=5358877362296427,
    v_max-v_min+1=537027836109, x=2^21 v-1.

The ones-run identity sends an odd value 2^s u-1, u odd, through s-1
letters equal to one and then the letter 1+v_2(3^s u-1). Applying it
three times to the variables in the statement locates the crossings at
j_1=s, j_2=s+h and j_3=s+h+t, with excess jumps d,e,f. All those valuations
are finite and positive except that g may be zero, because the intermediate
odd orbit values are positive integers. Thus the algebra concerns every
actual candidate, without assuming any candidate lies on a cycle.

## Finite residue partition

For odd A, the condition v_2(Au-1)>=k is exactly the single class
u=A^(-1) mod 2^k. Pulling this congruence back through the definitions
successively gives the classes fixing g, d, h, e, t and a lower bound on f.
At a fixed earlier profile (g,d,h,e,t), the tail f>=w is a single phase
class modulo 2^(g+d+h+e+t+w). The inverse residues and their derivation
are given in Lemma 1' of the retained argument. The odd inner quotients
force the earlier exact valuations, so a tail never silently weakens an
earlier equality. The conditions t>=1 and f>=1 are automatic and must
not cause an extra binary split.

Set alpha_1 and alpha_2 to the first one and two terms of alpha_3. These
sums increase strictly as crossings are added. The depth-one firing
tails are d>=dmax(g)+1. At a surviving fixed (g,d,h), depth two fires
on e>=e_0. At a surviving fixed (g,d,h,e,t), depth three fires exactly on
f>=f_0. In the last case put

    T=3^(1+g+h+t), A_2=T alpha_2,
    B=2^(d+e)2^(1+g+h+t), m=floor((T-A_2)/B).

Then (2^f-1)B>T-A_2 is equivalent to 2^f>=m+2, so
f_0=bit_length(m+1). The same formula with the last term removed gives
e_0. The numerator 3^E_i alpha_i is even and its denominator 3^E_i odd;
there is no alpha_i=1 tie.

Every finite class v=c mod M in [v_min,v_max] has exact occupancy

    floor((v_max-c)/M)-floor((v_min-1-c)/M).

The construction retains each early firing tail and, for each occupied
surviving exact prefix (g,d,h,e,t), both its whole support W and its
firing subcylinder J. The nonfiring support is W minus J, intersected
with the phase interval. Exact-valued classes partition each enclosing
tail. A chain stops only when its entire remaining tail has zero finite
occupancy; an empty exact class is skipped. This preserves deeper occupied
classes even across empty intermediate exact classes.

The retained witness has 3685 early firing records and 137670 third-level
records, each carrying W and J. These give 279025 cylinder descriptions.
The checker verifies every class, subcylinder inclusion, pairwise disjoint
accounting supports and every individual endpoint count. It checks the
partition identities inside each prefix and at the whole-band level,
including that the union of early tails and whole W supports exhausts
[v_min,v_max]. The sum of the retained firing occupancies is
501465628781; the W-minus-J occupancies sum to 35562207328. Thus no phase
is omitted or counted twice, and the latter set is exactly alpha_3<1.
A second bounded rectangular recount reproduces the totals without
adaptive stopping. The complete exact data, rather than a sampled success
record, supplies this finite computation in the proof.

## Uniform threshold and proper depth

The phase interval contains no multiple of 2^40, so g<=39. With
X=3^(21+g) floor(v/2^g), monotonicity of
3^(21+g) floor(v_max/2^g) in g gives

    X<=M=3^60 floor(v_max/2^39)
        =413186619708532335653827840410147 < 2^109.

Here floor(v/2^g)=u exactly. Since d>=1, y+1<=(X+1)/2<=2^108,
so d,h<=108. Also

    2^108 3^h u'=2^(108-h)3^h(y+1)<=3^108 M<2^280.

Hence 3^h u'<2^172 and e<=172. Since e>=1, z+1<=2^171,
so t<=171 and 3^t u''<=3^171<2^272. Thus f<272, and safe bounds are

    D_3<=552, E_3<=319, D_3+2E_3<=1190, j_3<=339<K.

Consequently

    (2^D_3-1)3^E_3<2^1190<2^((K-20)/2)<(3/2)^(K-20),

using (3/2)^2>2. This proves H_3 for every candidate, including those
inside tails that do not fix the exact final jump. The same bound supplies
the finite ranges in the separate recount. It is a deterministic bound,
not a probability or a maximum observed in a sample.

## The local cycle-equation contradiction

Put G(j)=2^j 3^(K-j)-2^K and

    P_3=(2^d-1)G(s)+2^d(2^e-1)G(s+h)
        +2^(d+e)(2^f-1)G(s+h+t), beta_3=2^D_3-1.

Telescoping the coefficients and using the definition of alpha_3 gives

    P_3-N q^20=2^K((3/2)^(K-20)(alpha_3-1)-(beta_3-q^20)).

If alpha_3>1, then alpha_3-1>=3^(-E_3). H_3 makes the right-hand
side at least 2^K q^20>0. If alpha_3<1, it is negative, since
beta_3-q^20>0. Thus the finite event is exactly the firing event.

For the first K letters of the actual odd orbit let c_j be their
cumulative valuation, c_0=0, and D(j)=c_j-j. The nonnegative expansion
supplied by L369 is

    S(w)-N=sum_(j=0)^(K-1) 3^(K-1-j)2^j(2^D(j)-1).

The quantity D(j) is the excess after the first j letters; it jumps at
j_1,j_2,j_3 by d,e,f. Grouping terms gives

    P_3=sum_(j=0)^(K-1) 3^(K-1-j)2^j(2^min(D(j),D_3)-1)<=S(w)-N.

This is valid because the crossings occur before K. If x were a minimum
of a cycle in the fixed cell, its actual K-letter word would have total
valuation A, and L2's necessary equation would give x Delta=S(w).
But x<=b_20<=F(1+q^20) implies

    x Delta-N<=N q^20<P_3<=S(w)-N,

a contradiction. This proves the exclusion for every counted firing.
No conclusion about other certificates on the 35562207328 nonfirings
is used or obtained. The proof is author-recorded and uses no Haar law.
