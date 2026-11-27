---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/windows_counts
title: "Complete histories and alternative P5 counting criteria"
desc: |
  Four-history equations, extended windows, factorial and separated-band consumers,
  with exact finite collisions and the first-anchor source restriction.
tags: []
sources: []
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T09:40:00Z
---

# Complete histories and alternative P5 counting criteria

***

**Standing.** Author-recorded mathematics and finite evidence. No
independent review is claimed. The uniform counting estimates and L528 remain
open. The [overview](_index.md) states the complete sketch and its gaps.

The coordinates, complete marginal sets, and band labels are defined below.
All counts deduplicate
ordinary integers; no word multiplicity or independent-residue law is used.

## Windows and a fixed-source extension

Use the P5 coordinates and endpoint conventions of
[[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|L1016's joint-hit predicate]]
and [[theory/g2_divergence/L4250_p5_translation_energy_criterion/_index|L4250's full translation counts]]:

    z=x+1 >= 4,  d=v2(z) in {2,3},
    f_d(z)=(3^d z+2^d)/2^(d+1),
    g_d(z)=2^d(2z-1)/3^d,
    I_b=[2^b,2^(b+1)) intersect Z,  D={z>=4:v2(z) in {2,3}}.

`F_b` requires the full future through shortcut time `L_b=b+1`, including
the terminal-D guard. `P_b` requires a positive past of odd count at least
`K_b=min{k:3^k>2^(b+1)}`. Histories are deduplicated into ordinary integers.
Write

    r_b(t)=#{(a,p) in F_b x P_b:a-p=t},
    N_b=r_b(0),  R_B(t)=sum_(b=3)^B r_b(t),
    M_B=sum_(b=3)^B |F_b||P_b|,  S_B=R_B(0).

**Window extension: proved.** Let arbitrary finite future thresholds
`L'_b>=1` be given, and let nonnegative past thresholds satisfy
`K'_b<=kappa b+kappa_0`, for a fixed

    kappa < 1/beta,  beta=log2(3)-4/3 > 0.

An infinite positive P5 orbit meets the modified joint predicate in every
sufficiently large band.

Indeed its anchors increase with successive ratio less than two, so meet
every large band. For the actual prefix from its one fixed initial anchor
`z_0`, put `K=sum d_i`, `J=K+m`, and `P=3^K/2^J`. Literal iteration gives

    z_m=P(z_0+sigma_m),  0<=sigma_m<4.

Since `m>=K/3`, `P<=2^(beta K)`, whence at an anchor in band b,

    K >= (b-log2(z_0+4))/beta.

This eventually exceeds `K'_b`. The infinite future supplies every finite
`L'_b`. All history and terminal guards are actual guards on that orbit.
This is the author-recorded window extension in
[[theory/g2_divergence/L4950_p5_window_extension/_index|L4950]].

Consequently `sum |P'_b|=o(B)` would suffice, as would a sublinear modified
joint count. These estimates are not proved. If

    MP_kappa: past(z) <= kappa log2 z + O(1)

holds uniformly with `kappa<1/beta`, then it gives a logarithmic bound on
the odd length of a P5 run from a source `z_0`, by

    K <= kappa(log2(z_0+4)+beta K)+O(1).

This is a conditional implication, not evidence for MP. Pure positivity
only gives the much larger constant `1/(log2(3)-3/2)`.

## The complete four-history equation

A future state `(L,O,E)` and past state `(J,K,C)` obey

    2^L a_f=3^O a+E,             3^K p_0=2^J p-C,
    E_new=3^d E+2^(L+d),         C_new=2^(d+1)C+2^d 3^K.

For history i set

    G_i=2^(J_i)3^(O_i),
    D_i=2^(J_i+L_i) a_(f,i)-2^(J_i)E_i
        -3^(O_i+K_i)p_(0,i)-3^(O_i)C_i.

Then `D_i=G_i(a_i-p_i)`. The complete four-history equation is

    D_1 G_2 = D_2 G_1.                                      (FH)

This is the expanded affine collision equation. It retains both forward
and backward deposits. Each `a_i,p_i` must belong to its own literal band,
each future terminal has exact depth two or three, and each oldest past
point is at least four. Use one canonical admissible past per integer when
coding; summing word multiplicities is not the desired count.

For two distinct labelled representations of the same t, neither the a's
nor the p's coincide. Thus

    s=a_1-a_2=p_1-p_2 != 0,
    j=v2(s), k=v3(s),  2^j 3^k<=|s|<2^(max(b_1,b_2)+1).

The first j ordinary T-parities of `a_1-1,a_2-1` agree. Integrality of every
backward word of odd cost at most k is the same for the p's. In this positive
domain an integral backward step is positive and has its specified depth,
so these truncated trees have the same admissibility. Nothing here requires
large j or k.

The complete CRT reconstruction through band 60 gives:

    M_60 = 60,228,495, S_60=0, C2_60=2.

There is exactly one unordered collision, both representations in band 46:

    (a,p)   = (86964497809404,85224378852212),
    (a',p') = (95209853112924,93469734155732),
    t=1740118957192,
    |s|=8245355303520, (v2(s),v3(s))=(5,4), v2(t)=3.

[the structural checker](evidence/_index.md) reconstructs all four histories, checks (FH) and
every endpoint and interval guard with integers. The exact result only
rules out proposed collision exclusions contradicted by this witness. It
does not refute a little-o estimate.

### What the dimension calculation really gives

Let `theta>1` solve `theta^4=theta+1` and `phi>1` solve
`phi^3=phi+1`. Counting first-crossing words gives rigorous upper bounds

    |F_b|=O(2^(d_F b)), d_F=log2(theta),
    |P_b|=O(2^(d_P b)), d_P=log_3(phi),
    m_b=O(2^(alpha b)), alpha=d_F+d_P approximately 0.54372.

Each complete cylinder has at most one band integer, which justifies
these upper bounds. Matching lower counts, uniform difference densities,
and the independence prediction are additional assumptions, not consequences.
Under that model the second collision moment grows with exponent
`2 alpha-1 approximately 0.08744`. This motivates a repair; it is not a
proof that the original estimate fails.

## The factorial correction

For integer r>=2 define

    C^(r)_B=sum_t (R_B(t))_r,
    (u)_r=u(u-1)...(u-r+1), with value zero for 0<=u<r.

This counts ordered r-tuples of distinct labelled pairs sharing one
translation. Therefore, exactly,

    (S_B)_r <= C^(r)_B,
    S_B <= r-1+(C^(r)_B)^(1/r).                            (F)

The second inequality follows for S>=r from
`(S-r+1)^r <= (S)_r`; smaller S are harmless. Hence
`C^(r)_B=o(B^r)` implies the sublinear scale count L1016 needs.

For r=3 this is the signed correction

    C^(3)_B = sum_t R_B(t)^3 - 3 sum_t R_B(t)^2 + 2M_B.     (F3)

All repeated-representation diagonals, including the cases with precisely
two equal entries, are subtracted exactly. The result is nonnegative and
still includes the full zero-translation triple multiplicity. It permits
double collisions such as band 46. It is not the same as declaring all
nonzero translations irrelevant.

The six-history equation consists of the two simultaneous copies of (FH)

    D_1 G_2=D_2 G_1,  D_1 G_3=D_3 G_1,                    (6H)

with three pairwise distinct labelled representations and all six history
guards. The a's are pairwise distinct, as are the p's: equality of either
coordinate and of t would make two labelled pairs identical.

The exact reconstruction gives

    C^(2)_60=2,  C^(3)_60=0,  C^(4)_60=0,
    max_t R_60(t)=2.

The zero fibre has S=0. The three-band bookkeeping control
`F_3=P_3={12}`, `F_4=P_4={20}`, `F_5=P_5={40}` instead has S=3 and
`C^(3)=6=(S)_3`; it is retained as a nonzero control, not a P5 assertion.

Under the explicit random-position model, an equal-scale r-fold collision
has exponent `r alpha-(r-1)`. At r=3 this is about -0.36884. Cross-scale
triples with `b_1<=b_2<=b_3` have model weight proportional to

    m_(b_1)m_(b_2)m_(b_3) / 2^(b_2+b_3).

Summing first in b_1 and then b_2 still gives a convergent outer series
when `1/2<alpha<2/3`. This removes the adverse second-moment exponent
without changing the P5 windows. It is a reason to attempt (6H), not an
estimate proved for the actual integer sets.

**Proof attempt and exact failure.** Applying the product formula to the
three pairwise differences only bounds the two prime valuations of their
Vandermonde product by its ordinary absolute value. It supplies no forced
large valuation: three distinct representations can have short common
prefixes in both trees. For fixed history cells, the corresponding lattice
has at most one candidate per marginal cylinder; its small volume does not
exclude that one candidate. Summing a boundary allowance of one over the
cells is exponential, not `o(B^3)`. The shifted CRT construction makes this failed floor-count
estimate and its possible arithmetic repair explicit.

**Standing:** (F), (F3), (6H), and the finite counts are proved at author
standing. `C^(3)_B=o(B^3)` is **open**, not refuted. This is a live repair.

## Separated band pairs

Fix rho>1 and discard same-band and comparable-band noise by defining

    D_rho(B)=2 sum_(3<=b<c<=B, c>=rho b) sum_t r_b(t)r_c(t). (SB)

Every term counts two different labelled representations, with their
original ordinary integer translation intact. If an infinite P5 orbit
exists, `N_b>=1` for every b>=b_0, and its zero fibres alone give

    D_rho(B) >= 2 sum_(ceil(rho b_0)<=c<=B)
                      (floor(c/rho)-b_0+1)
              = B^2/rho+O_(rho,b_0)(B).

Therefore `D_rho(B)=o(B^2)` excludes infinite P5. Unlike L4250 this
particular consumer need not bound a possibly large count concentrated in
one band; it directly contradicts eventual hits. No same-band collision
can defeat it.

The model predicts a contribution at the larger band c bounded in order by

    m_c 2^(-c) sum_(b<=c/rho) m_b
       = O(2^((alpha+alpha/rho-1)c)).                     (SB-model)

This is summable when `rho>alpha/(1-alpha)`, about 1.1917. Rho=5/4 passes;
rho=2 gives a larger margin and makes every retained t satisfy
`|t|<2^b<=2^(c/2)`. That last fact is an exact real constraint unavailable
in the unrestricted same-scale collision problem.

The complete reconstruction has **no distinct-band collision** through
band 60, so both rho=5/4 and rho=2 give zero. The retained control at
bands 3 and 4 with common t=0 survives rho=5/4. For rho=2, use the same
zero-fibre construction at bands 3 and 6; the exact formula gives two
ordered collisions. These controls concern the consumer, not a P5 orbit.

**Proof attempt and exact failure.** Bounding all possible translations
by a real interval of length `2^(c/rho)` loses the actual sparse translation
set from the smaller band. The resulting near-zero strip count is much
larger than (SB-model). Taking a supremum of `r_c(t)` likewise loses the
needed correlation. At rho=2, the small t alone does not remove E or C
from (FH); the intermediate and terminal endpoint coefficients remain
free. Keeping the sparse translation set requires the exact shifted CRT
operator below. Its needed aggregate carry discrepancy is unproved.

**Standing:** the consumer (SB) is proved. Its uniform estimate is **open**,
not refuted. It remains a live alternative to the factorial estimate.

## First anchors of one fixed P5 source

A second repair keeps one fixed source before counting, rather than using
all possible P5 pasts in P_b. It avoids the adverse unrooted pair-mass
exponent, but needs its own arithmetic bound.

Fix one positive z_0 in D. Follow its P5 prefix until the first exit from D,
or indefinitely if it never exits. Let `P_b^{z_0}` contain the first anchor
of this prefix in I_b, if there is one, and otherwise be empty. This is a
past-defined selection: deciding whether an anchor is the first in its
band requires only the literal prefix from the one fixed source. It has
size at most one. All anchors increase and each step has ratio less than
two, so an infinite prefix visits every sufficiently large band.

Keep the original complete future F_b and put

    r_b^{z_0}(t)=#{(a,p) in F_b x P_b^{z_0}:a-p=t},
    R_B^{z_0}=sum_(b<=B) r_b^{z_0},
    C2^{z_0}(B)=sum_t R_B^{z_0}(t)(R_B^{z_0}(t)-1).

The same exact factorial inequality bounds the selected sum by C2.
Consequently

    for every fixed z_0, C2^{z_0}(B)=o(B^2)             (RP5)

excludes infinite P5. In fact (RP5) is **equivalent** to P5 exclusion:
if every source's P5 prefix is finite, each source's pair family is finite,
so its C2 is eventually constant. Conversely an infinite prefix puts its
first anchor in F_b for every large b, making the selected count B+O(1)
and C2 at least its falling square. There is no claimed strict weakening
and no claim that it is a strictly weaker keystone.

This is a replacement consumer, not a bound for the old C2. Its selected
past point need not satisfy the original full K_b past threshold. The
consumer is valid because it uses one fixed source directly. Its complete
affine source guard and the first-in-band guard must not be discarded.

The rigorous cardinal bound is now

    |F_b||P_b^{z_0}| <= |F_b|=O(2^(d_F b)).

The random-position second-collision exponent would be `2d_F-1<0`.
That is only motivation: the selected point is an actual deterministic
orbit point, and no independence from F_b has been proved. Using the
unrooted ternary density as a conditional law after this selection would
be invalid. A scalar bound on |P_b^{z_0}| alone still allows one zero hit
per band.

The finite check follows four specified complete-future seeds to their
P5 exits, then generates the full F_b in just the visited bands by CRT:

| fixed source z_0 | P5 anchors | occupied bands | selected zero bands | total pairs | C2 |
|---:|---:|---|---|---:|---:|
| 393212 | 7 | 18--20 | 18 | 10 | 0 |
| 508508 | 7 | 18--21 | 18 | 16 | 0 |
| 86964497809404 | 16 | 46--50 | 46 | 5199 | 0 |
| 95209853112924 | 14 | 46--53 | 46 | 12023 | 0 |

These are source calibrations, not a census or evidence for a uniform
bound. They explicitly preserve a zero hit; excluding all zero hits was
not the intended criterion. For 3x-1 a fixed positive cycle supplies only
one first anchor in its one band, so this bookkeeping does not exclude
that cycle. No argument here proves (RP5) for either the ternary or the
quinary dynamics.

The repair does not solve the unrestricted H2 alignment problem. Selecting
the first visit to a band on a general orbit need not select a shallow-pd
visit, even when such visits occur cofinally. The source-rooted H2 consumer
counts all distinct visits and retains that information, but lacks this
singleton bound.
An H2 transfer must not silently replace its selected values by these
first visits.

**Standing:** the rooted consumer, its equivalence, and its cardinal bound
are **proved** at author standing. (RP5) is **open**, at the source-specific
carry correlation of the deterministic first anchors with F_b. It is an
alternative exact supplier, with no independent weakening or P5 count theorem
established.
