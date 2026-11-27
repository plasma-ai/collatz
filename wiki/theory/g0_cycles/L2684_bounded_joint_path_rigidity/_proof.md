---
name: theory/g0_cycles/L2684_bounded_joint_path_rigidity/_proof
desc: "Bidirectional ordinary paths preserving the entire U and both height words cannot make a nonzero source-sized unit translation."
tags: []
sources: []
created: 2026-10-27T12:20:09Z
updated: 2026-10-27T12:20:09Z
---

# theory/g0_cycles/L2684_bounded_joint_path_rigidity/_proof

***

Write the physical reference as x_i, with
2^e_i*x_(i+1)=3x_i+1. Put

```text
h_i=sum_(j=i)^(i+t-1)e_j-a, ell_i=max(-h_i,0), r_i=max(h_i,0),
H_i=abs(h_i), alpha_i=e_i-ell_(i+1)+ell_i,
P_i=2^ell_i*x_i, Q_i=2^r_i*x_(i+t), S_i=P_i+Q_i, U_i=P_i-Q_i,
D=2^a-3^t, A_j=sum_(i=0)^(j-1)alpha_i.
```

For negative j, A_j denotes the signed cumulative sum. In particular
A_t=a and A_-t=-a. The positive source forces D>0. The normalized
recurrences have forcing terms 2^ell_i and 2^r_i, alpha is t-periodic,
and P_(i+t)=Q_i, Q_(i+t)=P_i.

## Exact simultaneous lattice

Let d be the common denominator of all P,Q phases, and P_0=n/d in lowest
terms. It is odd and coprime to three: the closed physical denominator
2^(2a)-3^(2t) is coprime to six. Multiplication by three and division by
two preserve its reduced denominator. Since U is integral, P and Q have
the same denominator. Also D*S_0 is integral, from the summed source
recurrence. Thus 2D*P_0=D*S_0+D*U_0 is integral and d divides D.

Subtracting recurrences of two paths with the same physical words and the
same initial U gives, for delta=P'_0-P_0,

```text
P'_j=P_j+(3^j/2^A_j)*delta,
Q'_j=Q_j+(3^j/2^A_j)*delta.                       (1)
```

For any finite window -l<=j<=k containing zero, set

```text
B=max_(j=-l)^k(A_j+H_j+1), K=2^B*3^l, m=d*delta.
```

The exact lattice condition for ordinary paired paths is

```text
m in K*Z, m == -n (mod d),                        (2)
```

together with strict positivity of every phase in (1). Equivalently the
ordinary initial P'_0 lies in the progression n*d^(-1) modulo K, intersected
with the inverse affine positivity intervals. Extra upper bounds intersect
this same progression with their inverse intervals.

To prove necessity, exact valuations ell_j,r_j require the common change
at phase j to have 2-adic valuation at least H_j+1. For H_j>0 one endpoint
is odd and the other has valuation H_j: a change of valuation zero changes
the odd endpoint, and valuation one through H_j changes the even endpoint.
For H_j=0 both are odd, requiring an even change. Hence v_2(m)>=B.
At phase -l the reference has denominator prime to three, and the changed
phase is ordinary; their difference forces 3^l to divide m. Ordinary
membership at zero gives m==-n modulo d.

Conversely (2) cancels denominator d at every phase, since the reference
recurrence has integer forcing and all powers of two and three are units
modulo d. The inverse three powers and the exact dyadic valuations are
also supplied by (2). Both recurrences and all prescribed physical
valuations then hold. Positivity is precisely the interval condition.

## Size bound and rigidity

For 0<=j<t, positivity of the remaining physical exponents gives

```text
A_j+ell_j <= a-t+j+r_0,
A_j+r_j   <= a-t+j+ell_0.
```

For example A_j+ell_j is the first j physical exponents plus ell_0;
subtracting the at least t-j remaining exponents from a+h_0 yields the
first inequality. Use the other half for the second. Summing the source
forcing terms with weights 3^(t-1-j) and using
sum_(j<t)3^(t-1-j)*2^j=3^t-2^t gives

```text
S_0 <= (1+2^H_0)*2^(a-t)*(3^t-2^t)/D.             (3)
```

Positive P'_0,Q'_0 and S'_0<2S_0 imply abs(delta)<S_0/2. But on the
window -t through t, any nonzero (2) satisfies

```text
abs(delta) >= K/d >= 2^(a+H_0+1)*3^t/d.
```

The ratio of the upper bound S_0/2 from (3) to this lower bound is at most

```text
(d/D)*(1+2^(-H_0))*(1-(2/3)^t)/2^(t+2) < 1,
```

because d divides D. This contradiction gives delta=0. Formula (1) now
proves the claim. No primitivity, nonconstant height, leastness or
linear-form estimate is used.

## Why local compatibility is insufficient

For every finite l,k, the CRT in (2) has arbitrarily large positive
solutions. They yield ordinary positive paired paths with the exact U
pattern over that window. Their initial integers vary with the window.
Their precise failure of closed-source compatibility is

```text
P'_t-Q'_0=Q'_t-P'_0=-(D/2^a)*delta,
S'_t-S'_0=-2*(D/2^a)*delta.
```

These paths are not opposite halves of one closed orbit. The ordinary
unit lift of the forcing-47 rational reference includes
(P'_0,Q'_0)=(1610144240,1610144237) and
(P'_t,Q'_t)=(644784941,644784944), with half-seam defect -965359296.
The evidence replays both forward and inverse physical phases.

For actual forcing f the sufficient isolation inequality instead contains
an extra factor f. It can fail: the retained L1077 source admits bounded
starts 1557988057205,2300996427893,3044004798581 on -t through t, with the
middle start the reference. The other displacements are
+-743008370688 and their half-seam defects are respectively
+240911416944 and -240911416944. No unit conclusion is drawn from these.

## Controls and remaining construction

All three ordinary-S cofactor controls have nonordinary U and fail the
integer-difference prerequisite. Four retained unit references have
ordinary U and nonordinary S: their unbounded lifts exist but their
source-sized lattice intersections are empty. The same occurs for the
three height-three rational return words retained with the evidence.

The homogeneous calculation also works for 3x-1 and 5x+1. Literal doubled
controls from (5,7) and (1,3) have U=0 and are not primitive even-even
antecedents. This is a rigidity statement about fixed words, not a sign or
multiplier separation and not an exclusion of their cycles.

The result prevents a nontrivial bounded correction which preserves both
height words and the full U trajectory. It leaves open constructions which
use U as input while changing heights and transporting reset carries.
