---
name: theory/models_computation/moving_height_blocks/L9770_source_dependent_reserve_families/_proof
desc: |
  Lift a known native carry orbit through the original ternary factor, pay its exact affine price, and retain the remaining boundary and price obstructions.
tags: []
sources: []
created: 2026-10-28T18:34:45Z
updated: 2026-10-28T18:34:45Z
---

# theory/models_computation/moving_height_blocks/L9770_source_dependent_reserve_families/_proof

***

## Native carry lift

Let the specified orbit of d have valuations a_1,...,a_t and
partial sums E_i, with E_t=E. Extend it to r edges by the r-t
raw edges at 1, each of valuation 2. This is a statement about
the carry alone. Put H=E+2(r-t) and

\[
u=2^{H+\delta}X+d,\qquad
p=(2/3)^s(u+1)-1.
\]

The congruence in the statement makes (u+1)/3^s an even positive
integer. Hence p is positive and odd, and its first s valuations
are exactly 1. Indeed its i-th point for 0<=i<=s is
2^(s-i)3^i(u+1)/3^s-1, whose next numerator has valuation 1
when i<s. The resulting point is u.

Starting at u, follow the r-edge carry word. At its i-th point
the affine part is

\[
2^{H+\delta-E_i}3^i X,
\]

and the constant is the carry's i-th point. Before each division,
the affine contribution is divisible by at least one more power
of 2 than that division requires, because H>=E_i and delta>=1.
Thus each valuation is exactly the carry's prescribed valuation;
adding the even affine contribution does not change its odd quotient.
All intermediate integers are positive. After r edges the result is
2^delta 3^r X+1=2^delta x+1. The full incoming path therefore has
q=r+s native edges. It never relies on substituting rational lifts.

The exact price is

\[
p=\alpha x+\beta,\qquad
\alpha=\frac{2^{H+\delta+s}}{3^{r+s}}<1,\qquad
\beta=\frac{2^s(d+1)}{3^s}-1<0.
\]

This proves p<x, alongside the previously proved positivity.

## Meeting the original and its actual boundary

For delta=2, the identity 3(4x+1)+1=4(3x+1) gives
S(4x+1)=S(x), with exact native valuations for every positive odd x.
The meeting occurs at the first original edge, at or before B(x).

For delta=1, compare m=2n+1 with the reference point n. A reference
valuation 1 preserves the pair m'=2n'+1. A reference valuation 2
gives m'=4n'+1; the next edge coalesces by the preceding identity.
Thus M0 coalesces after three edges and M1 after four. Their
valuation sums up to the meeting are 4 and 5. Their native source
residues modulo 256 are respectively 91 and 167, so every positive
source has floor(log2 x)>=6. The meeting precedes the first boundary.

Append the original tail from this meeting to B(x). Its incoming
length is q+T, with the original T and its own height guards.
The incoming minimum at that depth is at most p<x. Common-tail
transport also preserves the payment at every later boundary, with
the same original x and the same initial q.

## Unbounded classes and two carry choices

For fixed parameters, the congruence is a single class for X modulo
3^s. It is a unit exactly when 3 does not divide d+1. Any prescribed
finite native M-word determines an odd source class modulo 2^(A+1),
where A is its total valuation. Multiplication by 3^r is invertible
there. The Chinese remainder theorem therefore gives unbounded
positive odd X in both classes and v3(x)=r exactly. This is a family
of actual finite integer paths, not one infinite path.

For d=1, H=2r. With delta=1 the least admissible q=r+s is the
least integer satisfying 2^(r+q+1)<3^q. Equivalently,
q=ceil((r+1) ln 2 / ln(3/2)); the second price inequality then
holds too. In particular q grows as (ln 2 / ln(3/2))r. The case
r=1 gives s=3 and the two progressions of L9765. The general
construction therefore permits arbitrarily high ternary valuation;
it is outside the reserve r+4 obstruction of L9769 for large r.
These two claims are comparisons, not premises of the proof.

