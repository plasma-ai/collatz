---
name: theory/g0_cycles/L2349_antiperiodic_repeated_row_packing/_proof
desc: "Odd-parity closure, all-copy and variable-column lattice packing, and a uniform reset argument with mandatory exponent costs."
tags: []
sources: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T12:00:00Z
---

# theory/g0_cycles/L2349_antiperiodic_repeated_row_packing/_proof

***

**Verification record.** Author-recorded complete argument. Finite
exact tests check the arithmetic and source controls; they are not an
independent verification of this infinite statement.

Use the half-height convention of L1069. At a positive height pair
$l=x_i,\sigma=x_{i+t}$, and at a negative height pair the two values
are interchanged. Directly normalizing those half-coordinate identities gives

    S=l+B*sigma, W=l-B*sigma, z=S/(B+1),
    2^alpha*S'=3S+B+1,
    2^alpha*W'=epsilon*(3W-(B-1)),
    epsilon=-1 only when alpha>H.

All normalized letters are positive; the height sign changes an odd
number of times over the half-word. The ordinary inverse grid is

    W = S-2B mod 4B.

For a word beta of length N, define its positive affine numerator by

    rho(beta)=sum_(j=0)^(N-1) 3^(N-1-j)*2^(beta_0+...+beta_(j-1)).

The signed recurrence retains the same term magnitudes. These identities
also hold for positive odd forcing f after replacing both constant
terms by their f multiples.

## Result and source

Take one primitive positive ordinary forcing-one source of constant
absolute half-height H>=1. Write its normalized half-word beta=gamma^k,
where gamma has length n, exponent total b and h high letters (>H).
Assume k>=2. The source has odd total reversal parity. Then

    log2(5h/4) > H+2/5,                         (1)
    h > (4/5)*2^(H+2/5) > 2^H.                 (2)

For k>=3, the stronger log2(h)>H+2/5 holds. For k=2, (1) also holds
with h replaced by the odd number d of high columns at which the two
actual flag rows differ. In particular d>2^H.

For every positive integer q with k>2^(q-1), put g0=gcd(h,q). Then

    h/g0 > 2^(q*(H-1)+2/5).                    (3)

No restriction q<=h or q|h is needed. The original k copies provide the
spacing even when the analytic partition traverses gamma several times.

More strongly, let s be the number of high columns whose reversal flags
are not constant across the k actual copies. Every displayed bound holds
with h replaced by s. If r is the source's total reversal count, then

    0<s<=min(h,r,kh-r),
    r>2^H and kh-r>2^H.                         (4a)

This is a restriction on actual variable columns, not an enumeration of
unrestricted binary flags. The variable-column refinement is proved in section 6 below.

At H=40, (1) requires h>=1160651432670. Since the actual sum phases
are above one, b<2n, while b>=n+hH; hence
n>=46426057306801 at H=40. For k>=3, q=2 already forces
h/gcd(h,2)>2^(78+2/5). These are necessary conditions, not upper bounds
on h or a proof that the repeated branch is empty.

This argument uses no
power-separation estimate, no L328/Rhin premise, no reversal-count lower
bound and no finite fringe. Applying H>=40 still consumes the held height
reduction at its stated standing. The primitive-sum branch is unaffected.

Put B=2^H, c=B-1, X=2^b, Y=3^n and G=Y/X. The complete normalized
sum z satisfies 2^alpha z'=3z+1, so its positive closed return gives
0<G<1. The affine gamma return is z -> G*z+rho(gamma)/2^b.
Its k-th iterate has the same unique fixed point, so all k copies have
the same sum at a given phase. At any fixed phase of gamma, the k original copies have the
same S=(B+1)z and odd integer differences W_j=l_j-B*sigma_j. They
are distinct: equality of W and S gives equality of the oriented pair.
Two such equal pairs would repeat an original phase at indices differing
by (j-i)n or (j-i)n+t, neither zero modulo 2t for 0<=i<j<k.
That contradicts original primitive rank. All inverse phases and the literal
source word are retained; separate rational lifts do not supply these facts.

## 1. Odd-parity closure removes the small denominator

