---
name: theory/models_computation/guarded_mod8/L1222_joint_permutation_guarded_comparison/_proof
desc: "Matched arithmetic configurations compare natural values with different permutation diagonal actions. Complete argument at author standing."
tags: []
sources: []
created: 2026-10-24T23:53:22Z
updated: 2026-10-24T23:53:22Z
---

# theory/models_computation/guarded_mod8/L1222_joint_permutation_guarded_comparison/_proof

## Guarded integer wall and conventions

Use T(n)=n/2 for even n and (3n+1)/2 for odd n. Omega_H consists
of n>=H with 3 not dividing n and T^i(n) not 7 modulo 8 for 0<=i<=4.
Fix a cyclic 111-free parity word sigma with k ones, length m and
affine iterate (a*n+b)/2^m, a=3^k>2^m. Put D=a-2^m and x_*=-b/D.
Choose a fixed low-bit length s large enough to include the required
guard lookahead and |b|/D. For each requested finite L and replication R,
choose z_0 modulo 6D, odd and divisible by 3, with
2^(s+mRL)*z_0=b modulo D. This is possible because D is coprime to 6.
For z=z_0+6D V set

    n_j=(a^(Rj)*2^(s+mR(L-j))*z-b)/D,  0<=j<=L.

These are integers since a=2^m modulo D. Their low bits agree with the
2-adic fixed point of sigma, so their intervening parities are sigma
repeated R times; T^(mR)(n_j)=n_(j+1). Cyclic 111 avoidance and the
extra s low bits give every intervening E4 guard. Their residues modulo
3 are -b/D, a unit; odd steps preserve nondivisibility by 3, as do even
steps. Large positive V makes every term and intermediate iterate
positive and larger than H. These are finite trajectories; x_* is only
a prescription of low bits. This is the rational-family construction
of L1215 with its parameters displayed.

For matrices below all digits are read most significant first, all
entries and markers are nonnegative integers, and G is their joint
marked permutation group. The symbols N,r,p,S for its reader quotient
have the definitions of L1221.

For a finite-range totally ordered upper value, every increase of a lower
value along a guarded segment requires a strict upper drop when the pair
is lexicographically weak. An upper image of size B+1 permits at most B
such drops. Thus an expected number of lower increases greater than B
already contradicts weakness: at least one sampled finite trajectory has
more than B increases. This finite-upper observation is used below.

## Nonnegative joint-group expansion

For natural upper block triangular M_e with permutation diagonals D_e,
N_e=M_e D_e^{-1}-I is nonnegative and strictly upper block triangular.
Writing g_j for the prefix product, direct multiplication gives

    M_w = product_j (I+D_(g_(j-1)) N_(e_j) D_(g_(j-1))^{-1}) D_(g_n).

The resulting coefficients of decorated scattered subsequences are
nonnegative, of degree at most the number of blocks minus one. Different
diagonal actions cause no difficulty: use their joint block diagonal group.
Explicitly set Z_(g,e)=D_g N_e D_g^(-1). For Y(w)=alpha M_w beta, the
coefficient of the decorated subsequence v=c_1...c_d at terminal group h is
c_(h,v)=alpha Z_(c_1)...Z_(c_d) D_h beta. These definitions also cover
the empty subsequence.

### 2.3 Synchronize the actual endpoint lengths

Use the L1215 rational wall with a=3^k, m, D=a-2^m>0, offset b, and
the actual positive integer endpoints n_j. Take j>=1. Their variable top is

    q_j=6a^(Rj)V+c_j,  |c_j|<=7a^(Rj),
    S_j=s+mR(L-j),  n_j=q_j 2^S_j+r_(S_j).

Choose a fixed integer T so that R in T Z freezes the full joint tail
product K and its tail frequencies. In particular mT is divisible by p.
Since log_2(a) is irrational, there are arbitrarily large such R with

    |R log_2(a)-p z_R| < 1/(100L),   z_R an integer.             (LS)

