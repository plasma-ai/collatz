---
name: theory/models_computation/ordered_phase_cover/L15012_three_jump_words_are_single_lift_words/_proof
desc: |
  The phase profile determines a word and turns rotation into a
  shift of its jumps. Window sums force the jumps +1, +1, -1, and
  reading them from the right jump gives the lift interval. A
  single swap changes the profile at one phase or shifts it by a
  constant.
tags: []
sources: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T08:49:58Z
---

# theory/models_computation/ordered_phase_cover/L15012_three_jump_words_are_single_lift_words/_proof

***

This proves [the claim](_index.md). It uses the definitions of
[[theory/models_computation/L9723_three_jump_exclusion/_index|L9723]],
[[theory/models_computation/ordered_phase_cover/L10997_one_interval_exclusion/_index|L10997]],
[[theory/g0_cycles/L1065_intercept_run_cycle_exclusion/_index|L1065]]
and [[theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion/_index|L1064]],
and clause (1) of
[[theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/_index|L13576]]
for part (c). No exclusion result is used. The jump
classification of Section 2 repeats, in full, the argument of
Section 1 of the L9723 proof.

## 1. Profiles, letters and rotation

Fix a cell: gcd(n,E)=1, n<E<2n, D=2^E-3^n>0. Put r_0=E-n, so
1<=r_0<=n-1. In fact r_0>=2 and n>=3: E=n+1 would need
2^(n+1)>3^n, false for n>=2, and n=2 leaves only E=3 with
D=-1. For a word w of length n and sum E put A_0=0,
A_j=w_0+...+w_(j-1), and

    f(jE mod n) = A_j - floor(jE/n)        (0<=j<n).

Since gcd(n,E)=1 this defines f on every residue, and f(0)=0.
Extend f by f(r+n)=f(r)+1 and put d_r=f(r)-f(r-1), 0<=r<n. The
jumps sum to f(n-1)-f(-1)=1.

**(P1) The profile determines the word.** A_j=f(jE mod n)+
floor(jE/n), and w_j=A_(j+1)-A_j with A_n=E. The jumps with
f(0)=0 determine f. So two words with the same jump vector are
equal.

**(P2) Letters.** Write q=jE mod n. Then (j+1)E mod n is q+r_0
when q+r_0<n and q+r_0-n otherwise, and floor((j+1)E/n)-
floor(jE/n) is 1 or 2 in these two cases. With the extension of f,
both cases give

    w_j = 1 + f(q+r_0) - f(q) = 1 + d_(q+1) + ... + d_(q+r_0),

indices mod n. So w is positive if and only if every cyclic window
of r_0 consecutive jumps has nonnegative sum.

**(P3) Rotation.** Let w' be w rotated left by k positions, and
put c=kE mod n. Then A'_j=A_(j+k)-A_k when j+k<n and
A'_j=A_(j+k-n)+E-A_k otherwise. Write q=jE mod n. In the first case
floor((j+k)E/n)=floor(jE/n)+floor(kE/n)+[q+c>=n], so with the
extension of f

    A_(j+k) = f(q+c) + floor(jE/n) + floor(kE/n),
    A_k = f(c) + floor(kE/n),

and A'_j=f(q+c)-f(c)+floor(jE/n). The second case gives the same
formula, since floor((j+k-n)E/n)=floor((j+k)E/n)-E. So
f'(r)=f(r+c)-f(c) for every r, and d'_r=d_(r+c) for every r,
including r=0 by the extension. As k runs over 0,...,n-1, c runs
over every residue.

**(P4) Necklaces.** Words w, w' of the cell are rotations of each
other if and only if their jump vectors are cyclic shifts of each
other. One direction is (P3). Conversely, if d'_r=d_(r+c), rotate
w by the k with kE=c mod n; by (P3) the result has jump vector d',
so it equals w' by (P1).

## 2. Three jumps force the pattern +1, +1, -1

Let w be positive with exactly three nonzero jumps.

For distinct positions x, y there is a window of r_0 consecutive
positions containing x and not y. The windows containing x start
at the r_0 residues x-r_0+1,...,x, an arc X of length r_0 in Z/n;
those containing y start in the arc Y=X+(y-x). An arc of length
r_0 with 1<=r_0<n has a unique first element (the one whose
predecessor is outside it), so X is not equal to its translate Y.
Since |X|=|Y|, some start lies in X and not in Y.