At a fixed phase let

    F = c*rho(gamma_rotated)/2^b > 0,

the positive forcing in one complete sum period. Thus
F=(1-G)c z. Over copy j the actual signed difference return is

    W_(j+1)=s_j G W_j + e_j,
    s_j in {+1,-1}, |e_j|<=F, product_j s_j=-1.

The bound on e_j uses the same entire word: its signed numerator has
the same term magnitudes as the complete positive numerator rho.
Unrolling all k copies, with W_k=W_0, gives

    (1+G^k)|W_j| <= F*(1+G+...+G^(k-1)).

Define

    a_k(G)=(1+G+...+G^(k-1))/(1+G^k).

Every actual |W_j| is at most a_k F. In particular there is no factor
1/(1-G) here. Using the positive sum radius alone had introduced that
factor and lost the odd-parity cancellation in the complete W return.

For k=2,

    a_2=(1+G)/(1+G^2)<5/4,

since 5G^2-4G+1=5(G-2/5)^2+1/5>0.
For k>=3,

    a_k/(k-1)<=1.

Indeed G^j+G^(k-j)<=1+G^k for 1<=j<k, and summing gives
sum_(j=1)^(k-1)G^j <= (k-1)(1+G^k)/2. The remaining term 1 is
at most (k-1)(1+G^k)/2. Consequently, for every k>=2,

    C_k:=a_k/(k-1)<5/4.                         (4)

## 2. Pack all copies before the next high letter

Start immediately after a high letter and follow the block through the
next high letter. Let its length and total be N,A. There are no possible
reversals before its last letter. All k copies therefore share the same
signed affine numerator before that last sign. Its quotient is odd
regardless of the last sign. Subtraction gives

    W_j=W_0 mod 2^(A+1) for every j.

Distinctness and the ordinary integer order give

    (k-1)2^(A+1) <= max W-min W <= 2a_k F.

Hence

    2^A <= C_k F < (5/4)F.                     (5)

For k>=3 the right coefficient can be 1. This is a constraint on the
same complete W return and same full S, not a bound on arbitrary radii.

For k=2 one may instead cut just after each differing high flag. Before
the next differing flag all intervening flags agree, including possible
common reversals. The same pre-final oddness calculation gives
2^(A+1)|(W_0-W_1) for the whole grouped block. Thus (5) holds on the
d-block partition as well. Odd reversal parity makes d odd and nonzero.

## 3. A reset bound retaining each block's mandatory exponent cost

Here is the strengthened analytic lemma. Let J>=1, lambda=log2(3),
theta=3/8, and q0=theta*lambda<3/5. Suppose cyclic blocks have
integer N_i>=1, A_i>=N_i+J, and sum(lambda*N_i-A_i)<0. Their exact
envelope is

    T_(i+1)=max(T_i+lambda*N_i-A_i, q0*N_i).

If A_i<T_i+L at every block, then

    L>J+2/5.                                   (6)

The bound lambda<8/5 follows exactly from 3^5<2^8.

Proof. Some step is a reset. Otherwise summing the homogeneous equalities
would contradict the negative total gain. At a reset j, branch dominance
and A_j<T_j+L give

    (1-theta)*lambda*N_j < L,
    T_(j+1)=theta*lambda*N_j < (3/5)L.

Suppose L<=J+2/5. Since J>=1, this reset output is below J. Whenever
T_i<J, the homogeneous branch is smaller than the reset branch:

    T_i+(1-theta)*lambda*N_i-A_i
      <= T_i-J+((5/8)*lambda-1)N_i < 0,

because lambda<8/5. Thus T_(i+1)=q0*N_i. Moreover

    N_i <= A_i-J < T_i+L-J <= T_i+2/5,
    T_(i+1) < (3/5)(J+2/5) < J.

Induction around the finite cycle makes every step a reset. Summing
A_i<T_i+L and using A_i>=N_i+J then gives

    (1-q0)sum N_i < m(L-J) <= (2/5)m.

But 1-q0>2/5 and sum N_i>=m. Contradiction. This proof is uniform in
the number of blocks, uses the actual reset branch, and retains A>=N+J.

