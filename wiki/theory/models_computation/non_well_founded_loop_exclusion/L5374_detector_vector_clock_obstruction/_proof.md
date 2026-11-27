---
name: theory/models_computation/non_well_founded_loop_exclusion/L5374_detector_vector_clock_obstruction/_proof
desc: "The middle boundary limit forces exact observable carries, and contracting inverse orbits eliminate the remaining detector coupling."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5374_detector_vector_clock_obstruction/_proof

Use all of L5368's comparison and positivity hypotheses, with

    F=((1,0,b),(0,1,c),(0,0,U0)),
    T=((0,d,e),(0,1,h),(0,0,U1)), r=(1,u,v), d>0.

The canonical state is X(n)=(x(n),Y(n),Z(n)), where X(1)=a>0.
Put S=F+T, V=A+B+C, and Delta=VS-SV>=0. The inequalities imply
H(2n)>=H(n) and H(2n+1)>=H(3n+2), where H=rX and n>=1.
The clock letters U0,U1 have positive row sums, inherited from F,T.

## 1. The middle boundary limit

Read independent fair binary digits after a leading unit. At length j,
the clock state Z_j has expectation ((U0+U1)/2)^j a_O. The spectral
bound makes the expected sum of its one-norm finite. That sum is
therefore finite almost surely and is integrable.

The middle coordinate accumulates c Z_j or h Z_j. It increases to
an integrable random variable phi, in L1 and almost surely. The
source coordinate resets at an odd digit to d Y_j+e Z_j. After its
last odd digit, its difference from d times the middle coordinate
is bounded in absolute value by a constant times the remaining sum
of clock norms. The last odd position tends to infinity almost
surely. Both source and middle coordinates are bounded by a fixed
integrable multiple of 1+sum_j norm_1(Z_j), including the exceptional
initial all-even part. Dominated convergence consequently gives

    x_j-dY_j -> 0 in L1, H_j -> (d+u)phi in L1.

Forcing the last digit odd yields the same limit directly from
x_(j+1)=dY_j+eZ_j. The bounded-density sampling argument in L5368,
proof Section 1, now applies to the exact odd integer comparisons.
It gives phi>=phi composed with the mantissa rotation by 3/2.
Integration against dx/((1+x) log 2) and irrational-rotation
ergodicity force phi=L almost everywhere, with L>0.

Let U=U0+U1 and p=c+h. Averaging continuations of any fixed prefix
and using this L1 limit gives

    eta=(0,1,p(2I-U)^(-1)), eta S=2eta,
    eta X(n)=L for every n>=1.                         (1)

Let K be the support of eta. It contains the middle coordinate and
its binary-reachable clock coordinates, but excludes the source.
It is closed under the binary row transitions.

## 2. Exactness on the middle observable coordinates

The column z=(d,1,0_O) satisfies Fz=Tz=z. Therefore
eta Delta z=0. Since eta and z are nonnegative, every individual
carry applied to z is exact on each row in K.

Put w=eta V. The source column of eta Delta=wS-2w>=0 is
-w_source. Thus w_source=0. Nonnegativity implies that every
ternary letter has zero source column on rows K.

Write a'=Az, b'=Bz, c'=Cz. The exact AF/FA comparison applied
to z gives a'_K=F_K a'_K. The clock part of this equality has
spectral radius less than one, since it is a principal submatrix
of U0. Its only fixed vector is zero. Hence a'_K has middle entry
kappa>=0 and zero clock entries. The exact BF/TA and CF/FB
comparisons give the same values for b'_K and c'_K.
In particular w_middle=3*kappa. The clock coordinates of
wS-2w>=0 now give

    w_O(2I-U)<=3*kappa*p,
    w<=3*kappa*eta.                                   (2)

Here the inverse of 2I-U is nonnegative.

We next bound kappa using the global comparisons, without assuming
that the source row is exact. Applying CF>=FB and BT>=FC to z
gives c'>=F b' and b'>=F c'. In their source coordinates these
force c'_source=b'_source. Applying BF>=TA to z also gives
b'>=T a', whence c'_source>=d*kappa. Thus

    rCz >= (d+u)*kappa.

The odd dynamic row gives rCz<=rTz=d+u, so kappa<=1.
On the other hand, the three boundaries and (1) give

    eta Va >= eta(T+F^2+TF)a=3L.

Together with (2) and eta a=L this forces kappa=1 and w=3eta;
equality on a>0 makes this a componentwise row equality.

It follows that eta Delta=0. Every carry row in K is therefore
exact. Also eta V=3eta makes K closed under every ternary letter.
The summed boundary residual has zero eta-weight, so each boundary
is exact on K. These are precisely the conditions used in L5368,
proof Sections 4 and 5, to obtain exact binary and ternary semantics.

Every clock coordinate in K would now be positive, bounded by (1),
both 2-regular and 3-regular, and have dyadic mean tending to zero.
The simultaneous-base rationality theorem and rational-sequence
argument given there make it eventually zero, a contradiction.
Thus K consists only of the middle coordinate. In particular

    c=h=0.                                           (3)

## 3. Removing the remaining observed clock

By (3), Y(n)=a_middle for every n. For p>=1 the odd output is

    H(2p+1)=C+W Z(p),
    C=(d+u)*a_middle, W=e+vU1>=0.                      (4)

Apply L5373 to the target integer 5. It gives exact positive integer
predecessors n_t, each odd and greater than one, with
Z((n_t-1)/2)->0 and a finite native path from n_t to 5.
Weak descent along these paths and (4) yield

    C+W Z((n_t-1)/2) >= H(5)=C+W Z(2).

Taking the limit and using W>=0 and Z(2)>0 forces W=0.
Thus e=0 and vU1=0. Positive row sums of U1 then give v=0.

All odd outputs greater than one now equal C. The actual odd
transition 13->20 compares H(13)=C with

    H(20)=H(5)+b(I+U0)Z(5)=C+b(I+U0)Z(5).

Positivity of Z(5) and b>=0 imply b=0. The even dynamic row
rF-r consequently vanishes. The odd output comparison at 3->5
is also an equality. Since normalization gives
X(5)<=C_matrix X(1), its two nonnegative deficits imply
(rT-rC_matrix)X(1)=0. The initial vector is positive, so the
nonnegative odd comparison row vanishes as well. Here C_matrix
denotes the ternary digit matrix, to distinguish it from the scalar
constant in (4). This proves the statement.

## Controls and integrality

This proof excludes a proposed certificate class and asserts no cycle
exclusion for any map. Its inverse trajectories use the positive
3x+1 rule explicitly, including divisibility by powers of three.
The terminal value is never used as the input to an odd rule.
The control cycles for 3x-1 and 5x+1 still contradict any sound
strict certificate by exact same-string telescoping, independently
of these class obstructions.