The three jumps are nonzero integers with sum 1, so they have both
signs. If only one were positive, a window containing a negative
jump and not the positive one would have negative sum, against
(P2). So the jumps are p, q, -s with p, q, s>=1. A window containing
-s and not q has sum at least 0, so it contains p and p>=s; likewise
q>=s. Then 1=p+q-s>=s, so s=1 and p+q=2, so p=q=1.

## 3. Part (a): the identification

**Lift words have three jumps.** Let 1<=l<d<=r_0 and let w be the
L10997 word. Its prefixes are A_j=floor(jE/n)+k_0-k_j with k_0=0,
since 0 is not in [l,d). So f=-1 on [l,d) and f=0 elsewhere on
[0,n). Because d<=r_0<=n-1, the phase n-1 is outside [l,d), so
f(n-1)=0 and d_0=f(0)-f(n-1)+1=1. The jumps are +1 at 0, -1 at l
and +1 at d, and no others.

The word is positive by (P2). If f(q)=-1 then f(q+r_0)>=-1 in
either case of the extension. If f(q)=0 and q+r_0>=n then
f(q+r_0)=f(q+r_0-n)+1>=0. If f(q)=0 and q+r_0<n then q+r_0>=r_0>=d,
so q+r_0 is outside [l,d) and f(q+r_0)=0.

**Which lift words are binary.** The comparison with L11914 on the
card uses this remark; the statement does not. By (P2) the letter
at phase q is 3 exactly when f(q)=-1 and f(q+r_0)=1, that is, when
q is in [l,d), q+r_0>=n and q+r_0-n is not in [l,d). If d<=n-r_0,
no q in [l,d) has q+r_0>=n. If d>n-r_0, put q=max(l,n-r_0). Then
l<=q<d and q+r_0>=n, and q+r_0-n<l: when q=l because r_0<n, and
when q=n-r_0 because q+r_0-n=0. So W(l,d) has only the letters 1
and 2 exactly when d<=n-r_0=2n-E.

