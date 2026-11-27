---
name: theory/g2_divergence/L1310_exit_deletion_automaton_mask/_proof
desc: |
  Exact residual rule systems, scalar exit interpretations, the
  canonical-value mask and a fully specified natural matrix witness
  with a relevant expanding loop.
created: 2026-10-24T10:50:44Z
updated: 2026-10-24T10:50:44Z
---

# theory/g2_divergence/L1310_exit_deletion_automaton_mask/_proof

## Rules and comparisons

Put T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n. Numerals have
the form LwR. The left marker sets the value to 1; f and t act by
p -> 2p and p -> 2p+1; a ternary digit d acts by p -> 3p+d.
The canonical numeral can(n) has the binary digits of n below its
leading 1, with f for 0 and t for 1, between the markers.

The unlabelled system consists of

\[
\begin{array}{lll}
f0\to0f,&f1\to0t,&f2\to1f,\\
t0\to1t,&t1\to2f,&t2\to2t,\\
L0\to Lt,&L1\to Lff,&L2\to Lft,\\
fR\to R,&fftR\to0tfR,&fttR\to1ftR,\\
tftR\to2ffR.&&
\end{array}
\]

Every digit is labelled by its incoming prefix q modulo 16, and R
is labelled by the final residue. After a digit p -> ap+b the state
is aq+b modulo 16. L is unlabelled and sets q=1. Thus the six carry
schemas and four dynamic schemas have sixteen copies each, and
the three left rules have one copy each: 163 rules. The notation
fR@q refers to the incoming prefix at f, not to the label of R.

A natural affine interpretation assigns J_s(x)=M_s x+v_s over
nonnegative integers. Strings are composed in their written order.
Weak orientation means M_left >= M_right and v_left >= v_right,
entrywise. Strict orientation adds a strict first coordinate of the
absolute vector. The condition (M_s)_(1,1)>=1 makes strict decrease
survive every context. Without that condition, weak decrease still
survives every context because all entries are nonnegative; strict
decrease at a left root also still holds.

For every n>=9 outside residue 7 modulo 8 there is a canonical
derivation can(n) ->* can(T(n)). At an even n remove the final f.
At an odd n apply its three-bit dynamic rule, sweep the resulting
ternary digit left using carry rules, and remove that digit by its
left rule. Carries preserve the exact value and move the only ternary
digit one position left, so this procedure ends. The three dynamic
suffixes represent n=8p+r, r=1,3,5; their output values are
12p+2, 12p+5 and 12p+8, respectively. The small numerals for which
a triple suffix is missing lie below the stated threshold.

## Two legitimate removal stages

Let H0={n:n=7 mod 8}. Give all digits and L the identity map on N,
and put

\[
J_{R_r}(x)=x+[r\notin\{7,15\}].
\]

Carry and left rules are equalities. Every dynamic input has final
residue outside H0. For an odd dynamic rule the output residues
12q+2, 12q+5 and 12q+8 modulo 16 also lie outside H0. For fR@q
the output is q, so the drop is 1 exactly for q=7,15. This is a
monotone natural affine interpretation strictly removing precisely
E0={fR@7,fR@15}. Its residual system R0 has 161 rules.

Now let H1=H0 union {n:n=14 mod 16}. On R0 use instead

\[
J_{R_r}(x)=x+[r\notin\{7,14,15\}],
\]

with the other maps still identities. Every remaining dynamic input
lies outside H1. Its output lies in H1 exactly for fR@14 or for
fftR@q with q=1,5,9,13: the latter congruence is
12q+2=14 modulo 16. No output of the other two odd schemas lies in
H1. Thus exactly the five rules E1 stated on the card are strict,
and R1=R0 minus E1 has 156 rules. Both stages obey the actual
ordinary natural-matrix comparisons, including monotonicity.

## Finite-state mask

Let J weakly orient Rj, j=0 or 1, and let V(n) be its first
canonical coordinate evaluated at zero. Adjoin the homogeneous
coordinate, obtaining

\[
\widehat M_s=
\begin{pmatrix}M_s&v_s\\0&1\end{pmatrix}.
\]

For b=0,1, form the matrix N_b on pairs (q,i), where q is the
prefix residue modulo 16 and i a homogeneous matrix index:

\[
N_b[(q,i),(r,k)]
= [r=2q+b\pmod {16}](\widehat M_{b_q})_{ik}.
\]