## 4. Apply the lemma to complete unsigned forcing

At a high-ended block of length N_i and total A_i, put

    g_i=3^N_i/2^A_i,
    kappa_i=c*rho(block_i)/2^A_i.

Positive exponents and its final exponent >H give
0<kappa_i<(3/2)^N_i. This holds even when a grouped block contains
other high letters. Explicitly, for a block of length N and total A,
each suffix ending in the final letter has total at least its length
plus H. Therefore

    kappa = c*sum_(j=0)^(N-1) 3^(N-1-j)/2^(alpha_j+...+alpha_(N-1))
          <= (c/2^H)*((3/2)^N-1) < (3/2)^N.

For a cyclic m-block partition, define T_i as the maximum over its m
possible last reset blocks j of

    q0*N_j + sum_(v after j and before i)(lambda*N_v-A_v),

where the forward cyclic sum contains between zero and m-1 blocks.
One complete extra turn lowers every value because its total gain is
negative. This finite maximum is therefore the cyclic envelope in (6).
The full one-period forcing F_i is the sum of its m transported kappas, without division
by 1-G. Since

    (lambda-1)N < (3/8)lambda*N,

each term is strictly below 2^T_i for the exact cyclic envelope in (6).
The envelope satisfies the displayed reset recurrence: a whole extra
turn has negative gain and cannot improve its maximum. Therefore

    F_i < m*2^T_i.

Combining with (5) gives A_i<T_i+log2(5m/4). For the ordinary high-letter
partition, m=h and A_i>=N_i+H. Lemma (6), with J=H, proves (1).
For k>=3 use C_k<=1 to get log2 h>H+2/5. For k=2 use the partition
at differing columns, m=d, to get the asserted d bound.

Finally 2^(2/5)>5/4, because 4*4^5=4096>3125=5^5. Thus (1) implies
h>2^H (and the same for d). All rounded thresholds in the script use
the exact fifth-power comparison (5h)^5>4^5*2^(5H+2).

## 5. Multiple high slots and the copy-count hierarchy

Fix q>=1 with k>2^(q-1). At any cut, two of the k original rows have
the same first q-1 high flags. Through the q-th high letter their initial
difference is divisible by 2^(A+1), independently of the last flag. Hence

    2^A <= max_j|W_j| <= a_k F < 2^q F,

using a_k<k<=2^q when q=ceil(log2 k). For smaller q the direct bound
a_k<k need not give 2^q; instead partition the k rows into at most
2^(q-1) tag classes. One class has p=ceil(k/2^(q-1)) members. Packing
that class gives 2^A<=a_k F/(p-1)<2^q F, since
k/(ceil(k/2^(q-1))-1)<=2^q for k>2^(q-1).

Let g0=gcd(h,q), v=q/g0 and m=h/g0. Traverse gamma^v and partition it
into m blocks, each containing exactly q high letters. Then A_i>=N_i+qH.
The complete positive forcing of this unfolded period is

    F_i^(v)=F_i*(1+G+...+G^(v-1))>=F_i.

The spacing continues to come from the original k distinct ordinary
rows. The unfolding is only an exact way to partition the positive
forcing; it does not create additional ordinary copies. Thus

    2^A_i < 2^q F_i^(v) < 2^q*m*2^T_i.

Apply (6) with J=qH and L=q+log2 m to obtain (3). The checker includes
the cases q not dividing h, checks the entire wrapped prefix flag,
and verifies that the groups cover exactly v original sum periods.

## 6. Retain the actual variable flag columns

At a nonvariable column, all k rows have the same sign. If there were no
variable columns, every copy would have the same affine return
W_next=sigma*G*W+e with |G|<1. A finite periodic orbit of this strict
affine contraction has only its fixed point. That contradicts the k
distinct W values. Thus s>0.

Partition gamma at the s variable columns. Inside each block all copies
have identical flags, including any common reversals. The same pre-final
oddness calculation therefore gives the ordinary modulus 2^(A+1) for
every copy. Its final letter is high and A>=N+H. The complete signed
closure, complete positive forcing, all-copy packing and reset proof are
unchanged, with m=s in place of h. This proves (1) for s.