**Three-jump words are lift words.** Let w be positive with
three jumps. By Section 2 they are +1 at two positions and -1 at
one, N. Exactly one of the two positive positions, P, has the
property that N comes before the other one, P', going cyclically
forward from P. Rotate by (P3) with c=P. The new jumps are +1 at
0, -1 at l=(N-P) mod n and +1 at d=(P'-P) mod n, with 0<l<d<n.
With f(0)=0 this gives f=0 on [0,l), f=-1 on [l,d) and f=0 on
[d,n). If d>r_0, let t=max(l,r_0). Then l<=t<d, and q=t-r_0
satisfies 0<=q<l. So f(q)=0, f(q+r_0)=f(t)=-1 and t<n, and (P2)
gives the letter 0, which is impossible. So d<=r_0, and by (P1)
the rotated word is the lift word for (l,d).

**The parameter is a necklace invariant.** A jump pattern with
one -1 and two +1 determines P, hence (l,d), and the pattern +1
at 0, -1 at l, +1 at d returns (l,d). By (P4) distinct pairs give
distinct necklaces. The pairs 1<=l<d<=r_0 number C(r_0,2)=
(E-n)(E-n-1)/2.

**The L9723 interval form.** Rotate the lift word for (l,d) by
c=d. The jumps move to +1 at 0, +1 at u=n-d and -1 at v=n-d+l, and
f=1 on [u,v), 0 elsewhere on [0,n). This is the interval form of
L9723's proof. Its conditions match: u>=2n-E means d<=r_0, u<v
means l>=1, and v<n means l<d. The inverse is (l,d)=(v-u,n-u).

**The L1065 words.** L1065 sets E_j=floor(jA/K)+1_[s,s+L)(Aj mod K)
with 0<s and s+L<=K-1, so its profile is f=1_[s,s+L) on [0,n).
This is the interval form with (u,v)=(s,s+L). Its parameters are
p=K-s-L=n-v=d-l and q=K-s=n-u=d. A word in this interval form with
1<=u<v<=n-1 is a rotation of the L10997 word for (v-u,n-u) when
n-u<=r_0. When n-u>r_0 it is a rotation of the word with the same
profile and d=n-u>r_0, which has the letter 0 by the argument
above. So it is positive exactly when q<=E-n.

## 4. Part (b): single swaps of the mechanical word

Let b be the mechanical word, f=0. Its letters are b_j=1+[q+r_0>=n]
at phase q=jE mod n by (P2); b_0=1 and b_(n-1)=2.

**Boundary seam.** The swap changes b_(n-1) by sigma and b_0 by
-sigma. The new b_0 is 1-sigma, so sigma=+1 is not letter-valid.
For sigma=-1 the letters become 2 and 1 and every prefix
A_1,...,A_(n-1) rises by one. So f=1 on [1,n) and f(0)=0. Then
d_0=f(0)-f(n-1)+1=0 and d_1=1. The single jump is a shift of the
mechanical jump vector (one +1 at 0), so by (P4) the word is a
rotation of b.

**Interior seam.** The seam (p-1,p) with 1<=p<=n-1 changes only
A_p, by sigma. With k=pE mod n, 1<=k<=n-1, the profile is
f=sigma at k and 0 elsewhere on [0,n).

- sigma=+1 lowers b_p, at phase k, so it is letter-valid exactly
  when b_p=2, that is k>=n-r_0. There are r_0 such seams.

- sigma=-1 lowers b_(p-1), at phase k-r_0 mod n. That phase plus
  r_0 reaches n exactly when k<r_0, so the swap is letter-valid
  exactly when 1<=k<=r_0-1. There are r_0-1 such seams.

For k<=n-2 the jumps are +1 at 0, sigma at k and -sigma at k+1.
With sigma=-1 the word is the lift word for (k,k+1), and k+1<=r_0.
With sigma=+1 the negative jump is at k+1, and the positive jump
before it is at k. Rotating by c=k gives -1 at 1 and +1 at n-k, so
the word is a rotation of the lift word for (1,n-k), with
2<=n-k<=r_0.

For k=n-1, sigma=-1 is not letter-valid. For sigma=+1 the profile
gives d_0=0-(1-1)=0 and d_(n-1)=1. That is one jump, so the word is
a rotation of b. This seam is the one with pE=-1 mod n.

In all there are r_0+(r_0-1)+1=2(E-n) letter-valid swaps. The two
exceptions give the mechanical necklace and every other swap gives
a lift necklace. The pairs reached are (k,k+1) for 1<=k<=r_0-1 and
(1,d) for 2<=d<=r_0. These two lists share only (1,2), so they
give 2r_0-3 distinct necklaces. The remaining
C(r_0,2)-(2r_0-3)=(r_0-2)(r_0-3)/2 pairs have l>=2 and d>=l+2.

## 5. Part (c): the one-move shell of L13576(2)

Let j>=3 with D_j>0, and put (n,E)=(q_j,p_j). The convergents are
coprime, since p_jq_(j-1)-p_(j-1)q_j=+-1. They also satisfy
1<p_j/q_j<2 for j>=2: with a_2=1, p_2/q_2=3/2, and the convergents
of even index increase towards log_2 3 from p_2/q_2=3/2 while those
of odd index decrease towards it from p_1/q_1=2/1, so every p_j/q_j
with j>=2 lies in [3/2,2). Since D_j>0 and q_j>=q_3=5>=3, (n,E) is
a cell of the claim. L13576 defines the lower and upper Christoffel
words c_lo(p,q) and c_hi(p,q) for coprime (p,q) with 1<p/q<2, and
R(u) is the rotation of u by one step to the right. By its clause
(1), for every convergent level j>=2, R(s_j) is c_lo(p_j,q_j) when
j is even and c_hi(p_j,q_j) when j is odd, and c_lo and c_hi are
cyclic rotations of each other. Here c_lo(p_j,q_j) is the
mechanical word b. So every rotation of s_j is the rotation of b
by some t positions.

A unit seam move with r=1 changes the seam (e_(s-1),e_s) to
(e_(s-1)+d,e_s-d), d=+1 or -1. This is the single swap of L1064 at
positions (s-1,s) with sigma=d. A move on a rotation of b at a seam
is the same rotation of the move on b at the corresponding seam.
Letter-validity is unchanged by rotation. So on the rotation of s_j
that is b rotated by t, the letter-valid one-move words are the
rotations by the same t of the 2(E-n) words of part (b). Two of
them give the mechanical necklace and the others give lift
necklaces.

## Checks

[The evidence](evidence/main.py) replays parts (a)-(c) on finite
cells. It does not reach every cell; the argument above does.
