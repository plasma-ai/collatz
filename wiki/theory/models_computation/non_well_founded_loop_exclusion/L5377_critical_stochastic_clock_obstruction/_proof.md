---
name: theory/models_computation/non_well_founded_loop_exclusion/L5377_critical_stochastic_clock_obstruction/_proof
desc: "Critical rate matching forces exact clock semantics; bounded rational regular coordinates give a finite automaton for the accumulator."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5377_critical_stochastic_clock_obstruction/_proof

Use the nonnegative system and positive initial vector of L5368.
Write a=(a_1,a_O), r=(r_1,r_O), and

    F=((1,p0),(0,P)), T=((1,p1),(0,Q)),
    S=F+T=((2,p),(0,R)), p=p0+p1, R=P+Q,
    V=A+B+C, Delta=VS-SV>=0.

The clock coordinates Z(n) stay between
m=min_i(a_O)_i>0 and M=max_i(a_O)_i, because P,Q are stochastic.
The source coordinate is always at least a_1. Thus every canonical
coordinate has a common positive lower bound. A nonzero dynamic
coefficient row would give a fixed positive scalar drop on every
step of its parity.

If r_1=0, the output is bounded on all integers. If p=0, the entire
canonical state is bounded. In either case a nonzero dynamic row
is impossible: powers of two give arbitrarily long even segments,
and 2^(k+1)-1 gives arbitrarily long odd segments. The drop is
uniform, including when a dynamic row has a source coordinate.
The latter coordinate is at least a_1 even if the output ignores it.
Hence assume from now on that r_1>0 and p is nonzero.

## 1. Return edges vanish and the two ternary rates match

For each k, VS^k-S^kV>=0. Its source diagonal entry is
-(S^k)_1O V_O1. Irreducibility of R and p!=0 make every clock
coordinate binary-reachable from the source. Thus V_O1=0, and
each ternary letter has zero clock-to-source block.

The source diagonal comparisons now give A11=B11=C11=c. The
odd row at the source column gives r_1*(1-c)>=0, so c<=1.
On the clock diagonal, the sum of carry slacks is
V_OO R-R V_OO>=0. Pairing with the positive stationary row pi
of R/2 and the all-ones column makes every carry exact there.
Commutation and Perron simplicity give a scalar nu with

    V_OO*1=nu*1, pi V_OO=nu*pi.

The clock is closed under all letters. Its normalization inequalities
therefore imply, for all k and all 0<=j<3^k,

    Z(3^k+j)<=N_(k,j) a_O.

Summing and using m*1<=Z(n) and a_O<=M*1 gives
3^k*m<=nu^k*M. Hence nu>=3.

Let v=V_1O. The source-to-clock row of Delta is

    3c*p+vR-2v-pV_OO>=0.

Multiply by the all-ones column. The middle terms cancel because
R*1=2*1, giving (3c-nu)*(p*1)>=0. Since p*1>0 and c<=1,
nu<=3c<=3. Consequently

    c=1, nu=3.                                       (1)

This computation concerns the actual coupled matrix, rather than
an unsupported ordering of isolated component rates.

## 2. The clock boundaries become exact

The bounded binary martingale pi Z(n_j) has the ternary inequality

    sum_(d=0,1,2) pi Z(3n+d)
       <= pi V_OO Z(n)=3*pi Z(n).

The cell-map and irrational-rotation argument in L5375, proof
Section 3, applies directly: its only inputs here are bounded
martingale convergence and this ternary inequality. It gives

    pi Z(n)=c0 for every n>=1.

The sum of the three clock boundary residuals has pi-weight

    pi[V_OO a_O-(Q+P^2+QP)a_O]=3c0-3c0=0.

Each residual is nonnegative and pi is positive, so all three
boundaries are exact. Together with Section 1's exact clock
carries, this makes every clock coordinate both 2-regular and
3-regular. The simultaneous-base argument of L5368, proof
Section 5, makes each generating series rational.

## 3. Bounded rational regular sequences have finite range

Here is the additional elementary fact needed. A bounded rational
sequence that is 2-regular is eventually periodic.

By partial fractions, its eventual form is a finite sum of terms
c_beta*beta^n with |beta|=1 plus exponentially decaying polynomial
terms. Boundedness excludes larger moduli and nonconstant polynomial
factors on unit-modulus ratios. A finite basis for its 2-kernel span
consists of rational sequences; let B be the finite set of their
nonzero exponential ratios.

For any j, the sections f(2^j n+s) have ratios beta^(2^j). Distinct
beta can coincide after this power, but a nonzero group cannot
cancel in every section 0<=s<2^j. There are at most 2^j distinct
members in such a group, and their coefficients for those offsets
form a Vandermonde system. Thus each powered unit ratio occurs
in some section, and hence belongs to B. The orbit
{beta^(2^j):j>=0} is finite. Equality of two powers shows that
beta is a root of unity.

The unit-modulus part is therefore periodic. Subtract it; periodic
sequences are rational and 2-regular. The remaining sequence tends
to zero and has the same two properties. The finite-limit argument
in L5368, proof Section 5, makes it eventually zero. This proves
eventual periodicity and, in particular, finite range.

Apply this to every clock coordinate. The vector set

    Q0={Z(n):n>=1}

is finite. It is closed under P and Q, since appending a binary
digit to a canonical numeral produces another canonical numeral.

## 4. A finite weighted automaton computes the full output

Use Q0 as the states of a deterministic automaton, starting at
a_O. On input b in {0,1}, move from q to U_b q, where
U_0=P and U_1=Q, and assign transition weight r_1*p_b*q.
Assign initial weight r_1*a_1 and final weight r_O*q.

The sum of these weights on the unique path is exactly

    H(n)=rX(n)

for the binary digits below the leading unit. A deterministic
weighted automaton is a finite max-plus automaton with one
available transition at each state and digit, so it is within
L5355's value-level statement. Its real weights are allowed there.

As observed at the start, a nonzero dynamic row would make H
weakly decrease on every positive nonterminal Collatz step and
drop by a uniform positive amount on every step of one parity.
L5355 excludes precisely this situation. Both dynamic rows
therefore vanish, proving the claim.

The last implication uses L5355 at its retained author standing.
The finite-state reduction above is an additional argument; it
does not constitute an independent examination of that premise.
