---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/source_piece_circuits
title: "Source-piece quotient circuits"
desc: "Formal old-divisor identities have exact source-label certificates and an unavoidable height barrier."
tags: []
sources: []
created: 2026-10-29T19:30:00Z
updated: 2026-10-29T19:30:00Z
---

# Source-piece quotient circuits

***

Split the actual source w=uv, with entries x_0 before u and x_1 before v.
For delta=x_1-x_0, the correlated source equations give

    dS_u=Q_u x_1-A_u x_0,    dS_v=Q_v x_0-A_v x_1,
    dX(u,v)=D*delta.

Every rearrangement of r copies of u and r copies of v therefore has

    dS_output/D=H_r*x_0+delta*P,
    H_r=(Q^r-A^r)/D,

where P is an integer signed sum of exchange monomials from a specified
permutation. At an ordinary source this pays the old divisor. Full closure
still requires H_r|delta*P. The source phases are actual correlated labels;
no independent-residue premise is used.

For any two increasing affine pieces with a unique source fixed cycle,
every such permutation has complete maximum at least the source maximum.
This follows from
[[theory/models_computation/L12778_affine_complement_height_barrier/_index|L12778]]:
when uv is the identity, v=u^(-1), so every equal-count permutation is
the identity. It cannot be a height-descending supplier even rationally.

There is also a strict version when delta is nonzero and the meta-word
is not alternating. In coordinates y=x_0+delta*z the pieces become
U(z)=alpha*z+1, V(z)=beta*z-beta. Put t=alpha*beta!=1.
Temporal UV is tz and VU is tz+1-t. Exchanging VU to UV along a
Dyck word shows its fixed point is -L/(1+t+...+t^(r-1))<=0, with
L a sum of positive slope weights, strictly positive unless alternating.
An anti-Dyck rotation gives a fixed point at least one, strictly unless
alternating. If delta>0 choose a maximum of the prefix count #U-#V;
its V entry and preceding U entry dominate both source entries. If
delta<0 choose the minimum, reversing the normalized comparison. All
literal prefixes are increasing, so a source maximum is strictly exceeded.
If delta=0 both pieces fix x_0 and every ordering has the same phase set.

## A genuinely distributed three-piece identity

Cut the source as abc. When its complete affine composition is the
identity, c=(ab)^(-1) in temporal word notation. Affine commutators
are translations, so C=[a,b] commutes with every conjugate C^g.
Replace a^(-1) by bc and b^(-1) by ca in [C,C^a], then remove cyclic
abc relators. This gives the positive meta-word

    bbccaaabbccbaac.

It has five copies of each piece and no cyclic abc,bca,cab factor.
This is a statement about the meta-word; accidental binary overlaps
are not presumed absent. Its formal identity can be checked directly
with arbitrary slopes a,b>0 and intercepts U,V:

    F_a(z)=az+U,   F_b(z)=bz+V,
    F_c(z)=z/(ab)-U/a-V/(ab).

Composition has slope one and zero Laurent coefficients on U and V.

For actual source boundary labels x_0,x_1,x_2, give piece i the numerator
vector Q_i e_(i+1)-A_i e_i. Starting B=0,Q_prefix=1, for each emitted
piece update

    B <- A_i B+Q_prefix*(Q_i e_(i+1)-A_i e_i),
    Q_prefix <- Q_prefix Q_i.

Then dS_output=B.x. The formal identity implies D divides each component
of B: reduce modulo D, where all slopes and powers of two are units,
and substitute each boundary coordinate formally. This polynomial identity
does not assume the actual three labels are independent. Define R=B/D
and H=D_output/D. Then

    y=(R.x)/H,       sum_i R_i=H.

For offset 13 and source split 110|101|01, the explicit values are

    H=19401770641,
    R=(5937804544,17927211225,-4463245128),
    x=(431,493,566),
    R.x=8871112149941=4502967004 (mod H).

The complete maximum is 23320001708732/H>986. Both the cofactor and
the cap fail. The 14 cyclic circuits obtained from all reduced conjugators
of length one or two have no native integral or rationally capped output
in the complete 14784 prescribed circular three-cut substitutions on the
three native sources.

The finite test is not the general obstruction. L12778 rules out all
formal-identity circuits, with arbitrary conjugators or adaptively chosen
cuts, before the cofactor condition matters. It covers the final output,
so allowing formal intermediates above the cap does not repair this family.
Relations true only at the actual source modulus lie outside its hypotheses;
those motivate the [neutral-block test](neutral_insertions.md).
