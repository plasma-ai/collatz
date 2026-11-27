---
name: theory/g2_divergence/L4374_phase_source_amplification_tuning/_proof
title: "Proof: Primitive source amplification and fixed-value tuning"
desc: "Linear-cost primitive phase annihilators retain a prescribed source, while independent unit-jump combinations tune full primitive height to the fixed-seed consumer boundary."
tags: []
sources: []
created: 2026-10-27T00:02:51Z
updated: 2026-10-27T00:02:51Z
---

# Proof: Primitive source amplification and fixed-value tuning

***

Fix a positive integer z_0. Put rho=log_3 2, K_s=ceil(s rho),
H_s=3^K_s/2^s, and for 1<=x<3 set

```text
N_s(x)=floor(R H_s x)          if H_s x<3,
       3 floor(R H_s x/3)     otherwise.
```

These are L4368's aligned phase rows. For actual clean columns,
C=1+c_infinity, R=(z_0+c_infinity)/C and x=C alpha'_t.

## Source amplification at linear coefficient cost

For fixed R the joint partition of rows 0,...,m, with clock boundaries
included, has at most J_R(m+1)+1 cells for some finite J_R: each row
has a bounded number of floor jumps and one clock boundary. Its widest
cell (a,b) has width w>=2/[J_R(m+1)+1]. Every value row and clock
profile is constant there. Choose phases near

```text
x_1=a+2w/10,  x_2=a+w/10,
x_3=a+9w/10,  x_4=a+7w/10.
```

Let delta_1=x_1-x_2>0 and delta_2=x_3-x_4>0. With

```text
p=max(1,ceil((C s_*-delta_2)/(delta_1+delta_2))),
gamma=(p,-p,p+1,-p-1),
```

every row through m vanishes. The vector is primitive since
gcd(p,p+1)=1. Its source is
[p delta_1+(p+1)delta_2]/C>=s_* and its l1 norm is O_(R,C,s_*)(m).
Choosing small open neighborhoods preserves positive gaps comparable to w
and the cost bound; p can be chosen after sampling the actual phases.

L4367 supplies arbitrarily long clean consecutive original-pd blocks in
the unbounded-depth H2 branch under finite deposits. For each fixed m,
an irrational rotation segment of a sufficiently long fixed length visits
each of those open intervals, uniformly in its initial phase. Thus all
four phases can be actual starts from the same orbit. L4369 supplies a
finite odd-firing horizon for primitive relations of each fixed span on
sufficiently late banks. Choose the span first, then its firing horizon,
then the long clean block. No quantitative onset in m is claimed.

This repairs small source. It does not estimate full primitive height.
Exact V control examples retain source at least one with linear
coefficients and nonzero first images, without growing surplus.

## Independent fixed-value tuning

L4370's isolated-jump argument supplies a jump belonging to row m alone,
of size J in {1,-1,3,-3}. In a fixed jump orbit, all but at most one such
order are interior. The mesh of the joint phase partition tends to zero:
it contains longer initial segments of the translates of a fixed jump
under an irrational rotation.

Choose two pairs, each straddling the isolated interior jump. Their
positive source gaps s_1,s_2 may be distinct. Both pair vectors have
zero value before m and value J at m. For any integer p,

```text
gamma=(p,-p,1-p,p-1),
S=s_2+p(s_1-s_2),   N_0=...=N_(m-1)=0,   N_m=J.
```

The vector is primitive. Take p nearest to
[J/(z_0 H_m)-s_2]/(s_1-s_2). The first scaled source s=H_m S obeys
|s-J/z_0|<=H_m|s_1-s_2|/2, which tends to zero as the cells shrink.
The two complete pair directions are independent: they have the same
nonzero value J and unequal source. For large orders p is neither zero
nor one. Their small cell width, not just m, determines the cost.

For actual clean starts with latest time T, the full pairs obey

```text
A_m=3^K_m A_0,   B_m=2^(T+m)J-z_0 A_m.
```

The odd part h of gcd(A_m,B_m) divides |J|. If |J|=3, K_m>=1
gives the reverse divisibility; if |J|=1 there is nothing to prove.
Thus h=|J| in both cases. The entire even content is still divided out.
The complete content identity of L4360 gives kappa=1 and

```text
2^sigma=|J|/(|s|+|J-z_0 s|) <= z_0.
```

As s approaches J/z_0 this ratio tends to z_0. This proves the stated
critical limit. For actual realizations in the unbounded-depth branch,
choose the four intervals around the selected jump, apply L4367 at each
fixed order, and tune after sampling, as above. Bounded-depth coverage
is not inferred.

## Controls and the remaining link

The freely chosen phase columns need not be an integer orbit. The full
height statement uses actual prefixes of one fixed seed, not refreshed
realizers. Fixed V seeds one, two and 27 test every coefficient, residue,
constant, complete gcd and the rational height identity. Their finite
realizations do not settle the original +1 admissibility gap. Signed
positive cycles still refute an unconditional nonvanishing inference, and
the changed quinary multiplier changes the phase and first-failure laws.
Neither this explicit critical limit nor the integer consumer is a
universal barrier to a conditional H2 contradiction argument.
