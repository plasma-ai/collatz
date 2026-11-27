---
name: theory/g0_cycles/L8652_guarded_extra_shift_selection/_refutation
desc: "Height obstruction, complete source certificate and actual seeded excursion excluding every extra reversing proper shift."
tags: []
sources: []
created: 2026-10-30T03:35:48Z
updated: 2026-10-30T03:35:48Z
---

# theory/g0_cycles/L8652_guarded_extra_shift_selection/_refutation

***

## A height restriction on extra reversing shifts

Let m be the minimum of a positive native unit 3x+1 cycle. For a
proper shift s and integer level c put

$$d_i=c-\sum_{j<s}e_{i+j},\qquad
C_i=X_{i+s}-2^{d_i}X_i.$$

The actual arc equations give

$$\frac{X_{i+s}}{2^{d_i}X_i}
=\frac{3^s}{2^c}\prod_{j<s}\left(1+\frac1{3X_{i+j}}\right).$$

If C_i has both signs, then c/s lies strictly between log_2(3)
and log_2(3)+1/(3m log(2)). The full-cycle product puts A/K in
the same interval. If c/s differs from A/K, their rational separation
is at least 1/(Ks). Therefore

$$m<\frac{Ks}{3\log2}<\frac{K(K-1)}2,$$

where log(2)>2/3. Thus a source above the last bound has only
count-proportional reversing shifts. If gcd(K,A)=2, the only proper
one is s=K/2,c=A/2. In particular any sign-changing level has c>0.

## Exact complete word

The retained input `assets/high_source.json` under the shared research
evidence contains the complete atom order. Its 148-label atom T is

```text
220202222202112222020222220020222211202222022220220002220222112220222220220020222
0222022222022020202202222202202202222110022221120222220202202220022
```

The lines concatenate. T has expanded counts (506,802), and the
full word has 752 T atoms, 41 single label-0 atoms, and 120 single
label-2 atoms, in the retained 913-atom order. Exact checks give

$$K=381074,\quad A=603988,\quad S=158160\equiv0\pmod6,
\quad\gcd(K,A)=2,\quad 2^A>3^K.$$

The expanded halves differ, so the word is primitive: any repetition
number divides both K and A and hence would have to be two.
The positive affine fixed point supplies its native rational cycle.

## All-phase height certificate

At each atom boundary the exact division/multiplier ratio is in
[64/81,16/9]. The certificate checks every such boundary with integer
comparisons. Write P_j=3^j/2^(e0+...+e_(j-1)) and define

$$p_T=\min_{0\le j\le506}P_j(T),\qquad
H_T=\sum_{j<506}P_j(T)^{-1}.$$

Boundary multipliers are in [9/16,81/64]. Interior prefixes of a
single label-0 or label-2 atom have multiplier at least 9/16. Hence

$$P_j\ge p_*:=\frac9{16}\min(p_T,9/16),\qquad
\sum_{j<K}P_j^{-1}\ge H_*:=\frac{64}{81}\,752H_T.$$

Put U=2^A,V=3^K. Directly summing the affine recurrence gives

$$X_0=\frac{\sum_{j<K}P_j^{-1}}{3(U/V-1)},\qquad X_j\ge P_jX_0.$$

Therefore min X_j>=p_*H_*V/[3(U-V)]. Exact rational evaluation
gives floor 138271178573, and the checker directly verifies that
twice this lower bound exceeds K(K-1). In particular

$$\min X_j>72608506201=K(K-1)/2.$$

The height restriction therefore leaves only the half-turn.

## Actual guarded excursion and the unread factor

At zero-based phase 174983 the two actual half sums agree. The
next 21 exponents are

```text
x = 222221122112211222211
y = 112211222211221122222
```

Their common sum is 34, and rho(x)-rho(y)=117304579570. The
debt path is

```text
0,1,2,2,2,3,3,2,2,2,1,1,2,2,1,1,2,2,2,2,1,0.
```

Reconstructing the two entire half numerators from the retained source
and replaying the actual 21 rows gives L0>0, Lend<0,
1<L5<7/3 at debt three with the next carry negative, and 6<M<7
at the final debt-one cut. It also verifies

$$3^{21}L_0+2^{34}N=117304579570,\qquad3M+1=4N.$$

At this balanced phase put u=2^(A/2), v=3^(K/2), and let
r_alpha,r_beta be the actual half numerators. The coprime odd factors
delta=u-v,sigma=u+v give

$$X+Y=\frac{r_\alpha+r_\beta}{\delta},\qquad
Y-X=\frac{r_\alpha-r_\beta}{\sigma}.$$

Their reduced denominators q_minus,q_plus have bit lengths 301971
and 301993, and their product is the reduced source denominator q,
of bit length 603963. Both factors are nontrivial. Every displayed
carry has denominator q_plus, so this source is not ordinary.

More generally, after dyadic normalization when d_i<0, the reduced
denominator of C_i at any phase is

$$\frac q{\gcd(q,2^c-3^s)}\quad(c\ge0).$$

Indeed, modulo q the actual arc equation makes its numerator a unit
times (3^s-2^c) times the source numerator, which is coprime to q.
The powers of two are units, as q is odd. For the sole reversing
shift (k,a), this removes q_minus and leaves q_plus. Thus no extra
reversing comparison reads the nontrivial omitted factor.

## Verification and exact scope

The default checker reads the complete retained word, checks its
counts, every atom-boundary strip inequality, primitive period,
uniform all-phase height bound, both conductor factors and the actual
excursion. It needs no Decimal search, independent tail residues,
or large enumeration of all shift pairs. An optional full phase replay
checks every native division and closure by streaming both antipodes.
The current verification record is author mathematics and exact replay.

The example is rational and its 21-row excursion is shorter than the
retained ordinary length floor. It refutes the stated rational selector,
including its real seed and final guards. It does not refute an
ordinary-only selector, an integral-carry supplier, or the paired
ordinary cycle exclusion.
