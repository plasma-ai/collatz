---
name: theory/models_computation/guarded_mod8/L1212_zero_count_mask_chain_obstruction/_proof
desc: "Triangular carry loops, exact digit-residue steering and increasing guarded endpoint values."
tags: []
sources: []
created: 2026-10-24T19:40:00Z
updated: 2026-10-24T19:40:00Z
---

# theory/models_computation/guarded_mod8/L1212_zero_count_mask_chain_obstruction/_proof

## 1. Definitions and finite-upper consequence

Use the definitions in the statement. Write Z_int for the sum over
INTERNAL zero runs, including empty runs between adjacent ones. First
construct the specialization Y_X6(w)=1 for even z(w) and Z_int(w) for
odd z(w). Sections 6--9 extend the construction to every stated mask.
Fix L,H>=1. In the specialization put s=9 and
n_j=9^j*2^(s+3(L-j))*t-5; the construction chooses odd t divisible by 3.

If (U,Y) were weak on each underlying step, then U would be weak on
each whole segment. A strict increase of Y across a segment forces
a strict decrease of U across it: if the upper endpoint values were
equal, they would be equal throughout, and the lower value would be
weak throughout. Taking L at least the cardinality of the image of U
contradicts the resulting L strict upper drops. This uses only finite
image and the total order, not automaticity.

All carries below read input bits least significant first. Actual
weighted words and canonical numerals are read most significant first.
Zero counts and lengths of internal zero runs are invariant under reversal.

## 2. Simultaneous carries for all endpoints

Write a_j=9^j and Q=9^L. Read the finite binary digits of t least
significant first. The transducer for q_j=a_j t-1 starts with carry -1;
on input b in {0,1}, it emits (c_j+a_j b) mod 2 and replaces c_j by
floor((c_j+a_j b)/2). Fix the first input bit to 1. Its first output
bit is zero and its new carry is (a_j-1)/2.

Thereafter all carries are encoded by one C in {0,...,Q-1}:

    c_j = floor(C / 9^(L-j)),
    C -> floor((C+Qb)/2).                              (JC)

Initially C=(Q-1)/2. Division and flooring show that (JC) preserves
every c_j identity. Equivalently, after p input bits of value u>=1,
c_j=floor((9^j u-1)/2^p)=floor(9^j u/2^p): the nonzero residue
9^j u mod 2^p is at least 1 when u is odd. Taking the largest carry
and flooring again gives exactly (JC).

Every C can be driven to every D by a bounded finite word. For d with
2^d>Q, the final carry after a d-bit word of integer value v is
floor((C+Qv)/2^d). Choosing

    v = ceil((2^d D-C)/Q)

gives a valid v in {0,...,2^d-1} and final carry D. Before this reset,
read d+1 ones. They drive C to Q-1, because its deficit from Q-1
halves with flooring. At Q-1, every output transducer emits 1 on a
further input 1. Thus the combined padding word contains an output 1
for EVERY j and then reaches the desired carry. Pad length depends on
L but not on any later repetition count.

This common 1 is essential: it prevents two long zero blocks from
joining into a longer uncontrolled zero run.

## 3. Carry loops with a triangular effect on the outputs

There is a common zero loop at C=0: input 0 emits 0 at every j and
leaves every carry fixed. Call its repetition count k_0.

For 1<=i<=L put

    P_i = 2*3^(2i-1),       H_i=P_i/2,
    V_i = (2^P_i-1)/9^i,   C_i=9^(L-i).

These are integers. Indeed

    v_3(2^(3^r)+1)=r+1

follows inductively from a^3+1=(a+1)(a^2-a+1), since for a=-1 mod 3
the second factor has valuation exactly 1. Taking r=2i-1 gives
2^H_i=-1 mod 9^i, and the valuation is exact. In particular V_i is
prime to 3.

Read the P_i-bit word of value V_i at carry C_i. It is a loop because

    C_i+Q V_i = 2^P_i C_i.

Its output at j is calculated without a statistical approximation:

