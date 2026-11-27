---
name: theory/g2_divergence/L4370_last_phase_target_small_source/_proof
title: "Proof: Constant-cost last-phase targets have small source"
desc: "Two full-phase columns realize 3e_m at coefficient cost at most six, but the corresponding actual sources tend to zero and every later nonzero surplus is bounded above by a quantity tending to zero."
tags: []
sources: []
created: 2026-10-26T22:00:00Z
updated: 2026-10-26T22:00:00Z
---

# Proof: Constant-cost last-phase targets have small source

***

For R>=1 put rho=log_3(2), K_s=ceil(s rho), H_s=3^K_s/2^s.
For 1<=x<3 define the aligned integer row

```text
N_s(x)=floor(R H_s x)              if H_s x<3,
       3 floor(R H_s x/3)         if H_s x>=3.
```

The phase parameter is x=3^b, 0<=b<1. On an actual clean start t,
x=(1+c_infinity)3^O'(t)/2^t and R=(z_0+c_infinity)/(1+c_infinity).
For a full-phase lattice no actual realization is assumed. Every finite
row set is constant on finitely many half-open phase cells, and each cell
value occurs in its interior.

## Isolated jumps and source collapse

For every R>=1 and
m>=1, the last value target 3e_m has a completion using two full-phase
columns with coefficient l1 at most six. This sharpens the full-lattice existence statement for
this one target, but it is a repetition construction.

To see it, work with the finite jump orbits of F from L4368. In an
orbit whose jumps have odd numerators, take the jump with maximal integer
rotation index d. The jump at index d+m among the rows 0,...,m belongs to
row m alone: an earlier row would require an original jump of index >d.
At an interior phase this jump has size 1, -1, or 3. The adjacent phase
columns therefore differ by one of these multiples of e_m. Multiplying
their difference by at most three gives 3e_m.

Such an odd-jump orbit always exists. If the boundary coefficient c is
0, 1, or -1, every nonzero jump in any orbit has odd numerator. If c=-2,
write R=a+r, a>=1, 2/3<r<1. The interior integer boundaries include
a+1,...,3a+2. They cannot all belong to one multiplicative 2,3 orbit:
consecutive integers would force their common part prime to six to be
one, but this interval contains an integer greater than one coprime to
six (for a=1 use five; for a>=2 use its six consecutive residues).
There are consequently at least two interior jump orbits, and one does
not contain the even boundary jump. Use that orbit.

If the isolated jump occurs at the circle cut, use three times the first
phase column minus the last instead. The lifted row-m jump there has
size one for m>=1; this combination gives 3e_m and has coefficient l1
four. The other rows have zero lifted jump. This endpoint convention is
necessary; ordinary subtraction across the cut would be wrong.

For an actual clean bank containing samples in these phase cells, the
initial source S=sum_i gamma_i 3^O'(t_i)/2^t_i is nonzero.
At an interior cut it is a nonzero multiple
of x_+-x_-; at the circle cut it is proportional to 3x_low-x_high>0.
The conversion factor is 1/(1+c_infinity). Thus this is a genuine
source-surviving, prescribed odd-next value selector whenever its two
columns occur at actual starts.

However, the joint phase partition mesh tends to zero as m grows: it
contains the first m translates of at least one fixed interior jump
under the irrational rotation. The two adjacent cells in this
construction, or the two cells at the circle cut, therefore have
combined width tending to zero. With the bounded coefficients above,

    S_m -> 0.

L4365 now applies to the complete image at EVERY nonzero shifted value:

    sigma <= -log_2(1-3 z_0 |S_m|) -> 0.

Here sigma=v_2(a z_0+b)-log_2(|a|+|b|) after dividing the
complete pair by gcd(A,B), and the displayed upper bound applies once
3z_0|S_m|<1. Because m>=1, its initial value N_0 is zero,
as required by L4365.

The proposed inference "a bounded integral target multiplier and
constant coefficient cost yield a primitive-height supplier" is thus
false for this construction. Its exact failure is small source, not
loss of nonvanishing or an uncontrolled odd multiplier. This is not a
refutation of growing, non-scalar combinations of different cells.

## Controls and integrality

The two-column identity is an abstract lattice fact. Its application
uses actual clean starts on one fixed seed and the full pullback, not
separate realizers for each order. The source-collapse estimate includes
all odd content and applies on the same indices as nonzero evaluation.
The full-digit V control also admits such completions without growing
surplus; the result is a failure of this construction, not a proof or
refutation of L528.