This follows already from the elementary pigeonhole approximation of an
irrational rotation; the approximating multiples are unbounded because no
nonzero multiple is an integer. Choose F>=C RL, with its residue modulo p
freely prescribed, and restrict V to

    [2^F, (7/6)2^F).

Its relative mass tends to 1/6. Here 6V/2^F lies in [6,7), safely between
successive powers of two. Equation (LS) and the bound on c_j give, for
all j=1,...,L and sufficiently large R,

    bit_length(q_j)=F+p j z_R+3.

Thus all full endpoint lengths have the same residue

    ell(n_j)=F+3+s modulo p.                                  (LC)

The restriction is one common interval in the ORIGINAL integer parameter V.
It does not independently condition different endpoints. The earlier
high-probability discrepancy event remains high probability after this
restriction, since its probability is divided by at most 6+o(1).

For R sufficiently large, every n_j, j>=1, also satisfies

    n_j = -b/D modulo 3^v.                                   (RC)

The factor a^(Rj) in its exact numerator proves this. Its prime-to-3
residues range uniformly, since the progression slope is invertible modulo
r'. Equations (LC), (RC) and the fixed tail product give one and the same
EXACT endpoint support S at all these endpoints. The progression law
gives each h in S probability 1/(r'|N|)+o(1), uniformly over the finitely
many endpoints. The residue of F can select any desired length class.

Choose C depending on the actual wall k and the contraction constants;
for example require both C>2k log_2(3)+2 and
C>k log_2(3) max_rho(m_rho/log_2(1/s_rho))+2. There are finitely many
representations. The numerical choice 21 is specific to K=6 and
must not be reused for K=8 or an arbitrary wall. Fixed s and other
constants are harmless as R tends to infinity, with L fixed first.

More generally, the same construction can fix a prescribed finite leading
word at every endpoint: choose a compact interval of mantissas inside its
binary cylinder and make the error in (LS) correspondingly smaller. The
interval [6,12) obtained from V/2^F in [1,2) covers one complete range of
binary mantissas. This observation is useful for the killed-boundary repair.

## 3. Periodic group walks and decorated prefix errors

Let P be the right random walk on G driven by independent fair digits.
It is irreducible: in a finite group the positive semigroup generated by
u,v is G. Its stationary measure is uniform. It may be periodic.

For a decorated letter c=(g,e), set

    h(x,b)=1_[(x,b)=c]-1/(2|G|),  f(x)=E_b h(x,b).

The stationary mean of f is zero. The equation (I-P)z=f has a bounded
solution on the finite state space even when P is periodic. Indeed the
only eigenvectors with eigenvalue 1 are constants, so I-P is invertible
on the mean-zero space. One must NOT justify it by the infinite sum
sum P^k f in the periodic case: that sum need not converge.

The increments

    h(g_(t-1),e_t)+z(g_t)-z(g_(t-1))

are bounded martingale differences. The L2 maximal inequality and the
bounded endpoint correction imply

    E max_(s<=N) |N_c(s)-s/(2|G|)|^2 <= C_G(N+1),             (DP)

uniformly in every starting group. This proves exactly the estimate
needed, with no unproved mixing assertion on the cyclic classes.

The cyclic classes can also be described by N_len, the normal closure of
u^{-1}v. The quotient is cyclic; the time-t law lies in the appropriate
coset. Averaging the periodic means over a full period gives 1/(2|G|),
and the residual deterministic error is bounded. This agrees with (DP).

For each actual q_j, use L1215's two-piece decomposition. After removing
its fixed last bit, the low F bits are uniform; the high integer is within
O(a^(Rj)2^(-F)) total variation of a uniform interval. Decompose the latter
dyadically. Fixed leading-prefix lengths have bounded second moments.
Apply (DP) taking the maximum over ALL starting group states before joining
the pieces. This handles their correlation. Concatenation and the fixed
last bit give

    E max_c max_s |N_c(q_j[1:s])-s/(2|G|)|^2 = O_G(F+RL+1).

For fixed L, F=C RL+O(1), and R tending to infinity, every endpoint has
every prefix error <=epsilon R with probability tending to one. Restriction
to the common mantissa interval in the synchronized-wall construction above preserves this conclusion.
No independence between endpoints is used.

## 4. Corrected permutation-diagonal comparison

Assume a fixed guarded expanding wall and the exact finite inequality

    log_2(a)/(2|G|)-m b_c > 0                               (JG)

for every decorated letter in every actual tail configuration. Let S be an
arithmetic-fiber support from the synchronized-wall construction above. Require actual relevance:

    c_(h,v)>0 for some h in S and some nonempty v,            (REL*)

where c_(h,v) are the coefficients of the exact expansion above for the
full numeral. This is not syntactic reachability at an unrelated state.

For a top of length A and tail of length B, the leading count polynomial
for v=c_1...c_d is

    H_v(A,B;b)=sum_(t=0..d) A^t B^(d-t)/(t!(d-t)!)
                    product_(i<=t) a_(c_i) product_(i>t) b_(c_i),
    a_c=1/(2|G|).

The deterministic summation-by-parts argument of L1215 gives error
O((epsilon R+P+s+1)(A+B)^(d-1)) on the discrepancy event. Its directional
derivative log_2(a) partial_A-m partial_B is a sum of nonnegative terms
containing the brackets in (JG); the term t=d-1 is a positive multiple of
A^(d-1). This applies to every nonzero nonnegative coefficient combination.

Freeze the suffix product K. For a full endpoint group h, the top entry
group is hK^{-1}, so its actual tail vector b_h is fixed. Let d be the
maximum coefficient degree on S and let Q_h be the corresponding leading
polynomial, with that actual b_h. By (REL*), d>=1. The maximum over h in S
increases between consecutive endpoints by at least c R A^(d-1). To see
the lower bound, retain a maximizer from the earlier endpoint and use its
positive derivative. The constants are fixed after L is fixed.

At the later endpoint choose any maximizer h*. Whenever the actual group
is h*, its scalar value exceeds the earlier value regardless of the
earlier group. Choose epsilon small and R large so that the drift pays for
the two errors and all lower degrees. The group h* has probability

    1/(r'|N|)+o(1).

This lower bound is uniform in h*, so it is unnecessary to claim that a
maximizer is eventually constant in R. All actual predecessor groups lie
in S exactly. The expected number of increasing successive segments is at
least (L-1)/(r'|N|)-o(L). The finite-upper observation contradicts weakness once L
is large enough. This proves the stated conditional comparison theorem.

### 4.1 Natural upper value

Include both U and Y in the joint permutation group and require (JG) for
that group, with (REL*) for Y on some actual S. Lexicographic weakness
makes U weak on every guarded step. If U has ANY positive-degree
coefficient on this S, the preceding maximum-polynomial argument, applied
to U with a trivial upper coordinate, produces one increasing segment
with positive probability. This contradicts its weakness. Probability
tending to one is neither shown nor needed.

Therefore every positive-degree coefficient of U on S vanishes. Its exact
value there is alpha_U D_h beta_U, bounded by a constant C_U independently
of R,L. All chosen endpoints lie in S. Weakness of U along the intervening
steps now bounds its strict endpoint drops by C_U. Apply the preceding
argument to Y. This proves the natural-upper extension for permutation
diagonal U and Y, with the joint bracket and lower relevance retained.

Without the lower relevance hypothesis, the exclusion is false: U=Y=0 is
weak and satisfies any otherwise suitable wall inequality. More generally
constant or arithmetically invisible lower values cannot be excluded.
Also, a finite-valued nonconstant upper value can decrease at finitely many
points while satisfying (JG); the exclusion concerns unbounded positive-degree configurations, not arbitrary finite drops.

This closes the different-permutation-action comparison at its stated
conditional scope. It does not supply (JG) or (REL*) for every automaton.

## Integrality and controls

The actual finite positive numerals above carry the comparison. Neither the
3x-1 cycle 5,7,10 nor the 5x+1 cycle 17,43,108,54,27,68,34 is certified
to terminate. The expanding wall and its positive bracket are hypotheses.