- If j>=i, the initial carry is 9^(j-i), and
  9^(j-i)+9^j V_i=2^P_i 9^(j-i). The output is 0^P_i.
- If j<i, the initial carry is zero and the output has integer value
  (2^P_i-1)/9^(i-j), padded to P_i bits. It is a binary period of
  1/9^(i-j), repeated as necessary.

Every earlier output has exactly H_i zero bits and H_i one bits, with
H_i odd. To see the balance directly, set B=2^H_i and
c=(B+1)/9^(i-j), an odd integer. Then

    (B^2-1)/9^(i-j) = (c-1)B + (B-c).

The two H_i-bit halves are complementary. Also the cyclic zero runs
in a binary period of 1/d, d odd and greater than 1, have length at
most floor(log_2(d-1)): during r consecutive zero digits a nonzero
division remainder doubles r times while staying below d. Hence the
earlier outputs have a bound on zero-run length independent of k_i
when this loop is repeated k_i times.

We now have a precise directional effect: loop i creates arbitrarily
long zeros at outputs i,...,L while all earlier outputs receive a fixed
nonconstant period with bounded zero runs.

## 4. Independently setting every acceptance parity

Assemble the input word as follows, in least-significant-first order:
the initial 1; a common-1 padding to carry 0; the k_0 zero loop;
for i=1,...,L, a common-1 padding to C_i followed by k_i copies of its
loop; finally sufficiently many ones to reach Q-1 and emit a final
output 1 at every j. Each loop returns to its starting carry, so every
padding and the final carries are independent of all counts.

The highest input bit is 1. The canonical output q_0=t-1 has that
highest output bit 1; for j>=1 the remaining carry a_j-1 is appended
as a fixed binary prefix. There are therefore no variable discarded
leading zeros in the parity calculation.

Let p_j be the zero-bit parity of q_j when all loop counts are zero.
The calculation in Section 3 proves that adding one copy of loop i
flips precisely p_0,...,p_(i-1). Adding one copy of loop 0 flips all
p_j. Thus the final zero-bit parities are

    p_j + k_0 + sum_(i>j) k_i                         (mod 2).

Choose

    k_0 = p_L                    (mod 2),
    k_i = p_(i-1)+p_i             (mod 2),  1<=i<=L.  (PC)

All core parities are then zero. Choose k_0 to be 1 or 2 with the
required parity; it stays bounded. The other counts can be arbitrarily
large in their prescribed parity classes.

We also need a positive unit SOURCE, not only unit later endpoints.
Every P_i is even and every V_i is prime to 3. Increasing k_1 by
2 adds, modulo 3, a nonzero constant times 2 V_1: the higher input
pieces shift by 2P_1 bits and hence have the same factor modulo 3.
The three choices k_1, k_1+2, k_1+4 therefore attain all residues of t
modulo 3 while preserving (PC). Choose the one making t=0 mod 3.

Since s+3(L-j)>=9,

    n_j = (9^j t-1) 2^(s+3(L-j)) + (2^(s+3(L-j))-5).

The displayed fixed suffix has exactly one zero bit and begins with 1.
Every core has an even number of zeros, so every n_j has odd zero-bit
parity. All endpoints are consequently in X6's accepting heavy class;
none uses the value-1 branch as a claimed heavy endpoint.

## 5. Increasing values, with all joins controlled

Let N tend to infinity with L fixed. Choose each k_i satisfying (PC)
so that

    R_i := k_i P_i = iN+O_L(1).

Rounding to the nearest permitted count costs at most 2P_i. The
modulo-3 adjustment costs at most 4P_1. These bounds are independent
of N. The total input and endpoint lengths are O_L(N).

At output j, loops i<=j supply zero blocks of lengths R_i. Loops i>j
have uniformly bounded cyclic zero runs. The common output 1 in each
padding separates the loop blocks, and every padding, initial piece,
final carry and fixed suffix has bounded length. Thus for a constant
C_L independent of N, the longest zero run in n_j is at most
jN+C_L (at j=0 it is at most C_L). Since there are O_L(N) runs,

    Y_X6(n_j) <= C_L(N+1) 2^(jN+C_L).