The native path of 27 to 1 has 41 edges and valuation sum 70.
Its exact valuation word is

    1,2,1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3,1,1,2,
    1,2,1,1,1,1,1,3,1,1,1,4,2,2,4,3,1,1,5,4.

The evidence replays this word. For r>=41 it gives H=2r-12.
For delta=1 the least reserves at r=41,48,64,96 are respectively
52,64,91,146. At r=64, the carry-1 branch instead needs 112.
The carry-27 congruence forces X=1 modulo 3, whereas the carry-1,
delta=1 branch forces X=2 modulo 3. Thus the new carry also reaches
a different original unit class. A finite carry library does not
by itself cover all higher ternary digits.

## Why local reuse cannot pay a binary path

Suppose 3 divides the original x and its native path follows a
finite M-word. Every nonempty reference prefix is above x: each
complete letter has linear coefficient 243/128>1, every nonempty
letter prefix has coefficient at least 9/8, and every carry is positive.

At a positive-depth point n, 3 does not divide n. Hence applying
the preceding construction locally forces r=0, t=0 and d=1.
Let c be the length of the consecutive valuation-1 run ending at n.
At its head z, either z=x, so z+1 is a unit modulo 3, or the
preceding valuation is 2, so z=1 modulo 3 and z+1 is again a unit.
An edge of valuation 1 satisfies S(z)+1=3(z+1)/2. Consequently
v3(n+1)=c exactly.

For delta=1, an integral candidate with s>=1 requires s<=c.
Reversing these s actual valuation-1 edges gives an earlier reference
point w>=x and

\[
p=2(2/3)^s(n+1)-1=2w+1\ge2x+1.
\]

For delta=2, no positive s is possible if the last reference
valuation was 1, since n=2 modulo 3. If it was 2, let z be the
head of the preceding run of c valuation-1 edges and let n_- be
the point immediately before that valuation 2. Then

\[
2n+1=\frac{3(n_-+1)}2
     =(3/2)^{c+1}(z+1),\qquad v_3(2n+1)=c+1.
\]

Thus s<=c+1 and

\[
p+1=2(3/2)^{c+1-s}(z+1)\ge2(z+1).
\]

Again p>=2x+1. This is an exact failure of the unchanged original
price. Giving a local branch more depth does not fix its lack of
an integral smaller source. The argument does not exclude other
paired carries or acceptance after leaving the binary word.

## An actual first boundary excludes every reserve

The original path is

    603,905,679,1019,1529,1147,1721,1291,

with valuations (1,2,1,1,2,1,2). Their sum is 10; the previous
sum is 8 and floor(log2 603)=9. Hence this is exactly B(603)=1291
at T=7.

The retained asset `../evidence/assets/adaptive_closed_base.json`
lists a set F of 459 positive odd integers. The checker independently
verifies that every positive odd integer below 603 lies in F,
that S(F) is contained in F, and that 1291 does not lie in F.
These three finite properties imply by induction on any forward
time that no such source ever reaches 1291. They exclude all
incoming depths, without an inverse-search cutoff or a convergence
assumption. The native seven-edge path supplies the attaining
source 603, so m_D(1291)=603 for every D>=7.

The second actual boundary is 461<603. Thus this first-boundary
obstruction neither refutes D16 nor prevents later-boundary payment.

## Controls and remaining gap

The construction uses the native 3x+1 identities, the specified
positive carry orbit to 1, and its exact valuations. For 3x-1,
4x+1 is not the same successor identity. For 5x+1 the native
carry orbit of 27 is not the one displayed here, and S(1) is not
1. The corresponding incoming-envelope tests still leave the
control minima unpaid; accepting 13 via 5 or 27 via 17 does not
make those smaller control sources converge.

The seven retained originals are outside the tested delta=1,
carry-1 family and retain their literal first boundary descents
7,8,12,3,3,4,14. These finite calibrations do not establish
universal coverage. Selecting a cheap, native incoming source for
every original at some later boundary remains open, as does D16.
