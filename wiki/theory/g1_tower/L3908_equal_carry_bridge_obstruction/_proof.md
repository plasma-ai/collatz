---
name: theory/g1_tower/L3908_equal_carry_bridge_obstruction/_proof
desc: Proof with exact source, conductor and scope qualifications.
tags: []
sources: []
created: 2026-10-27T23:03:38Z
updated: 2026-10-27T23:03:38Z
---

# theory/g1_tower/L3908_equal_carry_bridge_obstruction/_proof

***

Use shortcut T(x)=(3x+1)/2 for odd x and x/2 for even x. Put
Y=x+1, F_1(Y)=3Y/2 and F_0(Y)=(Y+1)/2. For a chronological word v,
write s(v), e(v), and C_v for its odd count, even count, and shifted
carry, so F_v(Y)=(3^s(v)Y+C_v)/2^|v|. A leading zero makes C_v odd.

Let g start with 0, let b>=0, and put u=g1^b. An incoming donor scales
the shifted source at the later run start by 2^-r, and its literal word
must have at least b leading odds. Across an earlier depth-D run seek
an equal-odd replacement z'=1^a u', with u' starting 0, satisfying

    F_z'(2^-r' Y)=2^-r F_(1^D u)(Y).                       (EC*)

A word starting 0 has odd carry. Equality of reduced dyadic denominators
at Y=0 and then equality of constants give

    |u'|=|u|+r,       C_u'=C_u.

Writing e,e' for the even counts of u,u', equality of the total odd
counts gives

    r'=r+e-e',        a=D-r'.                              (EC)

Under a>=0 and the leading-odd guard, these coefficient/constant
identities prove EC*. With incoming N/2^r, N positive odd, the correct
equation is instead C_u'=N C_u. For example u=0, u'=01, N=3, r=1 has
carries 1 and 3. The compounded families use N=1; the numerator correction alone does not supply the coefficient identity for general N.

Put Q(u)=C_u/3^s(u). Number the even letters from zero and let o_i be
the preceding odd count. Direct expansion gives

    Q(u)=sum_(i=0)^(e-1) 2^i(2/3)^o_i,
    1<=Q(u)<=2^e-1<2^e.

The lower bound uses the first zero. Trailing odds leave Q unchanged.
EC implies s(u')-s(u)=r', so

    Q(u)=3^r' Q(u')>=3^r'.                                (Q)

Consequently strict gain r'>=r+1 requires 2^e>3^(r+1). This includes the boundary
e<=log_2(3)*(r+1). It is necessary, not sufficient: the exact carry
equation remains essential.

For every span of ramp gaps

    g=0 1^D1 0 ... 1^Dk 0,       D_i>=3,

successive terms of Q decrease by at most 2*(2/3)^3=16/27. Hence
Q(g)<27/11<3. Equation Q forces r'<=0 for every incoming r>=1, any
span length and any b. Thus no dyadic zero-offset contraction survives
across any such span. This does not classify nonzero offsets or mixed
excess conductors.

For late shallow-burst spans

    g=010 (1^D1 010) ... (1^Dk 010),       D_i>=7,

Q(010)=7/3 and each block ratio is at most 4*(2/3)^8=1024/6561.
Therefore Q(g)<15309/5537<3, with the same conclusion. The finite
initial part, nonzero offsets and source-specific excess words remain
outside this obstruction. These are formal-word guard tests, not H1
integer witnesses.