For j>=1, loop j is bracketed on both sides by output ones, so it is
part of an INTERNAL zero run of length at least R_j. Because the
acceptance parity was set above,

    Y_X6(n_j) >= 2^R_j >= 2^(jN-C_L).

For sufficiently large N the latter exceeds the upper bound for
Y_X6(n_(j-1)), simultaneously for 1<=j<=L. This proves the strict
increases. It does not assume that a point already containing a heavy
window has the same small polynomial bound as the first source.

The actual orbit identity is

    2^S u-5 -> 3*2^(S-1)u-7
             -> 9*2^(S-2)u-10 -> 9*2^(S-3)u-5.

It has parities 110 for S>=3. With s=9, there are enough further
110 blocks after n_L to check every E4 guard. Every intermediate
point is positive and at least n_0, and n_0 tends to infinity with
N. Since t=0 mod 3, n_0 is a unit, and all subsequent shortcut
points are units. This proves the theorem for every H using finite
positive integers, not a 2-adic orbit.

## 6. Digit-sum independence by valuations

Let a_0<...<a_L be distinct positive odd integers. For every prime p,
the functions n -> s_2(a_j n), n>=0, are linearly independent over F_p.
Here is an elementary proof at exactly the needed scope.

Suppose F(n)=sum_j c_j s_2(a_j n) is identically zero modulo p and
let s be the largest index with c_s nonzero. The exact increment
formula s_2(k)-s_2(k-1)=1-v_2(k) gives

    F(n+1)-F(n)
       = sum_(j<=s) c_j [a_j - sum_(r=1)^a_j v_2(a_j n+r)]. (DI)

Among all rational shifts r/a_j in (DI), the shift 1/a_s is unique:
for j<s even the smallest shift 1/a_j is larger. For arbitrarily
large K choose a nonnegative integer n_K with

    v_2(a_s n_K+1)=K.

This is possible because a_s is odd: prescribe its residue modulo
2^(K+1). For every other (j,r), write

    a_j n_K+r = a_j(n_K+1/a_s) + (r-a_j/a_s).

The second summand has a fixed finite 2-adic valuation, since
a_s r-a_j is nonzero. For K above all these finitely many valuations,
the valuation of this sum is exactly that fixed valuation. Hence (DI)
at n_K is C-c_s K modulo p, with C independent of K. It is zero
for both K and K+1, forcing c_s=0, a contradiction. No equidistribution
or asymptotic correlation theorem is consumed.

The same argument works with coefficients modulo any integer; the
prime-field formulation suffices for the next finite-group argument.
The oddness of every a_j is essential to the residue choice.

## 7. Full zero-residue control at common carry zero

Return to a_j=A^j, Q=A^L. At common carry C=0, any d-bit input of
integer value u with Q u<2^d returns to C=0. Its output at j is the
d-bit expansion of a_j u, so its zero-count vector modulo m is

    z(u,d) = (d-s_2(a_0 u), ..., d-s_2(a_L u)) mod m.   (ZC)

These loop vectors generate the WHOLE group (Z/m)^(L+1), for every
m>=2. If their subgroup were proper, its finite abelian quotient
would have a nonzero homomorphism to F_p for some prime p dividing m.
That would give a nonzero coefficient vector c annihilating every
loop. The zero loop u=0,d=1 forces sum_j c_j=0. Applying the
annihilator to (ZC), for any u and a sufficiently large d, then gives

    sum_j c_j s_2(a_j u)=0 mod p for every u>=0,

contradicting Section 6. Thus a finite collection of loop words
spans all residue vectors. Negative coefficients are realizable by
nonnegative repetitions, since each vector has order dividing m.
One may select repetition counts between 0 and m-1.

This is an effective finite existence statement. Enumerate u,d and
the generated subgroup until it is full; the proof guarantees that
this stops for each fixed A,L,m. No uniform numerical bound on the
largest needed u is asserted or needed for the mathematical result.

