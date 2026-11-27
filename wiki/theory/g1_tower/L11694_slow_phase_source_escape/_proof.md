---
name: theory/g1_tower/L11694_slow_phase_source_escape/_proof
desc: |
  A polynomial bank envelope and repeated complete windows force an
  unbounded lower bound on the one original positive source.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:27:47Z
---

# theory/g1_tower/L11694_slow_phase_source_escape/_proof

All logarithms in this proof have base two. Write alpha=log2 3 and use
the sequences defined in the statement. The native state convention is
x_i=2^d_i u_i-1; a row consists of d_i consecutive odd steps followed
by g_i consecutive even steps.

## Valid complete rows

The depths are nondecreasing, d_i>=16, and d_(i+1)-d_i is 0 or 1.
The first clock is k_0=22, so g_0=5. For i>=1, the floor definition and
2 log((i+3)/(i+2))<1 give

    alpha d_i-2 < k_i < alpha d_i+1.

The bounds 1.58<alpha<1.59 imply 1<=g_i<=d_i and

    Q_i:=3d_(i+1)-2g_i=5d_(i+1)-2k_i>d_i.

These inequalities also hold directly for i=0. Moreover
2k_i>5(d_(i+1)-d_i). Thus the anchor scores
3d_i-2t_i, with t_(i+1)-t_i=d_i+g_i, strictly decrease.
Within an odd run the score decreases by five per step. The portion of
that run which dominates all future scores has depth at least Q_i/5;
even gaps are dominated by the next anchor. Consequently the prescribed
word has positive clearance and its positional-dominant depths tend to
infinity. This describes a formal parity word, not an infinite integer
orbit.

For any finite N choose the odd positive residue satisfying

    3^P_N u_0+C_N = 2^K_N (mod 2^(K_N+1)).            (1)

It exists because 3 is invertible modulo powers of two; C_N is odd.
Backward substitution gives positive odd banks at every endpoint.
The row equation

    3^d_i u_i+(2^g_i-1)=2^(g_i+d_(i+1))u_(i+1)

shows that after d_i odd steps the even exit is
2^g_i(2^d_(i+1)u_(i+1)-1), of exact even valuation g_i.
This also verifies the intermediate parities. Thus (1) realizes the
whole finite native word, not merely an affine identity.

## The bank envelope for an unchanged source

Put Gamma_i=alpha P_i-K_i and S_i=C_i/3^P_i. For i>=1,

    2 log(i+2)<=Gamma_i<2 log(i+2)+1.

The complete positive carry gives

    S_(i+1)-S_i
      =(1-2^(-g_i))2^(-d_(i+1)-Gamma_(i+1))
      <1/(i+3)^2.

Hence 0<S_i<1. Any positive source realizing the relevant prefix has

    u_i=2^Gamma_i(u_0+S_i)<2(u_0+1)(i+2)^2.           (2)

This is the literal positive ternary arithmetic used below. A free
2-adic source has no positive real size to which (2) applies.

## Distinctness is paid by a finite continuation

Fix a large integer N and retain rows through H_N=4N+2. For two starts
N<=a<b<2N, equal depths and banks would give the same ordinary odd
state. The deterministic maximal-run map would then repeat that state
with row period r=b-a. Let c=a+jr be the first such index with
c>=2a+2. Then c<2a+2+r=a+b+2<=H_N, so the retained continuation
contains c. But

    Gamma_c-Gamma_a>2 log((c+2)/(a+2))-1>=1,
    S_c>S_a.

Equation (2)'s underlying identity forces u_c>u_a, contradicting the
repeated state. Thus the N starts in [N,2N) have pairwise distinct full
states. Infinite nonperiodicity has not been assumed for a finite test.

## Repetition and the source lower bound

Let h_N be the minimum depth in [N,3N], and let J_N be the maximum
depth through H_N+1. Then h_N grows on the order of log log N and
J_N=O(h_N). All depths and gaps in an m-row window beginning in
[N,2N) lie in [1,J_N], provided m<=N. A label is specified by m+1
depths and m gaps, so there are at most J_N^(2m+1) labels.
Take

    m=floor(log N/(4 log J_N)).

For sufficiently large N, m>=1, m<=N and J_N^(2m+1)<N. Two starts
therefore have the same complete label. Their banks are distinct by
the previous paragraph, and their common clock M is at least m h_N.
L11693 and (2) give the finite bound

    u_0+1 > 2^(m h_N-1)/(2N+2)^2.                    (3)

Since h_N/log J_N tends to infinity, m h_N/log N tends to infinity.
The right side of (3) tends to infinity. No fixed positive integer can
realize all prefixes.

## Canonical residues

The canonical residues rho_N are compatible and nondecreasing as ordinary
representatives because K_N strictly increases. They are positive odd
for N>=1. A residue for a prefix with at least H_N+1 rows supplies odd
banks through H_N: the next row, whose carry is odd and clock positive,
forces the preceding endpoint bank odd. Therefore that canonical residue
realizes the prefix used in (3), even if its own last endpoint is even.
Bound (3) applies to it. These cofinal lower bounds, together with
compatibility, prove rho_N tends to infinity.

No claim about all H1 words follows from the small label count. Replacing
the raw all-even gaps by general complete gaps enlarges the labels; the
same count cannot be silently reused. Signed and quinary control cycles
also fail the stipulated depth and positive-carry hypotheses.