Here b_q denotes f_q or t_q. The initial row u is the first row
of the homogeneous L matrix supported at q=1, and the terminal
column is

\[
c_{(q,i)}=(\widehat M_{R_q})_{i,h},
\]

where h is the homogeneous index. Following the unique prefix-state
path proves V(n)=u N_bin'(n) c. This is an ordinary sum-product
automaton with 16(dim J+1) states.

Replace c_(q,i) by c_(q,i)[q not in Hj]. No digit matrix changes.
The resulting automaton computes exactly

\[
W_j(n)=V(n)[n\notin H_j].                         \tag{1}
\]

We prove Wj(T(n))<=Wj(n) for n>=9 outside H0. If T(n) lies in
Hj, the left side is zero. Otherwise n also lies outside Hj:
for H0 there is no input in H0 in the quantified domain, and the
additional inputs in H1 are n=14 modulo 16, whose halves lie in
H0. When both endpoints lie outside Hj, the canonical derivation
uses no deleted rule. For j=0 the missing steps are precisely those
entering H0. For j=1 every missing step enters H1, as the preceding
catalogue shows. The carry and left rules all remain. Therefore
V(T(n))<=V(n) by weak orientation in context, and (1) gives the
claim. Monotonicity of J for strict comparisons is unnecessary.

This proves guarded monotonicity only. It makes no assertion at an
input n=7 modulo 8, and does not turn a theorem for every step of
the unrestricted T map into a theorem for this guard.

## A matrix-realizable growth counterexample

Here is a homogeneous matrix family of size 34, hence an affine
interpretation of dimension 33. Use a source index a, a sink h,
and sixteen two-coordinate blocks q, with coordinates called value
and constant. Every matrix has entry 1 at (a,a) and (h,h), and
zero in all unspecified entries. The first affine coordinate is a
and the homogeneous coordinate is h.

For a labelled digit s_q acting numerically by p -> Ap+B, put
the following block from q to r=Aq+B modulo 16:

\[
\begin{pmatrix}A&0\\B&1\end{pmatrix}.            \tag{2}
\]

For L put the row (1,1) from a into block 1. For R_q put entry
1 at (a,h), and, only when q=7 or 15, put entry 1 from the value
coordinate of block q to h. All middle blocks of L and R_q are
zero. The last row of every matrix is the unit row at h, so these
are homogeneous matrices of nonnegative affine maps. Every affine
top-left entry is 1, so the interpretation is monotone.

Multiplying a row (p,1) by (2) gives (Ap+B,1). After L and the
digits of any correctly labelled numeral, the source row has
entry 1 at a and row (n,1) in the current block. Multiplication
by R gives

\[
V(n)=1+n[n=7\pmod8].                            \tag{3}
\]

Carry rules have equal products of their numerical affine blocks
and equal initial and final prefix states; their other entries
agree. The left rules place the same row in the same block:
their numerical values are 3,4,5. Every retained dynamic rule has
both input and output outside H0. Its product has only the two
boundary loops and the entry 1 at (a,h), on both sides. All 161
rules of R0 are consequently matrix equalities.

For a deleted fR@q, q=7 or 15, the left product has zero at the
entry from the value coordinate of q to h, whereas R_q has entry
1 there. Thus precisely the two omitted rules fail weak orientation
in the full 163-rule catalogue. This is an interpretation of the
residual labelled system, not merely a weak numerical function on
canonical words.

The prefix-state value automaton has a t-loop of weight 2 at the
index whose prefix is 15 and whose internal index is the value
coordinate of block 15. Add the mod-3 tracker and zero its terminal
vector at residue 0. At mod-3 state 2 this is still a loop, since
2*2+1=2 modulo 3. It is relevant: bin'(47) reaches it with positive
weight, and the terminal R_15 exits from it with positive weight.
In particular

\[
n_k=48\cdot2^k-1,\qquad
3\nmid n_k,\qquad
V(n_k)=48\cdot2^k.
\]

The binary length is k+6, so no polynomial in that length bounds
these values. This also gives a specific product diagonal exceeding
1 in the relevant mod-3 lift. Applying the mask H0 to (3) instead
gives W0(n)=[n not in H0]; the growing paths no longer reach a
nonzero terminal weight. Original and masked relevance are distinct.

The universal mask identity and all rule comparisons above are
algebraic proofs. The executable checks reconstruct the entire
catalogue and the explicit matrices; their sampled canonical
evaluations are controls on the implementation, not a proof by
extrapolation of (3).