Insert these steering words after the fixed padding to C=0 and
before the heavy loop blocks. They return every carry to zero, so
the rest of the output words and all final carries are unchanged.
Their lengths and repetition counts are bounded in terms of A,L,m,
independently of the large heavy-window parameter N. They can set
every canonical core zero-count residue to any desired value. A
fixed leading output 1 remains above them, so no leading-zero
truncation invalidates this vector calculation. Their finite extra
zero runs only change the constants in the growth bounds.

## 8. Unit-source compatibility for an arbitrary modulus

Write m=3^v m_0, with m_0 prime to 3. Choose an even a with
a-1>=v and put A=3^a. The heavy zero loops now have

    P_i=2*3^(ai-1),        V_i=(2^P_i-1)/A^i.

Their zero counts are P_i/2 at earlier outputs and P_i at later
outputs, as in Section 3. Increasing k_1 by m_0 preserves EVERY
zero-count residue modulo m, since both P_1/2 and P_1 are divisible
by 3^v. But V_1 remains prime to 3 by the exact valuation argument.
Because P_1 is even, the three choices

    k_1, k_1+m_0, k_1+2m_0

attain all input residues t modulo 3. Make this adjustment AFTER
the steering of Section 7 and choose t=0 mod 3. It has bounded
cost independent of N and preserves all desired acceptance residues.

The endpoint formula becomes

    n_j = A^j 2^(9+(3a/2)(L-j)) t - 5.

Each segment has parity (110)^(a/2); positivity, units, arbitrary
cutoff and every E4 guard follow exactly as in Section 5.

## 9. The resulting obstruction theorem

Let Z_int(w) be the sum of 2^r over the zero runs BETWEEN consecutive
ones of w. Fix a positive modulus m and nonnegative integers c_r,d_r
for r in Z/m. Assume d_b>0 for at least one b. Define

    Y(w)=c_(#0(w) mod m) + d_(#0(w) mod m) Z_int(w).

**Theorem.** For every L and H there is a finite positive guarded
unit chain of L segments of the form in Section 8 on which Y
strictly increases at every endpoint. Consequently no finite-range
upper function U makes (U,Y) lexicographically weak on all steps
with both endpoints in Omega_H.

Proof: prescribe core zero-count residue b-1 at every j using
Section 7, and then impose the unit source by Section 8.
Each fixed low suffix contains exactly one zero, so all n_j are in
the b class. Choose heavy lengths R_i=iN+O_(L,m)(1). Earlier-output
periods have bounded zero runs, finite steering and padding words
have bounded lengths, and common output ones separate all heavy
blocks. The upper and lower estimates of Section 5 therefore
hold with changed constants and the fixed coefficient d_b. For
sufficiently large N they give strict increases. When m=1 the
steering is vacuous and the same construction applies. The
finite-range upper obstruction follows by counting its forced
strict drops.

X6 is the specialization m=2, (c_0,d_0)=(1,0) and
(c_1,d_1)=(0,1). A three-layer automaton with m states per layer with a baseline
accepted a-path and b-layer acceptance only in residue b computes
1+1_(#0=b mod m) Z_int. Thus the theorem covers actual natural
weighted automata with bounded surviving components and a killed
middle component. It does not assume the support groups are trivial.

The theorem concerns this explicit zero-count mask family. It does
NOT cover a general automaton with a cyclic local support group,
an arbitrary finite group automaton, an unbounded upper rank, or
surviving components with unbounded products.

## 10. Integrality, controls and limits

All words are finite. The final padding fixes their highest 1 and all
appended carries. Their lengths grow with N, so n_0 exceeds any prescribed
H. The orbit identities use actual positive integers; no infinite 2-adic
word is substituted for one. The 3x+1 translation and the powers of three
are explicit in the construction. For the binary-parity specialization,
the odd half-period supplies its triangular parity basis; the corresponding
half-period for powers of five is even and does not give that basis.

This is an obstruction to a family of weak ranks. It supplies no
termination certificate for the 3x-1 or 5x+1 controls and does not rule out
their positive cycles. Nor does it supply an infinite positive orbit of
the 3x+1 map: the integer t is chosen separately for each finite L and H.