For q variable columns, the intervening common flags are fixed for every
row, so at most 2^(q-1) prefix tags occur. Repeat section 5 with
v=q/gcd(s,q) sum periods and m=s/gcd(s,q) groups. Each group contains
q high letters even if it also contains common high flags. This proves
(3) for s. Each variable column contains at least one reversal and one
nonreversal, which proves (4a).

For k>=5 and H>=3, q=3 gives s>2^(3(H-1)+2/5)>B^2. The actual
normalized denominators delta|B+1 and d|B-1 have at most delta*d<=B^2-1
joint fractional residue pairs. Thus two distinct variable cuts of the
primitive sum have the same fractional z and w. This is only a repeated
residue. It does not supply the sign parity, complete conductors, inverse
grid or primitive rank of a shorter closed ordinary source. The exact failed shortening is L2353; even an odd-parity arc with both fractional returns can
retain its difference conductor and fail its sum conductor.

## Tests, changed forcing, and remaining gap

the local evidence entry point checks every inverse phase and both complete
transports of 206 primitive ordinary changed-forcing sources (k=2..8),
1078 one-high cuts, 51 differing-column groups, 2219 wrapped q-high
groups, 684 variable-column groups and 1525 wrapped variable-column
groups. It separately checks 474 rational resolvent cases and 525 exact
rational reset systems. Integer/Fraction checks remain active under -O.
The forcing-25,H1,gamma=(2),k2 control is included explicitly.

For positive odd forcing f, F and kappa acquire f and the conclusions
become log2(5fh/4)>H+2/5 and f*h/gcd(h,q)>2^(q(H-1)+2/5).
Suppressing f would incorrectly reject the forcing-25 control. The
positive 3x-1 cycles have negative forcing and G>1; negative 3x+1
cycles fail positivity. For multiplier five the local constants change
and log2(5)<8/5 is false. No named control is excluded by applying the
forcing-one, multiplier-three theorem outside its hypotheses.
The local (213,35)->(5,53) transition has no complete repeated return.
H31's actual-difference loop has one distinct row and fails the full sum;
presenting it repeatedly does not supply the distinct copies used here.
No inference is transferred to the separate guarded H37 denominator case.

The original positive sum is used for G<1 and its exact common forcing.
The actual integer W plane and original rank supply the lattice packing;
rational positivity alone does not. The source remains one original
ordinary cycle. These bounds are uniform necessary conditions, not a
universal upper bound on h. In particular they do not prove SH or a new
ceiling h<=B. With k=1 the packing factor k-1 vanishes, so no primitive
sum assertion follows. The complete source-conditioned arithmetic gaps
remain open.

## Auxiliary normalized reset bound

The following companion inequality explains the role of retaining the
mandatory exponent cost. Let m>=1, a=8/5 and theta=3/8.
For nonnegative cyclic E_i,M_i,T_i suppose

    sum E_i=1, sum M_i<1, M_i<=a*E_i,
    T_(i+1)=max(T_i+M_i-E_i,theta*M_i),
    E_i<T_i+epsilon.

Then

    epsilon > theta/(a^m-1)
            = 3*5^m/[8*(8^m-5^m)].

There is a reset j, since an entirely homogeneous cycle would imply
sum M=sum E. Its dominance gives M_j/a<=E_j-T_j<epsilon, and hence
T_(j+1)<(a-1)*epsilon. At every step both branches are at most
T_i+(a-1)*E_i<a*T_i+(a-1)*epsilon. Starting after that reset,
E_i<T_i+epsilon<a^(i+1)*epsilon for i=0,...,m-1.
Summing the geometric series proves the inequality. If every E_i>=eta,
the cut just after the reset also gives epsilon>eta/a.

The coefficient decreases with the number of blocks. The mandatory-cost
lemma in section 3 is the stronger form used by the theorem: it retains
A_i>=N_i+H and is uniform in the block count. In particular the
theorem subsumes every finite high-count exclusion at the stated height;
none of those finite fringes or their power-separation tails is a premise.
